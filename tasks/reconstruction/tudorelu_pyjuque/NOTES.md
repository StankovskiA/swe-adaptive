# Valid Case: tudorelu/pyjuque

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.9 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.9

unknown — check log output above for details

```
tests/test_BotController.py::TestSqliteDecimal::test_entry_exit_signal FAILED [  9%]
tests/test_Models.py::TestSqliteDecimal::test_initial_value PASSED       [ 18%]
tests/test_Models.py::TestSqliteDecimal::test_process_bind_param PASSED  [ 27%]
tests/test_Models.py::TestSqliteDecimal::test_process_result_value PASSED [ 36%]
tests/test_Models.py::TestOrder::test_create_order_table PASSED          [ 45%]
tests/test_Models.py::TestPair::test_create_pair_table PASSED            [ 54%]
tests/test_Models.py::TestCreateBot::test_create_bot_table PASSED        [ 63%]
tests/test_Models.py::TestCreateBot::test_create_btc_bot PASSED          [ 72%]
tests/test_Models.py::TestBot::test_getActivePairs PASSED                [ 81%]
tests/test_Models.py::TestBot::test_getOpenOrders PASSED                 [ 90%]
tests/test_Models.py::TestBot::test_getPair PASSED                       [100%]

=================================== FAILURES ===================================
___________________ TestSqliteDecimal.test_entry_exit_signal ___________________

self = <test_BotController.TestSqliteDecimal testMethod=test_entry_exit_signal>

    def test_entry_exit_signal(self):
        """ test initialization for sqlitedecimal class """
        pass
```

## Why 3.15 installation fails

```
#9 38.66   error: subprocess-exited-with-error
#9 38.66   
#9 38.66   × Getting requirements to build wheel did not run successfully.
#9 38.66   │ exit code: 1
#9 38.66   ╰─> [78 lines of output]
#9 38.66       /tmp/pip-build-env-6embm7f0/overlay/lib/python3.15/site-packages/wheel/bdist_wheel.py:4: FutureWarning: The 'wheel' package is no longer the canonical location of the 'bdist_wheel' command, and will be removed in a future release. Please update to setuptools v70.1 or later which contains an integrated version of this command.
#9 38.66         warn(
#9 38.66       /tmp/pip-build-env-6embm7f0/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 38.66       !!
#9 38.66       
#9 38.66               ********************************************************************************
#9 38.66               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 38.66       
#9 38.66               License :: OSI Approved :: MIT License
#9 38.66       
#9 38.66               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 38.66               ********************************************************************************
#9 38.66       
#9 38.66       !!
#9 38.66         self._finalize_license_expression()
```
