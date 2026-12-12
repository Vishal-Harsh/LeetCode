
- **Core approach**: Single-pass scan tracking current streak; update global max on each valid extension or reset on break.
- **Key edge cases**: Empty array (return 0), single element (return 1), all decreasing (return 1).
