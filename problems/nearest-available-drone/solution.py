class Solution:
    def nearestDrone(self, drones, target):
        min_dist = float('inf')
        result_idx = -1
        for i, (x, y, r) in enumerate(drones):
            dist = abs(x - target[0]) + abs(y - target[1])
            if dist <= r and dist < min_dist:
                min_dist = dist
                result_idx = i
        return result_idx