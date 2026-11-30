class Solution:
    def reverseInGroups(self, arr, k):
        """code here"""
        n = len(arr)
        for i in range(0, n, k):
            end = min(i + k, n)
            arr[i:end] = reversed(arr[i:end])
        return arr
