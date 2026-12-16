from collections import Counter
class Solution:
    def kthDistinct(self, arr, k):
        # code here
        a = Counter(arr)
        count = 0
        for num in arr:
            if a[num] == 1:
                count += 1
                if count == k:
                    return num
        return -1
