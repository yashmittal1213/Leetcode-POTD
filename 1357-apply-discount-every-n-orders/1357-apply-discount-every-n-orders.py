class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_multiplier = (100 - discount) / 100
        self.price_map = dict(zip(products, prices))
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        
        total = sum(self.price_map[p] * a for p, a in zip(product, amount))
        
        if self.customer_count % self.n == 0:
            return total * self.discount_multiplier
            
        return float(total)