from collections import deque

class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q = deque(range(len(tickets)))
        turns = 0
        while tickets[k] > 0:
            front = q.popleft()
            tickets[front] -= 1
            turns += 1
            if tickets[front] > 0:
                q.append(front)
        return turns