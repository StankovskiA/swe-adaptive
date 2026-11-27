# Valid Case: YelpArchive/send_nsca

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
ImportError while importing test module '/root/code/tests/integration/test_basic.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/integration/test_basic.py:1: in <module>
    from .nsca_test_case import NSCATestCase, ServiceCheckResult, HostCheckResult
tests/integration/nsca_test_case.py:13: in <module>
    from unittest2 import TestCase
E   ModuleNotFoundError: No module named 'unittest2'
_______ ERROR collecting tests/integration/test_convenience_functions.py _______
ImportError while importing test module '/root/code/tests/integration/test_convenience_functions.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/integration/test_convenience_functions.py:1: in <module>
    from .nsca_test_case import NSCATestCase, ServiceCheckResult
tests/integration/nsca_test_case.py:13: in <module>
    from unittest2 import TestCase
```

## Why 3.15 installation fails

```
#9 10.26   error: subprocess-exited-with-error
#9 10.26   
#9 10.26   × Getting requirements to build editable did not run successfully.
#9 10.26   │ exit code: 1
#9 10.26   ╰─> [42 lines of output]
#9 10.26       /tmp/pip-build-env-1cco7f7f/overlay/lib/python3.15/site-packages/setuptools/_distutils/dist.py:318: UserWarning: Unknown distribution option: 'tests_require'
#9 10.26         warnings.warn(msg)
#9 10.26       Traceback (most recent call last):
#9 10.26         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 10.26           main()
#9 10.26           ~~~~^^
#9 10.26         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 10.26           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 10.26                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 10.26         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 157, in get_requires_for_build_editable
#9 10.26           return hook(config_settings)
#9 10.26         File "/tmp/pip-build-env-1cco7f7f/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 481, in get_requires_for_build_editable
#9 10.26           return self.get_requires_for_build_wheel(config_settings)
#9 10.26                  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
#9 10.26         File "/tmp/pip-build-env-1cco7f7f/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
```
