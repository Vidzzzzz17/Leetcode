class Solution:
    def maxProduct(self, nums):
        M = 10**5
        a = sorted((abs(x) for x in nums), reverse=True)
        return M * a[0] * a[1]