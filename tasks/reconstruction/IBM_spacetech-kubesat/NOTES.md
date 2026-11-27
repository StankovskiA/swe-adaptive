# Valid Case: IBM/spacetech-kubesat

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

pytest collects 0 tests — test suite requires special config, plugins, or credentials

```
ERROR: file or directory not found: tests/
```

## Why 3.15 installation fails

```
#9 9.850   error: subprocess-exited-with-error
#9 9.850   
#9 9.850   × Preparing metadata (pyproject.toml) did not run successfully.
#9 9.850   │ exit code: 1
#9 9.850   ╰─> [31 lines of output]
#9 9.850       Running from numpy source directory.
#9 9.850       <string>:460: UserWarning: Unrecognized setuptools command, proceeding with generating Cython sources and expanding templates
#9 9.850       Traceback (most recent call last):
#9 9.850         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 9.850           main()
#9 9.850           ~~~~^^
#9 9.850         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 9.850           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 9.850                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 9.850         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 175, in prepare_metadata_for_build_wheel
#9 9.850           return hook(metadata_directory, config_settings)
#9 9.850         File "/tmp/pip-build-env-za5ck03j/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 380, in prepare_metadata_for_build_wheel
#9 9.850           self.run_setup()
#9 9.850           ~~~~~~~~~~~~~~^^
#9 9.850         File "/tmp/pip-build-env-za5ck03j/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 520, in run_setup
```
