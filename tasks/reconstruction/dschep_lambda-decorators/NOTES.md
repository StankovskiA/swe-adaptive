# Valid Case: dschep/lambda-decorators

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
tests/test_ssm_parameter_store.py::test_single_param FAILED              [ 93%]
tests/test_ssm_parameter_store.py::test_multi_param FAILED               [ 96%]
tests/test_ssm_parameter_store.py::test_aray_param FAILED                [100%]

=================================== FAILURES ===================================
______________________________ test_single_param _______________________________

    def test_single_param():
        @ssm_parameter_store('/dschep/test')
        def handler(event, context):
            return context.parameters
    
        class Context:
            pass
>       assert handler({}, Context()) == {'/dschep/test': 'f00b4r'}

tests/test_ssm_parameter_store.py:10: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
lambda_decorators.py:755: in wrapper
    ssm = boto3.client("ssm")
```

## Why 3.15 installation fails

```
#9 30.53   error: subprocess-exited-with-error
#9 30.53   
#9 30.53   × Getting requirements to build editable did not run successfully.
#9 30.53   │ exit code: 1
#9 30.53   ╰─> [28 lines of output]
#9 30.53       Traceback (most recent call last):
#9 30.53         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 30.53           main()
#9 30.53           ~~~~^^
#9 30.53         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 30.53           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 30.53                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 30.53         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 157, in get_requires_for_build_editable
#9 30.53           return hook(config_settings)
#9 30.53         File "/tmp/pip-build-env-_udi1a2e/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 481, in get_requires_for_build_editable
#9 30.53           return self.get_requires_for_build_wheel(config_settings)
#9 30.53                  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
#9 30.53         File "/tmp/pip-build-env-_udi1a2e/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 30.53           return self._get_build_requires(config_settings, requirements=[])
#9 30.53                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
