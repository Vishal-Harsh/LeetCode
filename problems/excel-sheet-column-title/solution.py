class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = []
        while columnNumber > 0:
            columnNumber, remainder = divmod(columnNumber - 1, 26)
            res.append(chr(remainder + ord('A')))
        return ''.join(reversed(res))