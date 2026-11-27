# Valid Case: facebookresearch/higher

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_optim.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_optim.py:18: in <module>
    from parameterized import parameterized
E   ModuleNotFoundError: No module named 'parameterized'
_____________________ ERROR collecting tests/test_patch.py _____________________
ImportError while importing test module '/root/code/tests/test_patch.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_patch.py:17: in <module>
    from parameterized import parameterized
E   ModuleNotFoundError: No module named 'parameterized'
=============================== warnings summary ===============================
higher/utils.py:15
  /root/code/higher/utils.py:15: DeprecationWarning: invalid escape sequence \
```

## Why 3.15 installation fails

```
#9 1.720 ERROR: torch-1.2.0+cpu-cp37-cp37m-manylinux1_x86_64.whl is not a supported wheel on this platform.
#9 ERROR: process "/bin/sh -c pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest" did not complete successfully: exit code: 1
------
 > [5/5] RUN pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest:
1.153 Requirement already satisfied: pip in /usr/local/lib/python3.15/site-packages (26.2.1)
1.362 WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
1.720 ERROR: torch-1.2.0+cpu-cp37-cp37m-manylinux1_x86_64.whl is not a supported wheel on this platform.
------
_Dockerfile_tmp_facebookresearch_higher_28000:5
--------------------
   4 |     COPY . .
   5 | >>> RUN pip install --no-cache-dir --upgrade pip \
   6 | >>>  && pip install --no-cache-dir -r requirements.txt \
   7 | >>>  && pip install --no-cache-dir -e . \
   8 | >>>  && pip install --no-cache-dir pytest
   9 |     CMD ["pytest", "tests/", "-v"]
--------------------
ERROR: failed to build: failed to solve: process "/bin/sh -c pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest" did not complete successfully: exit code: 1
```
