def runningSum(nums):
    cum = [0] * len(nums)
    for i in range(len(nums)):
        cum[i] = nums[i] + (cum[i - 1] if i > 0 else 0)
    return cum