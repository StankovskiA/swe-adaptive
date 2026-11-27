# Valid Case: amazon-archives/aws-serverlessrepo-python

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.9 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.9

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/unit/test_permission_helper.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/unit/test_permission_helper.py:2: in <module>
    from mock import Mock, patch
E   ModuleNotFoundError: No module named 'mock'
_________________ ERROR collecting tests/unit/test_publish.py __________________
ImportError while importing test module '/root/code/tests/unit/test_publish.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/unit/test_publish.py:3: in <module>
    from mock import patch, Mock
E   ModuleNotFoundError: No module named 'mock'
=========================== short test summary info ============================
ERROR tests/unit/test_permission_helper.py
ERROR tests/unit/test_publish.py
```

## Why 3.15 installation fails

```
#9 4.433   error: subprocess-exited-with-error
#9 4.433   
#9 4.433   × Getting requirements to build wheel did not run successfully.
#9 4.433   │ exit code: 1
#9 4.433   ╰─> [78 lines of output]
#9 4.433       /tmp/pip-build-env-v3uft5b7/overlay/lib/python3.15/site-packages/wheel/bdist_wheel.py:4: FutureWarning: The 'wheel' package is no longer the canonical location of the 'bdist_wheel' command, and will be removed in a future release. Please update to setuptools v70.1 or later which contains an integrated version of this command.
#9 4.433         warn(
#9 4.433       /tmp/pip-build-env-v3uft5b7/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 4.433       !!
#9 4.433       
#9 4.433               ********************************************************************************
#9 4.433               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 4.433       
#9 4.433               License :: OSI Approved :: MIT License
#9 4.433       
#9 4.433               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 4.433               ********************************************************************************
#9 4.433       
#9 4.433       !!
#9 4.433         self._finalize_license_expression()
```
