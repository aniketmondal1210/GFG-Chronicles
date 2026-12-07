class Solution:
	def maxDiff(self, arr):
	    # code here
        if len(arr) < 2:
            return 0
        arr.sort()
        maxi = 0
        for i in range(1, len(arr)):
            diff = arr[i] - arr[i - 1]
            if diff > maxi:
                maxi = diff
        return maxi
