class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        diff = [0] * n
        for l, r, s in bookings:
            diff[l - 1] += s
            if r < n:
                diff[r] -= s
        for i in range(1, n):
            diff[i] += diff[i - 1]
        return diff