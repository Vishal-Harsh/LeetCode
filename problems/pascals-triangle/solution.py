from typing import List


class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        \"\"\"Generate Pascal's Triangle for a given number of rows.\"\"\"
        result = []
        for i in range(numRows):
            row = [1] * (i + 1)
            for j in range(1, i):
                row[j] = result[-1][j - 1] + result[-1][j]
            result.append(row)
        return result