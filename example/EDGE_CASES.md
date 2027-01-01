# Edge cases

| File | From | To | Size | State |
|---|---|---|---|---|
| A | Desktop/Screenshot.png | Pictures | 2 MB | |
| B | Downloads/Screenshot.png | Pictures | 3 MB | |
| C | Desktop/invoice.pdf | Documents | 1 MB | locked |

Run these in order. `check.py` covers all six.

1. Select A and B. The preview shows 2 files, 5 MB. Neither moves: name conflict.
2. Select A and C. A moves. C stays, with the reason "locked".
3. Retry C while it is locked. Nothing moves.
4. Unlock C and retry. Only C moves.
5. Repeat A and C. Nothing moves twice.
6. Select B on its own. It stays, because A already has that name.
