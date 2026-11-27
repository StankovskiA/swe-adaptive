# Valid Case: lyz-code/pydo

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
[gw14] [ 46%] FAILED tests/e2e/test_cli.py::TestFrozen::test_print_frozen_report 
tests/e2e/test_cli.py::TestFrozen::test_print_frozen_report_can_specify_filter 
tests/unit/test_views.py::test_print_report_raises_error_on_bad_report_configuration[reports.task_reports.open.sort-The sort configuration of the open report is not a list.] 
[gw7] [ 47%] PASSED tests/e2e/test_cli.py::TestFreeze::test_freeze_task_by_parent_id 
tests/e2e/test_cli.py::TestAreas::test_print_areas_report 
[gw3] [ 47%] PASSED tests/unit/test_views.py::test_remove_null_columns_removes_columns_if_all_nulls 
tests/unit/test_views.py::test_task_report_can_print_tags 
[gw13] [ 48%] PASSED tests/e2e/test_cli.py::TestThaw::test_thaw_accepts_filter_of_tasks 
tests/e2e/test_cli.py::TestRecurring::test_print_recurring_report 
[gw11] [ 48%] PASSED tests/e2e/test_cli.py::TestTags::test_print_tags_handles_no_tags 
[gw18] [ 49%] PASSED tests/unit/test_views.py::test_print_report_raises_error_on_bad_report_configuration[reports.task_attribute_labels-The labels configuration of the reports is not a dictionary.] 
tests/unit/test_views.py::test_areas_prints_only_counts_open_tasks 
tests/unit/test_views.py::test_print_report_raises_error_on_bad_report_configuration[reports.task_reports.open.columns-The columns configuration of the open report is not a list.] 
[gw2] [ 49%] FAILED tests/e2e/test_cli.py::TestOpen::test_print_open_report 
tests/unit/test_services.py::TestTaskDoAndDel::test_close_child_task_with_delete_parent_true_also_do_parent[do_tasks-done] 
[gw12] [ 50%] PASSED tests/unit/test_views.py::test_print_report_raises_error_on_bad_report_configuration[reports.task_reports.open.sort-The sort configuration of the open report is not a list.] 
tests/unit/test_views.py::TestSorting::test_sort_accepts_one_argument_in_descending 
[gw12] [ 50%] PASSED tests/unit/test_views.py::TestSorting::test_sort_accepts_one_argument_in_descending 
tests/unit/model/test_date.py::test_convert_date_accepts_human_string[mon-starting_date1-expected_date1] 
[gw16] [ 51%] FAILED tests/e2e/test_cli.py::TestReport::test_print_report_can_specify_filter
```

## Why 3.15 installation fails

```
#9 4.428   error: subprocess-exited-with-error
#9 4.428   
#9 4.428   × Getting requirements to build wheel did not run successfully.
#9 4.428   │ exit code: 1
#9 4.428   ╰─> [24 lines of output]
#9 4.428       Traceback (most recent call last):
#9 4.428         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 389, in <module>
#9 4.428           main()
#9 4.428           ~~~~^^
#9 4.428         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 373, in main
#9 4.428           json_out["return_val"] = hook(**hook_input["kwargs"])
#9 4.428                                    ~~~~^^^^^^^^^^^^^^^^^^^^^^^^
#9 4.428         File "/usr/local/lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/_in_process.py", line 143, in get_requires_for_build_wheel
#9 4.428           return hook(config_settings)
#9 4.428         File "/tmp/pip-build-env-zy9ukxca/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 333, in get_requires_for_build_wheel
#9 4.428           return self._get_build_requires(config_settings, requirements=[])
#9 4.428                  ~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#9 4.428         File "/tmp/pip-build-env-zy9ukxca/overlay/lib/python3.15/site-packages/setuptools/build_meta.py", line 301, in _get_build_requires
#9 4.428           self.run_setup()
#9 4.428           ~~~~~~~~~~~~~~^^
```
