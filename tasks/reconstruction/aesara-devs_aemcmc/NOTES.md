# Valid Case: aesara-devs/aemcmc

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
TIMEOUT
```

## Why 3.15 installation fails

```
#9 99.11   error: subprocess-exited-with-error
#9 99.11   
#9 99.11   × Preparing metadata (pyproject.toml) did not run successfully.
#9 99.11   │ exit code: 1
#9 99.11   ╰─> [54 lines of output]
#9 99.11       + meson setup /tmp/pip-install-5hawmy9b/scipy_6704b0c9def94e9f8531bf46965741a9 /tmp/pip-install-5hawmy9b/scipy_6704b0c9def94e9f8531bf46965741a9/.mesonpy-x3w67gh8 -Dbuildtype=release -Db_ndebug=if-release -Db_vscrt=md --native-file=/tmp/pip-install-5hawmy9b/scipy_6704b0c9def94e9f8531bf46965741a9/.mesonpy-x3w67gh8/meson-python-native-file.ini
#9 99.11       The Meson build system
#9 99.11       Version: 1.12.1
#9 99.11       Source dir: /tmp/pip-install-5hawmy9b/scipy_6704b0c9def94e9f8531bf46965741a9
#9 99.11       Build dir: /tmp/pip-install-5hawmy9b/scipy_6704b0c9def94e9f8531bf46965741a9/.mesonpy-x3w67gh8
#9 99.11       Build type: native build
#9 99.11       Project name: scipy
#9 99.11       Project version: 1.12.0
#9 99.11       C compiler for the host machine: cc (gcc 14.2.0 "cc (Debian 14.2.0-19) 14.2.0")
#9 99.11       C linker for the host machine: cc ld.bfd 2.44
#9 99.11       C++ compiler for the host machine: c++ (gcc 14.2.0 "c++ (Debian 14.2.0-19) 14.2.0")
#9 99.11       C++ linker for the host machine: c++ ld.bfd 2.44
#9 99.11       Cython compiler for the host machine: cython (cython 3.0.12)
#9 99.11       Host machine cpu family: x86_64
#9 99.11       Host machine cpu: x86_64
```
