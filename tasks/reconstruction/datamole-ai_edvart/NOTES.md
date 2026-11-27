# Valid Case: datamole-ai/edvart

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
tests/test_report.py::test_notebook_export FAILED                        [ 78%]
tests/test_report.py::test_exported_notebook_executes FAILED             [ 79%]
tests/test_smoke.py::test_smoke PASSED                                   [ 80%]
tests/test_timeseries_analysis.py::test_default_config_verbosity PASSED  [ 80%]
tests/test_timeseries_analysis.py::test_high_verbosities PASSED          [ 81%]
tests/test_timeseries_analysis.py::test_global_verbosity_overriding PASSED [ 82%]
tests/test_timeseries_analysis.py::test_verbosity_propagation PASSED     [ 82%]
tests/test_timeseries_analysis.py::test_negative_verbosities PASSED      [ 83%]
tests/test_timeseries_analysis.py::test_section_adding PASSED            [ 84%]
tests/test_timeseries_analysis.py::test_ft_stft_excluded PASSED          [ 84%]
tests/test_timeseries_analysis.py::test_ft_included_stft_excluded PASSED [ 85%]
tests/test_timeseries_analysis.py::test_ft_stft_included PASSED          [ 86%]
tests/test_timeseries_analysis.py::test_ft_no_sampling_rate_error PASSED [ 86%]
tests/test_timeseries_analysis.py::test_code_export_verbosity_low PASSED [ 87%]
tests/test_timeseries_analysis.py::test_code_export_verbosity_low_with_subsections PASSED [ 88%]
tests/test_timeseries_analysis.py::test_code_export_verbosity_low_with_fft_stft PASSED [ 88%]
tests/test_timeseries_analysis.py::test_generated_code_verbosity_medium PASSED [ 89%]
tests/test_timeseries_analysis.py::test_generated_code_verbosity_high PASSED [ 90%]
tests/test_timeseries_analysis.py::test_verbosity_low_different_subsection_verbosities PASSED [ 90%]
tests/test_timeseries_analysis.py::test_boxplots_over_time_def PASSED    [ 91%]
```

## Why 3.15 installation fails

```
#9 2.836 ERROR: Package 'edvart' requires a different Python: 3.15.0 not in '<3.13,>=3.9'
#9 ERROR: process "/bin/sh -c pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest-cov pytest pytest-xdist" did not complete successfully: exit code: 1
------
 > [5/5] RUN pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest-cov pytest pytest-xdist:
1.750   Installing build dependencies: started
2.307   Installing build dependencies: finished with status 'done'
2.309   Checking if build backend supports build_editable: started
2.486   Checking if build backend supports build_editable: finished with status 'done'
2.487   Getting requirements to build editable: started
2.579   Getting requirements to build editable: finished with status 'done'
2.581   Preparing editable metadata (pyproject.toml): started
2.829   Preparing editable metadata (pyproject.toml): finished with status 'done'
2.835 INFO: pip is looking at multiple versions of edvart to determine which version is compatible with other requirements. This could take a while.
2.836 ERROR: Package 'edvart' requires a different Python: 3.15.0 not in '<3.13,>=3.9'
------
_Dockerfile_tmp_datamole-ai_edvart_25744:5
--------------------
   4 |     COPY . .
   5 | >>> RUN pip install --no-cache-dir --upgrade pip \
   6 | >>>  && pip install --no-cache-dir -e . \
```
