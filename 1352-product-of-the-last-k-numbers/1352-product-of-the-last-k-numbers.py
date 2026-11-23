class ProductOfNumbers:

    def __init__(self):
        # Initialize with 1 to handle prefix division cleanly
        self.prefix = [1]

    def add(self, num: int) -> None:
        if num == 0:
            # Reset prefix products because any product including this 0 becomes 0
            self.prefix = [1]
        else:
            self.prefix.append(self.prefix[-1] * num)

    def getProduct(self, k: int) -> int:
        # If k >= len(self.prefix), a 0 was encountered within the last k elements
        if k >= len(self.prefix):
            return 0
        # Divide the total prefix product by the prefix product right before the last k elements
        return self.prefix[-1] // self.prefix[-1 - k]