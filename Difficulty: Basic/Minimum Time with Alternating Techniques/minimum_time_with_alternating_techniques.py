class Solution:
    def minTime(self, a, b):
        """code here"""
        sum1 = sum(a[i] if i % 2 == 0 else b[i] for i in range(len(a)))
        sum2 = sum(b[i] if i % 2 == 0 else a[i] for i in range(len(a)))
        return min(sum1, sum2)
