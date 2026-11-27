# Valid Case: InseeFrLab/torch-fastText

**Python 3.15 installation:** FAILS — this repo is a benchmark candidate.
**Baseline Python 3.12 installation:** PASSES
**Baseline tests:** FAIL — needs manual Dockerfile pinning to pass

## Why tests fail on 3.12

unknown — check log output above for details

```
except LookupError:
                    raise e
        else:
            try:
                root = nltk.data.find(f"{self.subdir}/{self.__name}")
            except LookupError as e:
                try:
>                   root = nltk.data.find(f"{self.subdir}/{zip_name}")

/usr/local/lib/python3.10/site-packages/nltk/corpus/util.py:85: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

resource_name = 'corpora/stopwords.zip/stopwords/'
paths = ['/root/nltk_data', '/usr/local/nltk_data', '/usr/local/share/nltk_data', '/usr/local/lib/nltk_data', '/usr/share/nltk_data', '/usr/local/share/nltk_data', ...]

    def find(resource_name, paths=None):
        """
        Find the given resource by searching through the directories and
        zip files in paths, where a None or empty string specifies an absolute path.
        Returns a corresponding path name.  If the given resource is not
```

## Why 3.15 installation fails

```
#9 1.849 ERROR: Could not find a version that satisfies the requirement torch (from versions: none)
#9 1.849 ERROR: No matching distribution found for torch
#9 ERROR: process "/bin/sh -c pip install --upgrade pip  && pip install -r requirements.txt  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
------
 > [stage-0 5/5] RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip  && pip install -r requirements.txt  && pip install -e .  && pip install pytest:
1.379 Requirement already satisfied: pip in /usr/local/lib/python3.15/site-packages (26.2.1)
1.487 WARNING: Running pip as the 'root' user can result in broken permissions and conflicting behaviour with the system package manager, possibly rendering your system unusable. It is recommended to use a virtual environment instead: https://pip.pypa.io/warnings/venv. Use the --root-user-action option if you know what you are doing and want to suppress this warning.
1.849 ERROR: Could not find a version that satisfies the requirement torch (from versions: none)
1.849 ERROR: No matching distribution found for torch
------
_Dockerfile_tmp_InseeFrLab_torch-fastText_28496:5
--------------------
   4 |     COPY . .
   5 | >>> RUN --mount=type=cache,target=/root/.cache/pip,sharing=shared pip install --upgrade pip \
   6 | >>>  && pip install -r requirements.txt \
   7 | >>>  && pip install -e . \
   8 | >>>  && pip install pytest
   9 |     CMD ["pytest", "tests/", "-v"]
--------------------
ERROR: failed to build: failed to solve: process "/bin/sh -c pip install --upgrade pip  && pip install -r requirements.txt  && pip install -e .  && pip install pytest" did not complete successfully: exit code: 1
```
