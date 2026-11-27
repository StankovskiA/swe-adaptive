# Valid Case: Orange-OpenSource/pyDcop

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
tests/api/test_api_distribute_ilp_compref.py::test_api_distribute_maxsum_ilp_compref FAILED [  0%]
tests/api/test_api_distribute_ilp_compref.py::test_api_distribute_dsa_ilp_compref FAILED [  1%]
tests/api/test_api_distribute_ilp_fgdp.py::test_api_distribute_maxsum_ilp_fgdp FAILED [  1%]
tests/api/test_api_distribute_ilp_fgdp.py::test_api_distribute_dsa_ilp_fgdp FAILED [  1%]
tests/api/test_api_distribute_oneagent.py::test_api_distribute_maxsum_oneagent PASSED [  1%]
tests/api/test_api_distribute_oneagent.py::test_api_distribute_dsa_oneagent PASSED [  1%]
tests/api/test_api_graph.py::test_api_cg_creation_dsa PASSED             [  1%]
tests/api/test_api_graph.py::test_api_cg_creation_mgm PASSED             [  1%]
tests/api/test_api_graph.py::test_api_cg_creation_mgm2 PASSED            [  1%]
tests/api/test_api_solve.py::test_api_solve_maxsum PASSED                [  1%]
tests/api/test_api_solve.py::test_api_solve_dsa PASSED                   [  2%]
tests/api/test_api_solve.py::test_api_solve_dsatuto PASSED               [  2%]
tests/api/test_api_solve.py::test_api_solve_mgm PASSED                   [  2%]
tests/api/test_api_solve.py::test_api_solve_mgm2 PASSED                  [  2%]
tests/api/test_api_solve.py::test_api_solve_dpop PASSED                  [  2%]
tests/dcop_cli/test_distribute.py::GraphColoring1::test_adhoc_constraints_hypergraph FAILED [  2%]
tests/dcop_cli/test_distribute.py::GraphColoring1::test_adhoc_factorgraph FAILED [  2%]
tests/dcop_cli/test_distribute.py::GraphColoring1::test_adhoc_pseudotree SKIPPED [  2%]
tests/dcop_cli/test_distribute.py::GraphColoring1::test_ilp_compref_constraints_hypergraph FAILED [  2%]
tests/dcop_cli/test_distribute.py::GraphColoring1::test_ilp_compref_factorgraph FAILED [  3%]
```

## Why 3.15 installation fails

```
#9 5.938   error: subprocess-exited-with-error
#9 5.938   
#9 5.938   × Preparing metadata (pyproject.toml) did not run successfully.
#9 5.938   │ exit code: 1
#9 5.938   ╰─> [30 lines of output]
#9 5.938       Running from numpy source directory.
#9 5.938       <string>:390: UserWarning: Unrecognized setuptools command, proceeding with generating Cython sources and expanding templates
#9 5.938       /tmp/pip-install-hkd3d8tw/numpy_b4769bc1cac84c5680ea123daff3a2ed/numpy/distutils/misc_util.py:476: SyntaxWarning: "is" with 'str' literal. Did you mean "=="?
#9 5.938         return is_string(s) and ('*' in s or '?' is s)
#9 5.938       Traceback (most recent call last):
#9 5.938         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 5.938           main()
#9 5.938           ~~~~^^
#9 5.938         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 5.938           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 5.938                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 5.938         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 175, in prepare_metadata_for_build_wheel
#9 5.938           return hook(metadata_directory, config_settings)
#9 5.938         File "/tmp/pip-build-env-nxeliujk/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 380, in prepare_metadata_for_build_wheel
#9 5.938           self.run_setup()
```
