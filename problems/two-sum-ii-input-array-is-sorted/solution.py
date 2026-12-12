class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Two-pointer approach on sorted array
        left, right = 0, len(numbers) - 1
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]  # 1-indexed result
            elif total < target:
                left += 1
            else:
                right -= 1
        return []  # Not reached per constraints