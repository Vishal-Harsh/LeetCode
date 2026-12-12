class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        diff = [0] * (n + 1)
        for b in bookings:
            l, r, s = b[0] - 1, b[1], b[2]
            diff[l] += s
            diff[r] -= s
        for i in range(1, n):
            diff[i] += diff[i - 1]
        return diff[:n]