# Valid Case: what-studio/profiling

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.10 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.10

unknown — check log output above for details

```
test/test_cli.py::test_customized_cli FAILED                             [  4%]
test/test_cli.py::test_profiling_command_usage PASSED                    [  6%]
test/test_cli.py::test_version PASSED                                    [  9%]
test/test_cli.py::test_config FAILED                                     [ 11%]
test/test_profiler.py::test_exclude_code PASSED                          [ 13%]
test/test_profiler.py::test_result PASSED                                [ 16%]
test/test_profiler.py::test_dump PASSED                                  [ 18%]
test/test_profiler.py::test_wrapper PASSED                               [ 20%]
test/test_sampling.py::test_itimer_sampler PASSED                        [ 23%]
test/test_sampling.py::test_tracing_sampler SKIPPED (could not impor...) [ 25%]
test/test_sampling.py::test_tracing_sampler_does_not_sample_too_often SKIPPED [ 27%]
test/test_sampling.py::test_not_sampler PASSED                           [ 30%]
test/test_sampling.py::test_sample_1_depth PASSED                        [ 32%]
test/test_stats.py::test_stats PASSED                                    [ 34%]
test/test_stats.py::test_repr PASSED                                     [ 37%]
test/test_stats.py::test_hash PASSED                                     [ 39%]
test/test_stats.py::test_recording PASSED                                [ 41%]
test/test_stats.py::test_pickle PASSED                                   [ 44%]
test/test_stats.py::test_frozen PASSED                                   [ 46%]
test/test_stats.py::test_flatten PASSED                                  [ 48%]
```

## Why 3.15 installation fails

```
#9 7.205   error: subprocess-exited-with-error
#9 7.205   
#9 7.205   × Building editable for profiling (pyproject.toml) did not run successfully.
#9 7.205   │ exit code: 1
#9 7.205   ╰─> [57 lines of output]
#9 7.205       <string>:41: SetuptoolsDeprecationWarning: The test command is disabled and references to it are deprecated.
#9 7.205       !!
#9 7.205       
#9 7.205               ********************************************************************************
#9 7.205               Please remove any references to `setuptools.command.test` in all supported versions of the affected package.
#9 7.205       
#9 7.205               This deprecation is overdue, please update your project and remove deprecated
#9 7.205               calls to avoid build errors in the future.
#9 7.205               ********************************************************************************
#9 7.205       
#9 7.205       !!
#9 7.205       /tmp/pip-build-env-9_vdgx0x/overlay/lib/python3.15/site-packages/setuptools/_distutils/dist.py:318: UserWarning: Unknown distribution option: 'tests_require'
#9 7.205         warnings.warn(msg)
#9 7.205       /tmp/pip-build-env-9_vdgx0x/overlay/lib/python3.15/site-packages/setuptools/_distutils/dist.py:318: UserWarning: Unknown distribution option: 'test_suite'
#9 7.205         warnings.warn(msg)
```
