
- **Core Approach**: Count frequencies of vowels and consonants separately using two dictionaries, then return the sum of the maximum frequency from each category.
- **Key Edge Cases**: 
  - Empty string handling via `default=0` in `max()`.
  - Case-insensitive assumption (problem likely guarantees lowercase input).