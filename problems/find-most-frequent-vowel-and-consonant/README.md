## Brief Overview

- **Core approach**: Use `collections.Counter` to count character frequencies in a single pass. Compute the max count among vowels and among consonants separately, then return their sum.
- **Key edge cases**:
  - Empty string: both `max()` calls return `0` due to `default=0`, giving result `0`.
  - No vowels in string: `max_vowel` is `0`.
  - No consonants in string: `max_consonant` is `0`.
  - Uppercase letters or non-alphabetic characters are treated as consonants (consistent with original behavior since they are not in `'aeiou'`).