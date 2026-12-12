class Solution:
    def minBishopMoves(self, source: list[int], target: list[int]) -> int:
        sr, sc = source
        tr, tc = target
        if source == target:
            return 0
        # Bishop moves only on same-colored squares (row+col % 2 == target row+col % 2)
        if (sr + sc) % 2 != (tr + tc) % 2:
            return -1
        # On same diagonal: 1 move
        if abs(sr - tr) == abs(sc - tc):
            return 1
        # Otherwise: 2 moves
        return 2