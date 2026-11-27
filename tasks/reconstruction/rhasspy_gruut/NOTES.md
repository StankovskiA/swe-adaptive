# Valid Case: rhasspy/gruut

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.8 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.8

unknown — check log output above for details

```
tests/test_fr.py::FrenchTestCase::test_liason_adjective_noun FAILED      [  7%]
tests/test_fr.py::FrenchTestCase::test_liason_after_determiner FAILED    [  8%]
tests/test_fr.py::FrenchTestCase::test_liason_pronoun_verb FAILED        [  9%]
tests/test_fr.py::FrenchTestCase::test_liason_tres FAILED                [ 10%]
tests/test_g2p.py::GraphemesToPhonemesTestCase::test_encode_decode PASSED [ 11%]
tests/test_g2p.py::GraphemesToPhonemesTestCase::test_features PASSED     [ 13%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_1 PASSED      [ 14%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_10 PASSED     [ 15%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_12 PASSED     [ 16%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_13 PASSED     [ 17%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_17 PASSED     [ 18%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_19 PASSED     [ 19%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_2 PASSED      [ 20%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_27 PASSED     [ 21%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_28 PASSED     [ 22%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_29 PASSED     [ 23%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_3 PASSED      [ 25%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_30 PASSED     [ 26%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_4 PASSED      [ 27%]
tests/test_golden_rules.py::GoldenRulesTestCase::test_rule_40 PASSED     [ 28%]
```

## Why 3.15 installation fails

```
#9 60.39   error: subprocess-exited-with-error
#9 60.39   
#9 60.39   × Building wheel for libwapiti (pyproject.toml) did not run successfully.
#9 60.39   │ exit code: 1
#9 60.39   ╰─> [53 lines of output]
#9 60.39       running bdist_wheel
#9 60.39       running build
#9 60.39       running build_py
#9 60.39       creating build/lib.linux-x86_64-cpython-315/wapiti
#9 60.39       copying wapiti/api.py -> build/lib.linux-x86_64-cpython-315/wapiti
#9 60.39       copying wapiti/script.py -> build/lib.linux-x86_64-cpython-315/wapiti
#9 60.39       copying wapiti/__init__.py -> build/lib.linux-x86_64-cpython-315/wapiti
#9 60.39       running egg_info
#9 60.39       writing libwapiti.egg-info/PKG-INFO
#9 60.39       writing dependency_links to libwapiti.egg-info/dependency_links.txt
#9 60.39       writing requirements to libwapiti.egg-info/requires.txt
#9 60.39       writing top-level names to libwapiti.egg-info/top_level.txt
#9 60.39       reading manifest file 'libwapiti.egg-info/SOURCES.txt'
#9 60.39       reading manifest template 'MANIFEST.in'
#9 60.39       writing manifest file 'libwapiti.egg-info/SOURCES.txt'
```
