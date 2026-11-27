# Valid Case: datarobot/batch-scoring

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
docker: Error response from daemon: failed to create task for container: failed to create shim task: OCI runtime create failed: runc create failed: unable to start container process: error during container init: exec: "pytest": executable file not found in $PATH

Run 'docker run --help' for more information
```

## Why 3.15 installation fails

```
#9 8.169   error: subprocess-exited-with-error
#9 8.169   
#9 8.169   × Getting requirements to build editable did not run successfully.
#9 8.169   │ exit code: 1
#9 8.169   ╰─> [24 lines of output]
#9 8.169       <string>:56: DeprecationWarning: codecs.open() is deprecated. Use open() instead.
#9 8.169       <string>:65: DeprecationWarning: codecs.open() is deprecated. Use open() instead.
#9 8.169       /tmp/pip-build-env-xsko68qv/overlay/lib/python3.15/site-packages/setuptools/dist.py:599: SetuptoolsDeprecationWarning: Invalid dash-separated key 'description-file' in 'metadata' (setup.cfg), please use the underscore name 'description_file' instead.
#9 8.169       !!
#9 8.169       
#9 8.169               ********************************************************************************
#9 8.169               Usage of dash-separated 'description-file' will not be supported in future
#9 8.169               versions. Please use the underscore name 'description_file' instead.
#9 8.169       
#9 8.169       
#9 8.169               Available configuration options are listed in:
#9 8.169               https://setuptools.pypa.io/en/latest/userguide/declarative_config.html
#9 8.169       
#9 8.169               This deprecation is overdue, please update your project and remove deprecated
#9 8.169               calls to avoid build errors in the future.
```
