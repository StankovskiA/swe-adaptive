# Valid Case: icon-project/loopchain

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
E   ModuleNotFoundError: No module named 'iconsdk'
=========================== short test summary info ============================
ERROR  - ModuleNotFoundError: No module named 'iconsdk'
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
=============================== 1 error in 0.06s ===============================
```

## Why 3.15 installation fails

```
#9 8.116   error: subprocess-exited-with-error
#9 8.116   
#9 8.116   × Getting requirements to build wheel did not run successfully.
#9 8.116   │ exit code: 1
#9 8.116   ╰─> [23 lines of output]
#9 8.116       Traceback (most recent call last):
#9 8.116         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 8.116           main()
#9 8.116           ~~~~^^
#9 8.116         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 8.116           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 8.116                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 8.116         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 8.116           return hook(config_settings)
#9 8.116         File "/tmp/pip-build-env-2pdtgcxe/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 8.116           return self._get_build_requires(config_settings, requirements=[])
#9 8.116                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 8.116         File "/tmp/pip-build-env-2pdtgcxe/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
#9 8.116           self.run_setup()
#9 8.116           ~~~~~~~~~~~~~~^^
```
