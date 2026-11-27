# Valid Case: istresearch/traptor

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
docker: Error response from daemon: failed to create task for container: failed to create shim task: OCI runtime create failed: runc create failed: unable to start container process: error during container init: exec: "pytest": executable file not found in $PATH

Run 'docker run --help' for more information
```

## Why 3.15 installation fails

```
#9 12.59   error: subprocess-exited-with-error
#9 12.59   
#9 12.59   × Getting requirements to build wheel did not run successfully.
#9 12.59   │ exit code: 1
#9 12.59   ╰─> [323 lines of output]
#9 12.59       Compiling src/gevent/resolver/cares.pyx because it changed.
#9 12.59       [1/1] Cythonizing src/gevent/resolver/cares.pyx
#9 12.59       performance hint: src/gevent/libev/corecext.pyx:1291:0: Exception check on '_syserr_cb' will always require the GIL to be acquired.
#9 12.59       Possible solutions:
#9 12.59           1. Declare '_syserr_cb' as 'noexcept' if you control the definition and you're sure you don't want the function to raise exceptions.
#9 12.59           2. Use an 'int' return type on '_syserr_cb' to allow an error code to be returned.
#9 12.59       warning: src/gevent/libev/corecext.pyx:1288:0: Global name __SYSERR_CALLBACK matched from within class scope in contradiction to Python 'class private name' rules. This may change in a future release.
#9 12.59       warning: src/gevent/libev/corecext.pyx:1288:0: Global name __SYSERR_CALLBACK matched from within class scope in contradiction to Python 'class private name' rules. This may change in a future release.
#9 12.59       
#9 12.59       Error compiling Cython file:
#9 12.59       ------------------------------------------------------------
#9 12.59       ...
#9 12.59       cdef tuple integer_types
#9 12.59       
#9 12.59       if sys.version_info[0] >= 3:
```
