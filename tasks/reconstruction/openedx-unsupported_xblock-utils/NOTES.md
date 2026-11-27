# Valid Case: openedx-unsupported/xblock-utils

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
Traceback (most recent call last):
  File "/usr/local/lib/python3.8/logging/config.py", line 563, in configure
    handler = self.configure_handler(handlers[name])
  File "/usr/local/lib/python3.8/logging/config.py", line 744, in configure_handler
    result = factory(**kwargs)
  File "/usr/local/lib/python3.8/logging/handlers.py", line 148, in __init__
    BaseRotatingHandler.__init__(self, filename, mode, encoding, delay)
  File "/usr/local/lib/python3.8/logging/handlers.py", line 55, in __init__
    logging.FileHandler.__init__(self, filename, mode, encoding, delay)
  File "/usr/local/lib/python3.8/logging/__init__.py", line 1147, in __init__
    StreamHandler.__init__(self, self._open())
  File "/usr/local/lib/python3.8/logging/__init__.py", line 1176, in _open
    return open(self.baseFilename, self.mode, encoding=self.encoding)
FileNotFoundError: [Errno 2] No such file or directory: '/root/code/var/workbench.log'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/usr/local/bin/pytest", line 8, in <module>
    sys.exit(console_main())
```

## Why 3.15 installation fails

```
#9 4.975   error: subprocess-exited-with-error
#9 4.975   
#9 4.975   × Getting requirements to build wheel did not run successfully.
#9 4.975   │ exit code: 1
#9 4.975   ╰─> [3 lines of output]
#9 4.975       Building lxml version 4.9.3.
#9 4.975       Building without Cython.
#9 4.975       Error: Please make sure the libxml2 and libxslt development packages are installed.
#9 4.975       [end of output]
#9 4.975   
#9 4.975   note: This error originates from a subprocess, and is likely not a problem with pip.
#9 4.975 ERROR: Failed to build 'lxml' when getting requirements to build wheel
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -r requirements/base.txt -r requirements/test.txt -r requirements/dev.txt  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -r requirements/base.txt -r requirements/test.txt -r requirements/dev.txt  && pip install -e .  && pip install pytest:
4.975   × Getting requirements to build wheel did not run successfully.
4.975   │ exit code: 1
4.975   ╰─> [3 lines of output]
4.975       Building lxml version 4.9.3.
4.975       Building without Cython.
```
