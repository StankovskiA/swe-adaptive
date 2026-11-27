# Valid Case: blockworks-foundation/mango-explorer

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.10 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.10

unknown — check log output above for details

```
tests/test_account.py::test_loaded_account_slot_lookups FAILED           [ 43%]
tests/test_account.py::test_derive_referrer_memory_address PASSED        [ 43%]
tests/test_accountflags.py::test_constructor PASSED                      [ 43%]
tests/test_accountinfo.py::test_constructor PASSED                       [ 44%]
tests/test_accountinfo.py::test_split_list_into_chunks PASSED            [ 44%]
tests/test_accountscout.py::test_scout_report_constructor PASSED         [ 44%]
tests/test_accountscout.py::test_account_scout_constructor PASSED        [ 44%]
tests/test_addressableaccount.py::test_constructor PASSED                [ 45%]
tests/test_cache.py::test_cache_constructor PASSED                       [ 45%]
tests/test_cache.py::test_load_cache PASSED                              [ 45%]
tests/test_client.py::test_constructor_sets_correct_values PASSED        [ 46%]
tests/test_client.py::test_constructor_sets_correct_values_with_three_providers PASSED [ 46%]
tests/test_client.py::test_switching_with_one_provider PASSED            [ 46%]
tests/test_client.py::test_switching_with_three_providers PASSED         [ 47%]
tests/test_client.py::test_switching_with_three_providers_circular PASSED [ 47%]
tests/test_client.py::test_successful_calling_does_not_call_second_provider PASSED [ 47%]
tests/test_client.py::test_failed_calling_calls_second_provider PASSED   [ 48%]
tests/test_client.py::test_failed_calling_updates_current_to_second_provider PASSED [ 48%]
tests/test_client.py::test_all_failing_raises_exception PASSED           [ 48%]
tests/test_constants.py::test_system_program_address PASSED              [ 48%]
```

## Why 3.15 installation fails

```
#9 3.112 ERROR: Package 'mango-explorer' requires a different Python: 3.15.0 not in '<3.11,>=3.9'
#9 ERROR: process "/bin/sh -c pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest pytest-cov" did not complete successfully: exit code: 1
------
 > [5/5] RUN pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest pytest-cov:
2.088   Installing build dependencies: started
2.648   Installing build dependencies: finished with status 'done'
2.649   Checking if build backend supports build_editable: started
2.839   Checking if build backend supports build_editable: finished with status 'done'
2.840   Getting requirements to build editable: started
2.937   Getting requirements to build editable: finished with status 'done'
2.938   Preparing editable metadata (pyproject.toml): started
3.103   Preparing editable metadata (pyproject.toml): finished with status 'done'
3.112 INFO: pip is looking at multiple versions of mango-explorer to determine which version is compatible with other requirements. This could take a while.
3.112 ERROR: Package 'mango-explorer' requires a different Python: 3.15.0 not in '<3.11,>=3.9'
------
_Dockerfile_tmp_blockworks-foundation_mango-explorer_25744:5
--------------------
   4 |     COPY . .
   5 | >>> RUN pip install --no-cache-dir --upgrade pip \
   6 | >>>  && pip install --no-cache-dir -e . \
```
