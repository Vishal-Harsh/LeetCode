class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        max_light = max(lights)
        waiting_time = 0
        for t in arrivalTime:
            r = t % period
            if r >= max_light:
                waiting_time = max(waiting_time, period - r)
        return waiting_time