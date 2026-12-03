# Introduction

Pick one of these alternatives that best fits your situation:

(a) I have a freshly installed Linux system with one of the supported
    distributions and versions, and I want to install the open source
    P4 development tools on it.  (This might be a new VM created for
    this purpose.)

(b) I have a system with a 64-bit Intel/AMD processor, or an Apple
    Silicon Mac, and I am comfortable downloading and running a
    virtual machine image with the P4 open source tools already
    compiled and installed, e.g. using the virtual machine application
    [VirtualBox](https://www.virtualbox.org) (or
    [UTM](https://getutm.app), for Apple Silicon Mac images I have
    created since 2026-Dec).

If your answer is (a), see the section below [Quick instructions for
successful install script
run](#quick-instructions-for-successful-install-script-run).

If your answer is (b), there are several VM images with many of the
open source P4 development tools already installed available from
links in this table.  Each of them comes with a user account named
`p4` with password `p4` intended for use in developing P4 programs.

All VM images contain a copy of the source code from which the P4
development tools were built in the home directory of the 'p4'
user account.  If you know how, this source code can be updated and
compiled again.

| Date published | Operating system | x86_64 VM Image link | Tested working on x86_64 Windows? | aarch64 VM Image link | Tested working on Apple Silicon macOS? |
| -------------- | ---------------- | -------------------- | --------------------- | ------------------------ | -------------------------- |

| 2026-Dec-01 | Ubuntu 24.04 | [5.8 GByte VM image](https://drive.google.com/file/d/1wq3OUacj-vTRW1ITMvBJ_J5sys7A7Ab6/view?usp=sharing) | Combo37 | [3.6 GByte VM image](https://drive.google.com/file/d/1KsRBSYKIgNcJs5TLSyS59o_ACXyO59m1/view?usp=sharing) | Combo39 |
| 2026-Oct-01 | Ubuntu 24.04 | [5.7 GByte VM image](https://drive.google.com/file/d/1_-Tr5mKCvjP1TCGQvjVTA5bqyNefGqSP/view?usp=sharing) | Combo37 | [5.5 GByte VM image](https://drive.google.com/file/d/1AlTV6rlxdRW8P6oMi0ECIMG8CiNEZJBb/view?usp=sharing) | Combo38 |
| 2026-Sep-01 | Ubuntu 24.04 | [5.5 GByte VM image](https://drive.google.com/file/d/1pl659YrTcNlk9Y61lVLaky0R12vRrUoU/view?usp=sharing) | Combo35 | [5.4 GByte VM image](https://drive.google.com/file/d/1HBX3IaqRCwF8NhDufUjVRwUwWt_q5v0B/view?usp=sharing) | Combo36 |
| 2026-Aug-01 | Ubuntu 24.04 | [5.5 GByte VM image](https://drive.google.com/file/d/1NhjcWYYIFv1vUyDCaYC5DvqswYafhXkS/view?usp=sharing) | Combo35 | [4.5 GByte VM image](https://drive.google.com/file/d/1S-UM_R5XQ2nw1pt1YwB9A8rd7GPA7aNl/view?usp=sharing) | Combo36 |
| 2026-Jul-04 | Ubuntu 24.04 | [5.6 GByte VM image](https://drive.google.com/file/d/1DCzaojvp2-iRc6cHC23BjMxpGpojBv4i/view?usp=sharing) | Combo35 | [4.3 GByte VM image](https://drive.google.com/file/d/149k1RR6Q_tI03a2AVnD_2SjObtBPh1dB/view?usp=sharing) | Combo36 |
| 2026-Jan-01 | Ubuntu 24.04 | [5.8 GByte VM image](https://drive.google.com/file/d/1hMw799MNg7HmC8hNhhDIUPYHAefMBLQG/view?usp=sharing) | Combo30 | [5.1 GByte VM image](https://drive.google.com/file/d/1MwM_91fL7Oc8w9_dFA3poZNBWs-thE2W/view?usp=sharing) | Combo31 |
| 2025-Jul-01 | Ubuntu 24.04 | [5.6 GByte VM image](https://drive.google.com/file/d/1MIhUZykmqBAcUQ7hBlaNHoNthvVta2lb/view?usp=sharing) | Combo26 | [4.8 GByte VM image](https://drive.google.com/file/d/1dyJBk6ujtv3Ypz3amAxLDJBjVNOcXSho/view?usp=sharing) | Combo27 |
| 2025-Jan-01 | Ubuntu 24.04 | [4.5 GByte VM image](https://drive.google.com/file/d/14DI0Ovnn2eo3boFewWHg83xnhtF1jKjK/view?usp=sharing) (first image released with Ubuntu GNOME desktop) | Combo26 | no such VM created | -- |

If you are looking for a VM image built in 2024 or earlier, see [this
page](older-images.md).

Version combinations I have used above for testing VM images:

| Combination id | Operating system | VM software |
| -------------- | ---------------- | ----------- |
| Combo26 | Windows 11 Pro | VirtualBox 7.1.4 |
| Combo27 | macOS 14.7.x | VirtualBox 7.1.6 |
| Combo30 | Windows 11 Pro | VirtualBox 7.1.14 |
| Combo31 | macOS 15.7.x | VirtualBox 7.1.14 |
| Combo35 | Windows 11 Pro | VirtualBox 7.2.8 |
| Combo36 | macOS 26.x | VirtualBox 7.2.8 |
| Combo37 | Windows 11 Pro | VirtualBox 7.2.14 |
| Combo38 | macOS 26.x | VirtualBox 7.2.14 |
| Combo39 | macOS 27.x | UTM 4.7.5 |


## Quick instructions for successful install script run

Start with:

+ an _unmodified_ _fresh_ installation of one of these supported
  operating systems:
  + Ubuntu 22.04, 24.04, 26.04 (also Debian 12 or 13 if installing
    pre-built binary packages)
    + These have been most tested on x86_64 processors (also known as
      amd64), running either Windows or macOS (on an Intel-based Mac
      system), running a Linux VM inside of
      [VirtualBox](https://www.virtualbox.org).
      + See
        [here](https://github.com/jafingerhut/jafingerhut.github.com/blob/master/notes/macos-virtualbox-ubuntu-install-notes.md)
        for instructions I have successfully followed in creating
        Ubuntu Linux VMs within VirtualBox.
    + In 2024 I began supporting aarch64 processor architectures (also
      known as arm64), at least Apple Silicon Macs with a VM created
      with one of these virtualization programs:
      + [UTM](https://mac.getutm.app) - See
        [here](https://github.com/jafingerhut/jafingerhut.github.com/blob/master/notes/macos-utm-notes.md)
        for instructions on creating an Ubuntu Linux VM within UTM
        that have worked for me.
      + [VirtualBox](https://www.virtualbox.org), which now supports
        Apple Silicon Macs starting with version 7.1.0.  WARNING: I
        have personally had significant issues starting with Ubuntu
        26.04 when attempting to build from source code.  UTM on Apple
        Silicon Macs is much more reliable in my experience.
  + Fedora Linux
    + Only a few Fedora releases are supported by the older
      `install-p4dev-v6.sh` and `install-p4dev-v7.sh` scripts, no
      longer tested by me.  You can search for `fedora` in these
      scripts to see which versions of Fedora they support.
    + To get a copy of older Fedora releases, see one of these places:
      + [fedoraproject.org releases](https://archives.fedoraproject.org/pub/archive/fedora/linux/releases)
	  + [dl.fedoraproject.org releases](https://dl.fedoraproject.org/pub/fedora/linux/releases/)
+ The system must have:
  + at least 4 GB of RAM
  + for the scripts that install pre-built binary packages:
    + at least 2 GB of free disk space
	+ a reliable Internet connection, which will be used to download
      about 200 MBytes of data.
  + for the scripts that build from source code:
    + at least 25 GB of free disk space (not 25 GB of disk space total
      for the VM, but 25 GB free disk space after the OS has been
      installed), and
    + a reliable Internet connection that is up for the entire
      duration of running the install script -- it will download
      approximately 2 to 3 GByte of data.

I have had success running supported versions of Ubuntu Linux using
VirtualBox on these host operating systems:

+ macOS 10.14.x
+ macOS 10.15.x
+ macOS 12.x.y
+ macOS 13.x.y
+ macOS 14.x.y
+ macOS 15.x.y
+ macOS 26.x.y (this is the next version after macOS 15)
+ Windows 10
+ Windows 11

I have also successfully used this script on a WSL2 (Windows Subsystem
for Linux 2) installation of Ubuntu 24.04 Linux, running on Windows
11.

Then run the commands below in a terminal.  Note:
+ You may run the commands from any directory you wish -- I typically
  run it from the home directory of my account.  Whichever directory
  is your current directory when you start the script, is where new
  directories with names like `p4c`, `behavioral-model`, `mininet`,
  `grpc`, etc. will be created.
  + I have heard a report from someone using this that in a VM where
    they created a shared folder between the guest OS and the host OS,
    and tried to run one of the install scripts in that directory, it
    failed.  It worked when they later tried running in a folder that
    was only within the guest OS, which is the only way I have ever
    tested this script myself, and thus strongly recommend.
+ I have only tried these install scripts when running as a normal
  user, i.e. not as the superuser `root`.  There are several `sudo`
  commands in the install script.  I have tried to write this script
  so that you should be prompted to enter your password once very soon
  after you start the script, and then never need to enter it again
  while the script runs.  The only commands run as superuser are those
  that install files in system-wide directories, e.g. `/usr/bin` or
  `/usr/local/bin`.

```bash
$ sudo apt install git     # For Ubuntu
$ sudo dnf install git     # For Fedora
$ git clone https://github.com/jafingerhut/p4-guide
```

To install pre-built binary packages, create a Python virtual
environment with a useful set of Python packages installed, Mininet,
and Wireshark (takes 1-2 minutes plus download times for ~200 MBytes
of data):
```
$ ./p4-guide/bin/install-p4dev-from-packages-v1.sh |& tee log.txt
```

To install the executables by building them from source code, and also
install the Python environment, etc. mentioned above (can easily take
an hour or more, depending on download and processing speeds):
```
$ ./p4-guide/bin/install-p4dev-v10.sh |& tee log.txt
```

The `|& tee log.txt` part of the command is not necessary for the
install to work.  It causes the output of the script to be saved to
the file `log.txt`, as well as appear in the terminal window.  The
output is about 10,000 lines long on a good run when building from
source, so saving it to a file is good if you want to see what it did.

If you use `bash` as your command shell (the default on Ubuntu and
Fedora Linux), you should execute the command `source p4setup.bash` in
every `bash` shell where you wish to run the P4 development tools.
You can add the `source p4setup.bash` line to your `$HOME/.bashrc`
file, so that it will automatically be run for you in any new `bash`
shell you create.


## Other details

I have moved many details that are only for running additional tests,
and notes of historical interest, to a separate article.  If you have
installed a working system from the instructions above, there is _NO
REASON_ to read the other article.  You are good to go without ever
having to read it.

If you understand that, that other article is
[here](testing-history-and-other-details.md).

