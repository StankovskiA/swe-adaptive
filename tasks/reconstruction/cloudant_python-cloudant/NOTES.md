# Valid Case: cloudant/python-cloudant

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/integration/changes_test.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/integration/changes_test.py:28: in <module>
    from cloudant.credentials import read_dot_cloudant
E   ModuleNotFoundError: No module named 'cloudant.credentials'
_____________ ERROR collecting tests/integration/document_test.py ______________
ImportError while importing test module '/root/code/tests/integration/document_test.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/integration/document_test.py:27: in <module>
    from cloudant.credentials import read_dot_cloudant
E   ModuleNotFoundError: No module named 'cloudant.credentials'
_______________ ERROR collecting tests/integration/iter_test.py ________________
ImportError while importing test module '/root/code/tests/integration/iter_test.py'.
Hint: make sure your test modules/packages have valid Python names.
```

## Why 3.15 installation fails

```
#9 15.65   error: subprocess-exited-with-error
#9 15.65   
#9 15.65   × Getting requirements to build editable did not run successfully.
#9 15.65   │ exit code: 1
#9 15.65   ╰─> [40 lines of output]
#9 15.65       Traceback (most recent call last):
#9 15.65         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 15.65           main()
#9 15.65           ~~~~^^
#9 15.65         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 15.65           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 15.65                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 15.65         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 157, in get_requires_for_build_editable
#9 15.65           return hook(config_settings)
#9 15.65         File "/tmp/pip-build-env-eyf8ejjm/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 481, in get_requires_for_build_editable
#9 15.65           return self.get_requires_for_build_wheel(config_settings)
#9 15.65                  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
#9 15.65         File "/tmp/pip-build-env-eyf8ejjm/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 15.65           return self._get_build_requires(config_settings, requirements=[])
#9 15.65                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
