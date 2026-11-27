# Valid Case: poliastro/poliastro

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
ImportError while importing test module '/root/code/tests/test_spheroid_location.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.8/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/test_spheroid_location.py:3: in <module>
    from hypothesis import given, settings, strategies as st
E   ModuleNotFoundError: No module named 'hypothesis'
_____________ ERROR collecting tests/tests_core/test_core_util.py ______________
ImportError while importing test module '/root/code/tests/tests_core/test_core_util.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.8/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
tests/tests_core/test_core_util.py:6: in <module>
    from hypothesis import given, settings, strategies as st
E   ModuleNotFoundError: No module named 'hypothesis'
______________ ERROR collecting tests/tests_twobody/test_orbit.py ______________
ImportError while importing test module '/root/code/tests/tests_twobody/test_orbit.py'.
Hint: make sure your test modules/packages have valid Python names.
```

## Why 3.15 installation fails

```
#9 63.85   error: subprocess-exited-with-error
#9 63.85   
#9 63.85   × Getting requirements to build wheel did not run successfully.
#9 63.85   │ exit code: 1
#9 63.85   ╰─> [32 lines of output]
#9 63.85       Traceback (most recent call last):
#9 63.85         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 63.85           main()
#9 63.85           ~~~~^^
#9 63.85         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 63.85           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 63.85                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 63.85         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 63.85           return hook(config_settings)
#9 63.85         File "/tmp/pip-build-env-0apvto7v/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 63.85           return self._get_build_requires(config_settings, requirements=[])
#9 63.85                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 63.85         File "/tmp/pip-build-env-0apvto7v/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
#9 63.85           self.run_setup()
#9 63.85           ~~~~~~~~~~~~~~^^
```
