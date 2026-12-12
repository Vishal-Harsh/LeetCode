class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        # Filter and sort valid numbers within [lower, upper]
        valid = sorted(x for x in nums if lower <= x <= upper)
        
        if not valid:
            return [[lower, upper]]
        
        result = []
        
        # Handle gap before first valid number
        if valid[0] > lower:
            result.append([lower, valid[0] - 1])
        
        # Handle gaps between consecutive valid numbers
        for i in range(len(valid) - 1):
            if valid[i + 1] - valid[i] > 1:
                result.append([valid[i] + 1, valid[i + 1] - 1])
        
        # Handle gap after last valid number
        if valid[-1] < upper:
            result.append([valid[-1] + 1, upper])
        
        return result