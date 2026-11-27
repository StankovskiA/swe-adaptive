# Valid Case: diogobaeder/pycket

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
----------------------------------------------------------------------
Ran 0 tests in 0.000s

OK
```

## Why 3.15 installation fails

```
#9 15.08   error: subprocess-exited-with-error
#9 15.08   
#9 15.08   × Getting requirements to build wheel did not run successfully.
#9 15.08   │ exit code: 1
#9 15.08   ╰─> [1 lines of output]
#9 15.08       error in tornado setup command: use_2to3 is invalid.
#9 15.08       [end of output]
#9 15.08   
#9 15.08   note: This error originates from a subprocess, and is likely not a problem with pip.
#9 15.08 ERROR: Failed to build 'tornado' when getting requirements to build wheel
#9 ERROR: process "/bin/sh -c pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest" did not complete successfully: exit code: 1
------
 > [5/5] RUN pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest:
15.08   error: subprocess-exited-with-error
15.08   
15.08   × Getting requirements to build wheel did not run successfully.
15.08   │ exit code: 1
15.08   ╰─> [1 lines of output]
15.08       error in tornado setup command: use_2to3 is invalid.
15.08       [end of output]
```
