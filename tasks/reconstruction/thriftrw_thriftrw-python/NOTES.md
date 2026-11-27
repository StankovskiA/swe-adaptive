# Valid Case: thriftrw/thriftrw-python

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
tests/protocol/test_binary.py::test_reader_and_writer[STRUCT-bs50-spec50-value50] FAILED [ 42%]
tests/protocol/test_binary.py::test_reader_and_writer[LIST-bs51-spec51-value51] PASSED [ 42%]
tests/protocol/test_binary.py::test_reader_and_writer[LIST-bs52-spec52-value52] FAILED [ 42%]
tests/protocol/test_binary.py::test_reader_and_writer_noorder[map1] PASSED [ 43%]
tests/protocol/test_binary.py::test_reader_and_writer_noorder[map2] PASSED [ 43%]
tests/protocol/test_binary.py::test_reader_and_writer_noorder[set1] PASSED [ 43%]
tests/protocol/test_binary.py::test_reader_and_writer_noorder[set2] PASSED [ 44%]
tests/protocol/test_binary.py::test_input_too_short[BOOL-spec0-bs0] PASSED [ 44%]
tests/protocol/test_binary.py::test_input_too_short[BYTE-spec1-bs1] PASSED [ 44%]
tests/protocol/test_binary.py::test_input_too_short[DOUBLE-spec2-bs2] PASSED [ 45%]
tests/protocol/test_binary.py::test_input_too_short[I16-spec3-bs3] PASSED [ 45%]
tests/protocol/test_binary.py::test_input_too_short[I32-spec4-bs4] PASSED [ 45%]
tests/protocol/test_binary.py::test_input_too_short[I64-spec5-bs5] PASSED [ 46%]
tests/protocol/test_binary.py::test_input_too_short[BINARY-spec6-bs6] PASSED [ 46%]
tests/protocol/test_binary.py::test_input_too_short[BINARY-spec7-bs7] PASSED [ 46%]
tests/protocol/test_binary.py::test_input_too_short[BINARY-spec8-bs8] PASSED [ 47%]
tests/protocol/test_binary.py::test_input_too_short[STRUCT-spec9-bs9] PASSED [ 47%]
tests/protocol/test_binary.py::test_input_too_short[STRUCT-spec10-bs10] PASSED [ 47%]
tests/protocol/test_binary.py::test_input_too_short[STRUCT-spec11-bs11] PASSED [ 47%]
tests/protocol/test_binary.py::test_input_too_short[MAP-spec12-bs12] PASSED [ 48%]
```

## Why 3.15 installation fails

```
#9 12.21   error: subprocess-exited-with-error
#9 12.21   
#9 12.21   × Building editable for thriftrw (pyproject.toml) did not run successfully.
#9 12.21   │ exit code: 1
#9 12.21   ╰─> [36 lines of output]
#9 12.21       /tmp/pip-build-env-123k4vog/overlay/lib/python3.15/site-packages/setuptools/_distutils/dist.py:318: UserWarning: Unknown distribution option: 'tests_require'
#9 12.21         warnings.warn(msg)
#9 12.21       /tmp/pip-build-env-123k4vog/overlay/lib/python3.15/site-packages/setuptools/dist.py:765: SetuptoolsDeprecationWarning: License classifiers are deprecated.
#9 12.21       !!
#9 12.21       
#9 12.21               ********************************************************************************
#9 12.21               Please consider removing the following classifiers in favor of a SPDX license expression:
#9 12.21       
#9 12.21               License :: OSI Approved :: MIT License
#9 12.21       
#9 12.21               See https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license for details.
#9 12.21               ********************************************************************************
#9 12.21       
#9 12.21       !!
#9 12.21         self._finalize_license_expression()
```
