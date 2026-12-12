class Solution:
    def summaryRanges(self, nums):
        if not nums:
            return []
        
        res = []
        start = end = nums[0]
        
        for i in range(1, len(nums)):
            if nums[i] == end + 1:
                end = nums[i]
            else:
                res.append(str(start) if start == end else f"{start}->{end}")
                start = end = nums[i]
        
        res.append(str(start) if start == end else f"{start}->{end}")
        return res