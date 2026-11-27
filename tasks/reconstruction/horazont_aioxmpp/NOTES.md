# Valid Case: horazont/aioxmpp

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
tests/test_errors.py::TestStreamError::test_init_converts_tuple_to_condition_and_warns PASSED [  4%]
tests/test_errors.py::TestStreamError::test_init_formats_condition PASSED [  4%]
tests/test_errors.py::TestXMPPError::test_init_converts_tuple_to_condition_and_warns PASSED [  4%]
tests/test_errors.py::TestXMPPError::test_init_formats_condition PASSED  [  4%]
tests/test_errors.py::TestXMPPError::test_init_sets_attributes_from_enum_member PASSED [  4%]
tests/test_errors.py::TestXMPPError::test_init_sets_attributes_from_xso PASSED [  4%]
tests/test_errors.py::TestErroneousStanza::test_init PASSED              [  4%]
tests/test_errors.py::TestErroneousStanza::test_is_exception PASSED      [  4%]
tests/test_errors.py::TestMultiOSError::test_flatten PASSED              [  4%]
tests/test_errors.py::TestMultiOSError::test_message PASSED              [  4%]
tests/test_errors.py::TestUserError::test_format PASSED                  [  4%]
tests/test_errors.py::TestUserError::test_localize PASSED                [  4%]
tests/test_errors.py::TestUserError::test_simple PASSED                  [  4%]
tests/test_errors.py::TestUserValueError::test_is_value_and_user_error PASSED [  4%]
tests/test_hashes.py::TestNamespaces::test_namespace PASSED              [  4%]
tests/test_hashes.py::TestNamespaces::test_namespace_prefix PASSED       [  4%]
tests/test_hashes.py::TestHash::test_get_impl_uses_hash_from_algo PASSED [  4%]
tests/test_hashes.py::TestHash::test_init PASSED                         [  4%]
tests/test_hashes.py::TestHash::test_init_default PASSED                 [  4%]
tests/test_hashes.py::TestHash::test_is_xso PASSED                       [  4%]
```

## Why 3.15 installation fails

```
#9 6.745   error: subprocess-exited-with-error
#9 6.745   
#9 6.745   × Getting requirements to build wheel did not run successfully.
#9 6.745   │ exit code: 1
#9 6.745   ╰─> [3 lines of output]
#9 6.745       Building lxml version 4.9.4.
#9 6.745       Building without Cython.
#9 6.745       Error: Please make sure the libxml2 and libxslt development packages are installed.
#9 6.745       [end of output]
#9 6.745   
#9 6.745   note: This error originates from a subprocess, and is likely not a problem with pip.
#9 6.746 ERROR: Failed to build 'lxml' when getting requirements to build wheel
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -e .  && pip install pytest:
6.745   × Getting requirements to build wheel did not run successfully.
6.745   │ exit code: 1
6.745   ╰─> [3 lines of output]
6.745       Building lxml version 4.9.4.
6.745       Building without Cython.
```
