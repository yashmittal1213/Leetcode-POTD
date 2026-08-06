class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        
        # Helper function to calculate the product of the digits of a number
        def get_digit_product(num: int) -> int:
            product = 1
            while num > 0:
                product *= num % 10
                num //= 10
            return product
            
        # Start checking from n upwards
        current = n
        while True:
            # If the product of the digits is divisible by t, we found our answer
            if get_digit_product(current) % t == 0:
                return current
                
            # Otherwise, check the next number
            current += 1