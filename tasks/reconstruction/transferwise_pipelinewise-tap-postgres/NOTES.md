# Valid Case: transferwise/pipelinewise-tap-postgres

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.9 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.9

unknown — check log output above for details

```
tests/integration/test_discovery.py::TestStringTableWithPK::test_catalog FAILED [  0%]
tests/integration/test_discovery.py::TestIntegerTable::test_catalog FAILED [  1%]
tests/integration/test_discovery.py::TestDecimalPK::test_catalog FAILED  [  2%]
tests/integration/test_discovery.py::TestDatesTablePK::test_catalog FAILED [  3%]
tests/integration/test_discovery.py::TestFloatTablePK::test_catalog FAILED [  3%]
tests/integration/test_discovery.py::TestBoolsAndBits::test_catalog FAILED [  4%]
tests/integration/test_discovery.py::TestJsonTables::test_catalog FAILED [  5%]
tests/integration/test_discovery.py::TestUUIDTables::test_catalog FAILED [  6%]
tests/integration/test_discovery.py::TestHStoreTable::test_catalog FAILED [  6%]
tests/integration/test_discovery.py::TestHStoreTable::test_escaping_values FAILED [  7%]
tests/integration/test_discovery.py::TestEnumTable::test_catalog FAILED  [  8%]
tests/integration/test_discovery.py::TestMoney::test_catalog FAILED      [  9%]
tests/integration/test_discovery.py::TestArraysTable::test_catalog FAILED [ 10%]
tests/integration/test_discovery.py::TestArraysLikeTable::test_catalog FAILED [ 10%]
tests/integration/test_discovery.py::TestColumnGrants::test_catalog FAILED [ 11%]
tests/integration/test_logical_replication.py::TestLogicalReplication::test_logical_replication ERROR [ 12%]
tests/integration/test_streams_utils.py::TestInit::test_refresh_streams_schema FAILED [ 13%]
tests/integration/test_unsupported_pk.py::Unsupported::test_catalog FAILED [ 13%]
tests/unit/test_clear_state_on_replication_change.py::TestClearState::test_full_table_happy PASSED [ 14%]
tests/unit/test_clear_state_on_replication_change.py::TestClearState::test_full_table_interrupted PASSED [ 15%]
```

## Why 3.15 installation fails

```
#9 4.589 ERROR: Package 'pipelinewise-tap-postgres' requires a different Python: 3.15.0 not in '<3.10,>=3.7'
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -e .  && pip install pytest:
3.285   Installing build dependencies: started
3.887   Installing build dependencies: finished with status 'done'
3.888   Checking if build backend supports build_editable: started
4.179   Checking if build backend supports build_editable: finished with status 'done'
4.181   Getting requirements to build editable: started
4.390   Getting requirements to build editable: finished with status 'done'
4.391   Preparing editable metadata (pyproject.toml): started
4.581   Preparing editable metadata (pyproject.toml): finished with status 'done'
4.589 INFO: pip is looking at multiple versions of pipelinewise-tap-postgres to determine which version is compatible with other requirements. This could take a while.
4.589 ERROR: Package 'pipelinewise-tap-postgres' requires a different Python: 3.15.0 not in '<3.10,>=3.7'
------
_Dockerfile_tmp_transferwise_pipelinewise-tap-postgres_28496:5
--------------------
   4 |     COPY . .
   5 | >>> RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip \
   6 | >>>  && pip install -e . \
```
