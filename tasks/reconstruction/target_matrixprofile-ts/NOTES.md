# Valid Case: target/matrixprofile-ts

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
----------------------------------------------------------------------
Ran 0 tests in 0.000s

OK
```

## Why 3.15 installation fails

```
#9 4.072   error: subprocess-exited-with-error
#9 4.072   
#9 4.072   × Preparing metadata (pyproject.toml) did not run successfully.
#9 4.072   │ exit code: 1
#9 4.072   ╰─> [30 lines of output]
#9 4.072       Running from numpy source directory.
#9 4.072       <string>:390: UserWarning: Unrecognized setuptools command, proceeding with generating Cython sources and expanding templates
#9 4.072       /tmp/pip-install-j1utmk5h/numpy_0fe3874b10c94bddaafaac171c9189a8/numpy/distutils/misc_util.py:476: SyntaxWarning: "is" with 'str' literal. Did you mean "=="?
#9 4.072         return is_string(s) and ('*' in s or '?' is s)
#9 4.072       Traceback (most recent call last):
#9 4.072         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 4.072           main()
#9 4.072           ~~~~^^
#9 4.072         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 4.072           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 4.072                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 4.072         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 175, in prepare_metadata_for_build_wheel
#9 4.072           return hook(metadata_directory, config_settings)
#9 4.072         File "/tmp/pip-build-env-1n8xw2nj/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 380, in prepare_metadata_for_build_wheel
#9 4.072           self.run_setup()
```
