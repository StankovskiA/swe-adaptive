# Valid Case: cuducos/calculadora-do-cidadao

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_adapters.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_adapters.py:5: in <module>
    from freezegun import freeze_time
E   ModuleNotFoundError: No module named 'freezegun'
____________________ ERROR collecting tests/test_fields.py _____________________
ImportError while importing test module '/root/code/tests/test_fields.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_fields.py:5: in <module>
    from freezegun import freeze_time
E   ModuleNotFoundError: No module named 'freezegun'

---------- coverage: platform linux, python 3.7.17-final-0 -----------
Name                                          Stmts   Miss  Cover
```

## Why 3.15 installation fails

```
#9 5.414   error: subprocess-exited-with-error
#9 5.414   
#9 5.414   × Getting requirements to build wheel did not run successfully.
#9 5.414   │ exit code: 1
#9 5.414   ╰─> [3 lines of output]
#9 5.414       Building lxml version 4.9.4.
#9 5.414       Building without Cython.
#9 5.414       Error: Please make sure the libxml2 and libxslt development packages are installed.
#9 5.414       [end of output]
#9 5.414   
#9 5.414   note: This error originates from a subprocess, and is likely not a problem with pip.
#9 5.415 ERROR: Failed to build 'lxml' when getting requirements to build wheel
#9 ERROR: process "/bin/sh -c pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -e .  && pip install --no-cache-dir coverage pytest pytest-black pytest-cov pytest-mock pytest-mypy" did not complete successfully: exit code: 1
------
 > [5/5] RUN pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -e .  && pip install --no-cache-dir coverage pytest pytest-black pytest-cov pytest-mock pytest-mypy:
5.414   × Getting requirements to build wheel did not run successfully.
5.414   │ exit code: 1
5.414   ╰─> [3 lines of output]
5.414       Building lxml version 4.9.4.
5.414       Building without Cython.
```
