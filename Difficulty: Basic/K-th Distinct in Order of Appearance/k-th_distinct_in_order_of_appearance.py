from collections import Counter
class Solution:
    def kthDistinct(self, arr, k):
        # code here
        a = Counter(arr)
        count = 0
        for i in arr:
            if a[i] == 1:
                count += 1
                if count == k:
                    return i
        return -1
