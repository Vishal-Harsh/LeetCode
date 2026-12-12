class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        diff = [0] * (n + 1)
        for l, r, s in bookings:
            diff[l - 1] += s
            diff[r] -= s
        for i in range(1, n):
            diff[i] += diff[i - 1]
        return diff[:n]