# Valid Case: douban/dpark

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_serialize.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_serialize.py:7: in <module>
    from flaky import flaky
E   ModuleNotFoundError: No module named 'flaky'
=============================== warnings summary ===============================
dpark/file_manager/mfs_proxy.py:119
  /root/code/dpark/file_manager/mfs_proxy.py:119: DeprecationWarning: invalid escape sequence \!
    raise ProtocolError("get incorrect cmd (%s \!= %s)" % (rcmd, cmd + 1))

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
ERROR tests/test_serialize.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
========================= 1 warning, 1 error in 0.23s ==========================
```

## Why 3.15 installation fails

```
#9 11.15   error: subprocess-exited-with-error
#9 11.15   
#9 11.15   × Getting requirements to build wheel did not run successfully.
#9 11.15   │ exit code: 1
#9 11.15   ╰─> [23 lines of output]
#9 11.15       Traceback (most recent call last):
#9 11.15         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 11.15           main()
#9 11.15           ~~~~^^
#9 11.15         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 11.15           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 11.15                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 11.15         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 11.15           return hook(config_settings)
#9 11.15         File "/tmp/pip-build-env-mi1o4bnp/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 11.15           return self._get_build_requires(config_settings, requirements=[])
#9 11.15                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 11.15         File "/tmp/pip-build-env-mi1o4bnp/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
#9 11.15           self.run_setup()
#9 11.15           ~~~~~~~~~~~~~~^^
```
