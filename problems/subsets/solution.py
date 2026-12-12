class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result = []
        
        def backtrack(path: list[int]) -> None:
            result.append(path[:])  # Add current subset to result
            for i in range(len(path), len(nums)):
                path.append(nums[i])
                backtrack(path)
                path.pop()
        
        backtrack([])
        return result