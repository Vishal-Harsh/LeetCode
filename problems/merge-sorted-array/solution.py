class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Merges nums2 into nums1 in-place.
        
        Args:
            nums1: Sorted array of length m+n with m valid elements followed by n zeros.
            m: Number of valid elements in nums1.
            nums2: Sorted array of length n.
            n: Number of elements in nums2.
        """
        i = m - 1
        j = n - 1
        k = m + n - 1

        # Iterate backwards from the end, placing larger elements first
        while i >= 0 and j >= 0:
            if nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1
            k -= 1

        # If elements remain in nums2, copy them to the remaining positions
        while j >= 0:
            nums1[k] = nums2[j]
            j -= 1
            k -= 1