# Valid Case: gmr/tredis

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
----------------------------------------------------------------------
Ran 0 tests in 0.000s

OK
```

## Why 3.15 installation fails

```
#9 3.824   error: subprocess-exited-with-error
#9 3.824   
#9 3.824   × Getting requirements to build wheel did not run successfully.
#9 3.824   │ exit code: 1
#9 3.824   ╰─> [23 lines of output]
#9 3.824       Traceback (most recent call last):
#9 3.824         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 3.824           main()
#9 3.824           ~~~~^^
#9 3.824         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 3.824           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 3.824                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.824         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 3.824           return hook(config_settings)
#9 3.824         File "/tmp/pip-build-env-jtafw8n_/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 3.824           return self._get_build_requires(config_settings, requirements=[])
#9 3.824                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.824         File "/tmp/pip-build-env-jtafw8n_/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
#9 3.824           self.run_setup()
#9 3.824           ~~~~~~~~~~~~~~^^
```
