class Solution:
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        bulky = any(d >= 10**4 for d in (length, width, height)) or length * width * height >= 10**9
        heavy = mass >= 100
        return "Both" if bulky and heavy else "Bulky" if bulky else "Heavy" if heavy else "Neither"