# Valid Case: makew0rld/md2gemini

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
tests/test_links.py::test_link_in_quote_newline FAILED                   [ 33%]
tests/test_list.py::test_normal_list PASSED                              [ 35%]
tests/test_list.py::test_list_with_newline_and_spaces[2] PASSED          [ 36%]
tests/test_list.py::test_list_with_newline_and_spaces[3] PASSED          [ 38%]
tests/test_list.py::test_list_with_newline_and_spaces[4] PASSED          [ 40%]
tests/test_list.py::test_list_with_newline_and_spaces[5] PASSED          [ 41%]
tests/test_list.py::test_list_with_newline_and_spaces[6] PASSED          [ 43%]
tests/test_list.py::test_separate_lists PASSED                           [ 45%]
tests/test_markdown_link.py::test_markdown_path PASSED                   [ 46%]
tests/test_markdown_link.py::test_markdown_path_anchor PASSED            [ 48%]
tests/test_plain.py::test_empty_input PASSED                             [ 50%]
tests/test_plain.py::test_remove_bold PASSED                             [ 51%]
tests/test_plain.py::test_remove_bold_2 PASSED                           [ 53%]
tests/test_plain.py::test_remove_italics PASSED                          [ 55%]
tests/test_plain.py::test_remove_italics_2 PASSED                        [ 56%]
tests/test_plain.py::test_remove_inline_html PASSED                      [ 58%]
tests/test_plain.py::test_convert_html_block PASSED                      [ 60%]
tests/test_quote.py::test_single_line_quote PASSED                       [ 61%]
tests/test_quote.py::test_multiline_quote PASSED                         [ 63%]
tests/test_quote.py::test_quote_with_hard_linebreaks PASSED              [ 65%]
```

## Why 3.15 installation fails

```
#9 4.534   error: subprocess-exited-with-error
#9 4.534   
#9 4.534   × Getting requirements to build editable did not run successfully.
#9 4.534   │ exit code: 1
#9 4.534   ╰─> [28 lines of output]
#9 4.534       Traceback (most recent call last):
#9 4.534         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 4.534           main()
#9 4.534           ~~~~^^
#9 4.534         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 4.534           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 4.534                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 4.534         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 157, in get_requires_for_build_editable
#9 4.534           return hook(config_settings)
#9 4.534         File "/tmp/pip-build-env-lq7izlso/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 481, in get_requires_for_build_editable
#9 4.534           return self.get_requires_for_build_wheel(config_settings)
#9 4.534                  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
#9 4.534         File "/tmp/pip-build-env-lq7izlso/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 4.534           return self._get_build_requires(config_settings, requirements=[])
#9 4.534                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```
