# Synthetic fixtures
A: Desktop/Screenshot.png, 2 MB → Pictures
B: Downloads/Screenshot.png, 3 MB → Pictures
C: Desktop/invoice.pdf, 1 MB → Documents, locked
1. Select A+B. Expect 5 MB and a conflict. Neither moves.
2. Exclude B. Select A+C. Expect A to move and C to stay with a reason.
3. Retry while C is locked. Expect no additional moves.
4. Unlock C and retry. Only C moves.
5. Repeat the completed operation. No duplicate files.
