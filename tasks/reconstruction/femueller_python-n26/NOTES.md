# Valid Case: femueller/python-n26

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.11 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.11

unknown — check log output above for details

```
tests/test_standing_orders.py::StandingOrdersTests::test_standing_orders_cli FAILED [ 92%]
tests/test_statistics.py::StatisticsTests::test_statistics_cli PASSED    [ 96%]
tests/test_transactions.py::TransactionsTests::test_transactions_cli PASSED [100%]

=================================== FAILURES ===================================
_________________ StandingOrdersTests.test_standing_orders_cli _________________

self = <tests.test_standing_orders.StandingOrdersTests testMethod=test_standing_orders_cli>

    @mock_requests(method=GET, response_file="standing_orders.json")
    def test_standing_orders_cli(self):
        from n26.cli import standing_orders
>       result = self._run_cli_cmd(standing_orders)

tests/test_standing_orders.py:12: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
tests/test_api_base.py:186: in _run_cli_cmd
    raise result.exception
/usr/local/lib/python3.7/site-packages/click/testing.py:408: in invoke
    return_value = cli.main(args=args or (), prog_name=prog_name, **extra)
```

## Why 3.15 installation fails

```
#9 5.308   error: subprocess-exited-with-error
#9 5.308   
#9 5.308   × Getting requirements to build wheel did not run successfully.
#9 5.308   │ exit code: 1
#9 5.308   ╰─> [78 lines of output]
#9 5.308       /tmp/pip-build-env-ky_8nsf9/overlay/lib/python3.15/site-packages/wheel/bdist_wheel.py:4: FutureWarning: The 'wheel' package is no longer the canonical location of the 'bdist_wheel' command, and will be removed in a future release. Please update to setuptools v70.1 or later which contains an integrated version of this command.
#9 5.308         warn(
#9 5.308       /tmp/pip-build-env-ky_8nsf9/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 5.308       !!
#9 5.308       
#9 5.308               ********************************************************************************
#9 5.308               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 5.308       
#9 5.308               License :: OSI Approved :: MIT License
#9 5.308       
#9 5.308               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 5.308               ********************************************************************************
#9 5.308       
#9 5.308       !!
#9 5.308         self._finalize_license_expression()
```
