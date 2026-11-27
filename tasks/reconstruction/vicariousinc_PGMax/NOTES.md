# Valid Case: vicariousinc/PGMax

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.10 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.10

unknown — check log output above for details

```
tests/vgroup/test_vgroup.py::test_variable_dict FAILED                   [ 95%]
tests/vgroup/test_vgroup.py::test_nd_variable_array PASSED               [100%]

=================================== FAILURES ===================================
______________________________ test_variable_dict ______________________________

    def test_variable_dict():
        num_states = np.full((4,), fill_value=2)
        with pytest.raises(
            ValueError, match=re.escape("Expected num_states shape (3,). Got (4,).")
        ):
            vgroup.VarDict(variable_names=tuple([0, 1, 2]), num_states=num_states)
    
        num_states = np.full((3,), fill_value=2, dtype=np.float32)
        with pytest.raises(
            ValueError,
            match=re.escape(
                "num_states should be an integer or a NumPy array of dtype int"
            ),
        ):
```

## Why 3.15 installation fails

```
#9 4.067 ERROR: Package 'pgmax' requires a different Python: 3.15.0 not in '<3.11,>=3.7'
#9 4.067 INFO: pip is looking at multiple versions of pgmax to determine which version is compatible with other requirements. This could take a while.
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -e .  && pip install pytest pytest-env pytest-cov" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -e .  && pip install pytest pytest-env pytest-cov:
3.007   Installing build dependencies: started
3.537   Installing build dependencies: finished with status 'done'
3.538   Checking if build backend supports build_editable: started
3.750   Checking if build backend supports build_editable: finished with status 'done'
3.751   Getting requirements to build editable: started
3.854   Getting requirements to build editable: finished with status 'done'
3.856   Preparing editable metadata (pyproject.toml): started
4.056   Preparing editable metadata (pyproject.toml): finished with status 'done'
4.067 ERROR: Package 'pgmax' requires a different Python: 3.15.0 not in '<3.11,>=3.7'
4.067 INFO: pip is looking at multiple versions of pgmax to determine which version is compatible with other requirements. This could take a while.
------
_Dockerfile_tmp_vicariousinc_PGMax_28496:5
--------------------
   4 |     COPY . .
   5 | >>> RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip \
```
