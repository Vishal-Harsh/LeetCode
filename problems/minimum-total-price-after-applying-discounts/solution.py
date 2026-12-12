class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        prices.sort(reverse=True)
        discounts.sort(reverse=True)

        total = 0.0
        for i, j in zip(prices, discounts):
            total += i * (1 - j / 100)

        total += sum(prices[len(discounts):])

        return total