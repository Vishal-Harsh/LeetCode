class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        # Create a combined list from the valid portions of nums1 and nums2
        k = []
        for i in range(m):
            k.append(nums1[i])
        for j in range(n):
            k.append(nums2[j])

        # Sort the combined list and copy back to nums1
        k.sort()
        for x in range(m+n):
            nums1[x] = k[x]