# Release checks

Block the release if any check could lose a file.

## Automated by check.py

- [x] The preview changes nothing
- [x] Count and size match the edge cases
- [x] Both files survive a name conflict
- [x] Every file left behind has a reason
- [x] Retrying or repeating never moves a file twice

## Manual, not tested: there is no screen yet

- [ ] The conflict and its reason are visible at 390 px and 1440 px
- [ ] Every action works from the keyboard
