# leash roadmap

## v1
- [x] Allow `git status`, `git diff`, `git log`, `git show`, `git branch`, and `python -m unittest`
- [x] Deny everything else, including pipes and other shell metacharacters
- [x] Print `allow` or `deny` and do not run the command
- [x] `python -m unittest test_leash.py` passes

## Later
- [ ] A policy file in the working directory
- [ ] Allow `python file.py` only when that file is inside the working directory

## Not in this repository
- The tool does not execute the command
- No network calls
- No third-party packages
