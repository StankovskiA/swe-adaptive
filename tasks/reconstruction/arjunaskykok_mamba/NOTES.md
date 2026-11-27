# Valid Case: arjunaskykok/mamba

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.9 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.9

tests require data files not bundled in the repo

```
test/test_compile.py::TestCompile::test_compile_vyper_file FAILED        [ 26%]
test/test_compile.py::TestCompile::test_compile_solidity_file FAILED     [ 30%]
test/test_init.py::TestInit::test_initialize_project_directory PASSED    [ 34%]
test/test_manifest.py::TestAuth::test_ask_meta_from_user PASSED          [ 38%]
test/test_manifest.py::TestAuth::test_create_contract_types PASSED       [ 42%]
test/test_manifest.py::TestAuth::test_ask_package_version_from_user PASSED [ 46%]
test/test_manifest.py::TestAuth::test_create_sources PASSED              [ 50%]
test/test_manifest.py::TestAuth::test_create_manifest PASSED             [ 53%]
test/test_manifest.py::TestAuth::test_write_manifest PASSED              [ 57%]
test/test_manifest.py::TestAuth::test_pin_manifest FAILED                [ 61%]
test/test_mnemonic.py::TestMnemonic::test_generate_mnemonic PASSED       [ 65%]
test/test_package_manager.py::TestPackageManager::test_install FAILED    [ 69%]
test/test_package_manager.py::TestPackageManager::test_list FAILED       [ 73%]
test/test_package_manager.py::TestPackageManager::test_uninstall FAILED  [ 76%]
test/test_package_manager.py::TestPackageManager::test_find_max_version PASSED [ 80%]
test/test_package_manager.py::TestPackageManager::test_load FAILED       [ 84%]
test/test_package_manager.py::TestPackageManager::test_get_abi FAILED    [ 88%]
test/test_test.py::TestTest::test_get_contract_object FAILED             [ 92%]
test/test_test.py::TestTest::test_eth_tester_fixture PASSED              [ 96%]
test/test_test.py::TestTest::test_get_contract_with_parameters_object FAILED [100%]
```

## Why 3.15 installation fails

```
#9 3.323 ERROR: Ignored the following versions that require a different python version: 0.3.0 Requires-Python >=3.7,<3.10; 0.3.1 Requires-Python >=3.7,<3.10; 0.3.2 Requires-Python >=3.7,<3.11; 0.3.3 Requires-Python >=3.7,<3.11; 0.3.4 Requires-Python >=3.7,<3.11; 0.3.5 Requires-Python >=3.7,<3.11; 0.3.6 Requires-Python >=3.7,<3.11; 0.3.7 Requires-Python >=3.7,<3.11; 6.0.0b1 Requires-Python >=3.7,<3.11; 6.0.0b2 Requires-Python >=3.7,<3.11; 6.0.0b3 Requires-Python >=3.7.2,<3.11; 6.0.0b4 Requires-Python >=3.7.2,<3.11
#9 3.323 ERROR: Could not find a version that satisfies the requirement blake2b-py<0.2,>=0.1.4 (from py-evm) (from versions: 0.1.2, 0.1.3, 0.2.2, 0.3.0, 0.3.1, 0.3.2, 0.4.0)
#9 3.324 ERROR: No matching distribution found for blake2b-py<0.2,>=0.1.4
#9 ERROR: process "/bin/sh -c pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest" did not complete successfully: exit code: 1
------
 > [5/5] RUN pip install --no-cache-dir --upgrade pip  && pip install --no-cache-dir -r requirements.txt  && pip install --no-cache-dir -e .  && pip install --no-cache-dir pytest:
2.718 Collecting web3==5.19.0 (from -r requirements.txt (line 4))
2.865   Downloading web3-5.19.0-py3-none-any.whl.metadata (5.5 kB)
2.991 Collecting eth-tester==0.5.0b4 (from -r requirements.txt (line 5))
3.077   Downloading eth_tester-0.5.0b4-py3-none-any.whl.metadata (32 kB)
3.107 Collecting pytest-mock==3.5.1 (from -r requirements.txt (line 6))
3.204   Downloading pytest_mock-3.5.1-py3-none-any.whl.metadata (14 kB)
3.323 INFO: pip is looking at multiple versions of py-evm to determine which version is compatible with other requirements. This could take a while.
3.323 ERROR: Ignored the following versions that require a different python version: 0.3.0 Requires-Python >=3.7,<3.10; 0.3.1 Requires-Python >=3.7,<3.10; 0.3.2 Requires-Python >=3.7,<3.11; 0.3.3 Requires-Python >=3.7,<3.11; 0.3.4 Requires-Python >=3.7,<3.11; 0.3.5 Requires-Python >=3.7,<3.11; 0.3.6 Requires-Python >=3.7,<3.11; 0.3.7 Requires-Python >=3.7,<3.11; 6.0.0b1 Requires-Python >=3.7,<3.11; 6.0.0b2 Requires-Python >=3.7,<3.11; 6.0.0b3 Requires-Python >=3.7.2,<3.11; 6.0.0b4 Requires-Python >=3.7.2,<3.11
3.323 ERROR: Could not find a version that satisfies the requirement blake2b-py<0.2,>=0.1.4 (from py-evm) (from versions: 0.1.2, 0.1.3, 0.2.2, 0.3.0, 0.3.1, 0.3.2, 0.4.0)
3.324 ERROR: No matching distribution found for blake2b-py<0.2,>=0.1.4
------
_Dockerfile_tmp_arjunaskykok_mamba_25744:5
--------------------
   4 |     COPY . .
```
