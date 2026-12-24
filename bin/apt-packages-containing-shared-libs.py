#! /usr/bin/env python3

import argparse
import collections
import copy
import re
import subprocess
import sys


parser = argparse.ArgumentParser(
    formatter_class=argparse.RawDescriptionHelpFormatter,
    description="""
Examine all shared libraries used by an executable program, and
determine from which apt package those shared libraries were
installed.
""")
args, remaining_args = parser.parse_known_args()
    
if len(remaining_args) == 0:
    print("usage: must supply at least one executable program name",
          file=sys.stderr)
    sys.exit(1)

#progname = "/usr/bin/simple_switch_grpc"
prognames = remaining_args


def find_package_containing_file(filename):
    result = subprocess.run(["dpkg", "-S", filename],
                            capture_output=True,
                            text=True,
                            check=True)
    resultlines = result.stdout.splitlines()
    if len(resultlines) != 1:
        return {"error": True,
                "errormsg": f"Expected 1 line of output from 'dpkg -S {filename}' but got {len(resultlines)}: {resultlines}"}
    match = re.search(r"""^(.*):(.*): (.*)$""", resultlines[0])
    if match:
        return {"error": False,
                "pkgname": match.group(1),
                "archname": match.group(2),
                "output_filename": match.group(3)}
    else:
        match = re.search(r"""^(.*): (.*)$""", resultlines[0])
        if match:
            return {"error": False,
                    "pkgname": match.group(1),
                    "archname": "unknown",
                    "output_filename": match.group(2)}
        else:
            return {"error": True,
                    "errormsg": f"Unrecognized format for only line output by 'dpkg -S {filename}': {resultlines[0]}"}


def find_packages_for_executables_shared_libs(progname):
    result = subprocess.run(
        ["lddtree", progname],
        capture_output=True,
        text=True,
        check=True
    )

    #print("Output:", result.stdout)
    #print("Errors:", result.stderr)
    #print("Exit Code:", result.returncode)
    
    sharedlib_dict = {}
    package_dict = collections.defaultdict(list)
    lines = result.stdout.splitlines()
    editedlines = []
    for origline in lines[1:]:
        line = origline.strip()
        match = re.search(r"""^(.*) => (.*)$""", line)
        if not match:
            print(f"Unrecognized format for line output by lddtree: {line}",
                  file=sys.stderr)
            editedlines.append(f"{origline} U")
            continue
        shortname = match.group(1)
        sharedlibpath = match.group(2)
        pkginfo = find_package_containing_file(sharedlibpath)
        if pkginfo["error"]:
            print(pkginfo["errormsg"], file=sys.stderr)
            editedlines.append(f"{origline} E")
            continue
        if sharedlibpath != pkginfo["output_filename"]:
            print(f"Output of 'dpkg -S {sharedlibpath}' gave different shared lib path {pkginfo['output_filename']} than the one searched for: {sharedlibpath} in output: {resultlines[0]}",
                  file=sys.stderr)
            editedlines.append(f"{origline} D")
            continue

        if sharedlibpath in sharedlib_dict:
            print(f"Warning: Found {sharedlibpath} more than once in output of lddtree",
                  file=sys.stderr)
        pkgname = pkginfo["pkgname"]
        sharedlib_dict[sharedlibpath] = pkgname
        package_dict[pkgname].append(sharedlibpath)
        editedlines.append(f"{origline} P {pkgname}")
    edited_lddtree_output = '\n'.join(lines[0:1] + editedlines)
    return {"package_dict": package_dict,
            "edited_lddtree_output": edited_lddtree_output}


def merge_package_dicts(d1, d2):
    ret = copy.deepcopy(d1)
    for k in d2.keys():
        if k in ret:
            ret[k] = set(ret[k]) | set(d2[k])
        else:
            ret[k] = copy.deepcopy(d2[k])
    return ret


package_dict = {}
for progname in prognames:
    tmp = find_packages_for_executables_shared_libs(progname)
    package_dict = merge_package_dicts(package_dict, tmp["package_dict"])
    print("----------------------------------------")
    print(f"Edited lddtree output for program {progname}:")
    print(tmp["edited_lddtree_output"])


print("----------------------------------------")
for pkgname in sorted(package_dict.keys()):
    print(pkgname)
    for sharedlibpath in sorted(package_dict[pkgname]):
        print(f"    {sharedlibpath}")
