from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q, ans = deque(), []
        for i in range(len(nums)):
            # Remove elements outside window from front
            if q and q[0] <= i - k:
                q.popleft()
            # Maintain decreasing order: remove smaller elements from back
            while q and nums[q[-1]] < nums[i]:
                q.pop()
            q.append(i)
            # Record front (max) once window is full
            if i >= k - 1:
                ans.append(nums[q[0]])
        return ans