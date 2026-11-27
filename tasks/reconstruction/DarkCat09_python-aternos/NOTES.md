# Valid Case: DarkCat09/python-aternos

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
ImportError while importing test module '/root/code/tests/test_http.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_http.py:5: in <module>
    from python_aternos import Client
python_aternos/__init__.py:3: in <module>
    from .atclient import Client
python_aternos/atclient.py:11: in <module>
    from .ataccount import AternosAccount
python_aternos/ataccount.py:15: in <module>
    from .atconnect import AternosConnect
python_aternos/atconnect.py:21: in <module>
    from .aterrors import TokenError
python_aternos/aterrors.py:3: in <module>
    from typing import Final
E   ImportError: cannot import name 'Final' from 'typing' (/usr/local/lib/python3.7/typing.py)
_____________________ ERROR collecting tests/test_js2py.py _____________________
ImportError while importing test module '/root/code/tests/test_js2py.py'.
```

## Why 3.15 installation fails

```
#9 4.365   error: subprocess-exited-with-error
#9 4.365   
#9 4.365   × Getting requirements to build wheel did not run successfully.
#9 4.365   │ exit code: 1
#9 4.365   ╰─> [4 lines of output]
#9 4.365       <string>:117: SyntaxWarning: "\." is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\."? A raw string is also an option.
#9 4.365       Building lxml version 4.9.2.
#9 4.365       Building without Cython.
#9 4.365       Error: Please make sure the libxml2 and libxslt development packages are installed.
#9 4.365       [end of output]
#9 4.365   
#9 4.365   note: This error originates from a subprocess, and is likely not a problem with pip.
#9 4.366 ERROR: Failed to build 'lxml' when getting requirements to build wheel
#9 ERROR: process "/bin/sh -c pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest" did not complete successfully: exit code: 1
------
 > [5/5] RUN pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest:
4.365   │ exit code: 1
4.365   ╰─> [4 lines of output]
4.365       <string>:117: SyntaxWarning: "\." is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\."? A raw string is also an option.
4.365       Building lxml version 4.9.2.
```
