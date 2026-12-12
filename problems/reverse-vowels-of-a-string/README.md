**Core Approach**
- Two-pointer technique scanning from both ends to find vowels.
- Swap vowels when both pointers land on vowel characters.

**Key Edge Cases**
- Strings with no vowels (loop exits without swaps).
- Strings where `i` and `j` cross or meet (checked via `i < j` condition).
- Mixed-case vowels handled by including both uppercase and lowercase in the set.