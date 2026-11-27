# Valid Case: LuminosoInsight/exquisite-corpus

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
tests/test_wordfreq_build.py::test_text_result_same_as_reference[tests/data/extracted-tests/reference/extracted] FAILED [ 84%]
tests/test_wordfreq_build.py::test_text_result_same_as_reference[tests/data/tokenized-tests/reference/tokenized] FAILED [ 86%]
tests/test_wordfreq_build.py::test_text_result_same_as_reference[tests/data/wordfreq-tests/reference/wordfreq] FAILED [ 88%]
tests/test_wordfreq_build.py::test_text_result_same_as_reference[tests/data/messy-counts-tests/reference/messy-counts] FAILED [ 90%]
tests/test_wordfreq_build.py::test_text_result_same_as_reference[tests/data/counts-tests/reference/counts] FAILED [ 92%]
tests/test_wordfreq_build.py::test_text_result_same_as_reference[tests/data/freqs-tests/reference/freqs] FAILED [ 94%]
tests/test_wordfreq_build.py::test_gzipped_result_same_as_reference[tests/data/extracted-tests/reference/extracted] PASSED [ 96%]
tests/test_wordfreq_build.py::test_gzipped_result_same_as_reference[tests/data/tokenized-tests/reference/tokenized] PASSED [ 98%]
tests/test_wordfreq_build.py::test_gzipped_result_same_as_reference[tests/data/wordfreq-tests/reference/wordfreq] PASSED [100%]

=================================== FAILURES ===================================
_ test_text_result_same_as_reference[tests/data/extracted-tests/reference/extracted] _

run_build = None, result = 'tests/data/extracted'
reference = 'tests/reference/extracted'

    @pytest.mark.parametrize(
        'result, reference',
        [
            ('tests/data/' + directory, 'tests/reference/' + directory)
```

## Why 3.15 installation fails

```
#9 3.314   error: subprocess-exited-with-error
#9 3.314   
#9 3.314   × Getting requirements to build wheel did not run successfully.
#9 3.314   │ exit code: 1
#9 3.314   ╰─> [33 lines of output]
#9 3.314       /tmp/pip-install-eqekwymq/snakemake_0ad4e48680e64958aa440e55b78d9a91/versioneer.py:564: SyntaxWarning: "\s" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\s"? A raw string is also an option.
#9 3.314         mo = re.search(r'=\s*"(.*)"', line)
#9 3.314       Traceback (most recent call last):
#9 3.314         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 3.314           main()
#9 3.314           ~~~~^^
#9 3.314         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 3.314           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 3.314                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.314         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 3.314           return hook(config_settings)
#9 3.314         File "/tmp/pip-build-env-c3i0fhsy/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 3.314           return self._get_build_requires(config_settings, requirements=[])
#9 3.314                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 3.314         File "/tmp/pip-build-env-c3i0fhsy/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
```
