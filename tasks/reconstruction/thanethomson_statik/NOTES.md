# Valid Case: thanethomson/statik

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.7 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.7

unknown — check log output above for details

```
tests/integration/test_custom_markdown_exts.py::TestCustomMarkdownExtensions::test_in_memory FAILED [  2%]
tests/integration/test_issue_49.py::TestForAdditionalPathSegmentInjection::test_issue PASSED [  4%]
tests/integration/test_issue_51.py::TestStaticPagesFromProjectDynamicContext::test_issue PASSED [  6%]
tests/integration/test_md_permalinks.py::TestMarkdownPermalinksExtension::test_in_memory PASSED [  8%]
tests/integration/test_mustache_templates.py::TestStatikMustacheTemplating::test_mustache_templating PASSED [ 10%]
tests/integration/test_self_referencing_models.py::TestSelfReferencingModels::test_self_referencing_models PASSED [ 12%]
tests/integration/test_simple.py::TestSimpleStatikIntegration::test_in_memory PASSED [ 14%]
tests/integration/test_simple.py::TestSimpleStatikIntegration::test_safe_mode PASSED [ 16%]
tests/integration/test_themed.py::TestThemedStatikProject::test_theme1 PASSED [ 18%]
tests/integration/test_themed.py::TestThemedStatikProject::test_theme2 PASSED [ 20%]
tests/modular/test_config.py::TestStatikProjectConfig::test_empty_config PASSED [ 22%]
tests/modular/test_config.py::TestStatikProjectConfig::test_file_config PASSED [ 24%]
tests/modular/test_config.py::TestStatikProjectConfig::test_invalid_config PASSED [ 26%]
tests/modular/test_config.py::TestStatikProjectConfig::test_markdown_config PASSED [ 28%]
tests/modular/test_config.py::TestStatikProjectConfig::test_markdown_extension_config PASSED [ 30%]
tests/modular/test_config.py::TestStatikProjectConfig::test_string_config PASSED [ 32%]
tests/modular/test_config.py::TestStatikProjectConfig::test_themed_config PASSED [ 34%]
tests/modular/test_context.py::TestStatikContext::test_build_context PASSED [ 36%]
tests/modular/test_database.py::TestStatikDatabase::test_database PASSED [ 38%]
tests/modular/test_errors.py::TestStatikErrorHandling::test_complete_error_context PASSED [ 40%]
```

## Why 3.15 installation fails

```
#9 3.779   error: subprocess-exited-with-error
#9 3.779   
#9 3.779   × Getting requirements to build wheel did not run successfully.
#9 3.779   │ exit code: 1
#9 3.779   ╰─> [29 lines of output]
#9 3.779       Traceback (most recent call last):
#9 3.779         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 3.779           main()
#9 3.779           ~~~~^^
#9 3.779         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 3.779           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 3.779                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.779         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 3.779           return hook(config_settings)
#9 3.779         File "/tmp/pip-build-env-2g8eekfv/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 3.779           return self._get_build_requires(config_settings, requirements=[])
#9 3.779                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.779         File "/tmp/pip-build-env-2g8eekfv/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
#9 3.779           self.run_setup()
#9 3.779           ~~~~~~~~~~~~~~^^
```
