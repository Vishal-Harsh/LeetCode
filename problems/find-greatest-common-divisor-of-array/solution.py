from typing import List
import math

def findGCD(nums: List[int]) -> int:
    # GCD of the entire array is the GCD of its min and max values
    return math.gcd(min(nums), max(nums))