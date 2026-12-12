class Solution:
    def kthMissing(self, arr, k):
        # code here
        for i in range(len(arr)):
            if arr[i] > k + i:
                return k + i
        return k + len(arr)
