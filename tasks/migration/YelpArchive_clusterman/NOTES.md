# Valid Case: YelpArchive/clusterman

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
test__five_minute_rate (tests.test__meter.MeterTestCase) ... ok
test__mean_rate (tests.test__meter.MeterTestCase) ... ok
test__one_minute_rate (tests.test__meter.MeterTestCase) ... ok
test_fifteen_minute_EWMA_five_sec_tick (tests.test__moving_average.EWMATests) ... ok
test_fifteen_minute_EWMA_one_minute_tick (tests.test__moving_average.EWMATests) ... ok
test_five_minute_EWMA_five_sec_tick (tests.test__moving_average.EWMATests) ... ok
test_five_minute_EWMA_one_minute_tick (tests.test__moving_average.EWMATests) ... ok
test_one_minute_EWMA_five_sec_tick (tests.test__moving_average.EWMATests) ... ok
test_one_minute_EWMA_one_minute_tick (tests.test__moving_average.EWMATests) ... ok
test_report_now (tests.test__newrelic_reporter.TestNewRelicReporter) ... ok
test_report_now (tests.test__opentsdb_reporter.TestOpenTSDBReporter) ... ok
test_send_request (tests.test__opentsdb_reporter.TestOpenTSDBReporter) ... ok
test__add (tests.test__registry.RegistryTestCase) ... ok
test_report_now (tests.test__syslog_reporter.TestSysLogReporter) ... ok
test__start_stop_clear (tests.test__timer.TimerTestCase) ... ok

----------------------------------------------------------------------
Ran 28 tests in 0.020s

OK
```

## Why 3.15 installation fails

```
#9 14.31   error: subprocess-exited-with-error
#9 14.31   
#9 14.31   × Getting requirements to build wheel did not run successfully.
#9 14.31   │ exit code: 1
#9 14.31   ╰─> [42 lines of output]
#9 14.31       <string>:34: SetuptoolsDeprecationWarning: The test command is disabled and references to it are deprecated.
#9 14.31       !!
#9 14.31       
#9 14.31               ********************************************************************************
#9 14.31               Please remove any references to `setuptools.command.test` in all supported versions of the affected package.
#9 14.31       
#9 14.31               This deprecation is overdue, please update your project and remove deprecated
#9 14.31               calls to avoid build errors in the future.
#9 14.31               ********************************************************************************
#9 14.31       
#9 14.31       !!
#9 14.31       Traceback (most recent call last):
#9 14.31         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 14.31           main()
#9 14.31           ~~~~^^
```
