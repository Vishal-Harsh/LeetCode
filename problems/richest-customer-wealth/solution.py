import builtins

class Solution:
    def maximumWealth(self, accounts: builtins.list[builtins.list[int]]) -> int:
        return max(sum(row) for row in accounts)