class Solution:
    def arrayTraversalReverse(self, arr, n):
        # code here
        for i in range(n):
            print(arr[n-i-1], end=" ")
