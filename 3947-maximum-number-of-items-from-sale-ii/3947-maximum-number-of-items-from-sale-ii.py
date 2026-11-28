
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:

        n = len(items)

        # Step 1: Count occurrences of each factor
        count = [0] * (n + 1)

        min_price = float('inf')

        for factor, price in items:
            count[factor] += 1
            min_price = min(min_price, price)

        # Step 2: Calculate free copies for each factor
        gain = [0] * (n + 1)

        for i in range(1, n + 1):
            for j in range(i, n + 1, i):
                gain[i] += count[j]

            gain[i] -= 1

        # Step 3: Store profitable items
        deals = []

        for factor, price in items:
            if gain[factor] > 0 and price < 2 * min_price:
                deals.append((price, gain[factor]))

        # Step 4: Sort by price
        deals.sort()

        # Step 5: Buy items with free copies first
        ans = 0

        for price, cnt in deals:

            buy = min(cnt, budget // price)

            ans += buy * 2
            budget -= buy * price

        # Step 6: Spend remaining budget on cheapest item
        ans += budget // min_price

        return ans
