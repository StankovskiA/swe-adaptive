# Valid Case: rjagerman/shoelace

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
ImportError while importing test module '/root/code/test/test_dataset.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
test/test_dataset.py:4: in <module>
    from nose.tools import raises, assert_equal, assert_in, assert_not_equal, \
E   ModuleNotFoundError: No module named 'nose'
___________________ ERROR collecting test/test_evaluation.py ___________________
ImportError while importing test module '/root/code/test/test_evaluation.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
/usr/local/lib/python3.7/importlib/__init__.py:127: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
test/test_evaluation.py:2: in <module>
    from nose.tools import raises, assert_equal
E   ModuleNotFoundError: No module named 'nose'
____________________ ERROR collecting test/test_iterator.py ____________________
ImportError while importing test module '/root/code/test/test_iterator.py'.
Hint: make sure your test modules/packages have valid Python names.
```

## Why 3.15 installation fails

```
#9 3.792   error: subprocess-exited-with-error
#9 3.792   
#9 3.792   × Getting requirements to build wheel did not run successfully.
#9 3.792   │ exit code: 1
#9 3.792   ╰─> [23 lines of output]
#9 3.792       Traceback (most recent call last):
#9 3.792         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 3.792           main()
#9 3.792           ~~~~^^
#9 3.792         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 3.792           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 3.792                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.792         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 3.792           return hook(config_settings)
#9 3.792         File "/tmp/pip-build-env-e3pgx35p/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 3.792           return self._get_build_requires(config_settings, requirements=[])
#9 3.792                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.792         File "/tmp/pip-build-env-e3pgx35p/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
#9 3.792           self.run_setup()
#9 3.792           ~~~~~~~~~~~~~~^^
```
