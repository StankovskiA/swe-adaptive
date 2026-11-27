# Valid Case: zmievsa/autograder

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.10 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.10

unknown — check log output above for details

```
tests/test_examples.py::test_java FAILED                                 [ 25%]
tests/test_examples.py::test_python PASSED                               [ 31%]
tests/test_examples.py::test_multiple_languages PASSED                   [ 37%]
tests/test_examples.py::test_stdout_only FAILED                          [ 43%]
tests/test_examples.py::test_extra_files PASSED                          [ 50%]
tests/test_examples.py::test_extra_cli_args PASSED                       [ 56%]
tests/test_examples.py::test_fibonacci_c PASSED                          [ 62%]
tests/test_examples.py::test_cheating_attempts PASSED                    [ 68%]
tests/test_guide.py::test_c PASSED                                       [ 75%]
tests/test_guide.py::test_cpp PASSED                                     [ 81%]
tests/test_guide.py::test_java FAILED                                    [ 87%]
tests/test_guide.py::test_python PASSED                                  [ 93%]
tests/test_plagiarism.py::test_fibonacci_example PASSED                  [100%]

=================================== FAILURES ===================================
__________________________________ test_java ___________________________________

    def test_java():
>       run_test("java", 100)
```

## Why 3.15 installation fails

```
#9 3.480 ERROR: Package 'autograder' requires a different Python: 3.15.0 not in '<3.12,>=3.8'
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -e .  && pip install pytest pytest-cov" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -e .  && pip install pytest pytest-cov:
2.568   Installing build dependencies: started
2.984   Installing build dependencies: finished with status 'done'
2.985   Checking if build backend supports build_editable: started
3.191   Checking if build backend supports build_editable: finished with status 'done'
3.192   Getting requirements to build editable: started
3.294   Getting requirements to build editable: finished with status 'done'
3.296   Preparing editable metadata (pyproject.toml): started
3.474   Preparing editable metadata (pyproject.toml): finished with status 'done'
3.480 INFO: pip is looking at multiple versions of autograder to determine which version is compatible with other requirements. This could take a while.
3.480 ERROR: Package 'autograder' requires a different Python: 3.15.0 not in '<3.12,>=3.8'
------
_Dockerfile_tmp_zmievsa_autograder_28496:5
--------------------
   4 |     COPY . .
   5 | >>> RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip \
   6 | >>>  && pip install -e . \
```
