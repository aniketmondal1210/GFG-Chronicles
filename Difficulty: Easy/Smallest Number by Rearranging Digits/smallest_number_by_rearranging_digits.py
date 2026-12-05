class Solution:
    def minimumNumber(self, s):
        # code here
        digits = sorted(s)
        first_non_zero = -1
        for i in range(len(digits)):
            if digits[i] != '0':
                first_non_zero = i
                break
        if first_non_zero == -1:
            return '0' * len(digits)
        result = digits[first_non_zero]
        for i in range(len(digits)):
            if i != first_non_zero:
                result += digits[i]
        return result
