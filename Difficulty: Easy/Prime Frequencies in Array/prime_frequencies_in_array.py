from collections import Counter
class Solution:
    def primeFrequency(self, arr, k):
        # code here
        a = Counter(arr)
        def is_prime(n):
            if n < 2:
                return False
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0:
                    return False
            return True
        result = []
        for key, value in a.items():
            if is_prime(value) and value >= k:
                result.append(key)
        return sorted(result)
