from collections import Counter
class Solution:
    def isArrayPresent(self, a, b):
        # code here
        frequency = Counter(a)
        for i in b:
            if frequency[i] < 1:
                return False
            frequency[i] -= 1
        return True
