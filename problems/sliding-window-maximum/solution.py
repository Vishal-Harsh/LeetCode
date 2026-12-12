from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q = deque()
        ans = []
        # Initialize deque for first window
        for i in range(k):
            while q and nums[q[-1]] < nums[i]:
                q.pop()
            q.append(i)
        ans.append(nums[q[0]])
        # Slide window
        for i in range(k, len(nums)):
            # Remove out-of-window index
            if q[0] == i - k:
                q.popleft()
            # Maintain monotonic decreasing stack
            while q and nums[q[-1]] < nums[i]:
                q.pop()
            q.append(i)
            ans.append(nums[q[0]])
        return ans