
class Solution:
    def countRatioSubarrays(self, nums: List[int], a: int, b: int) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            even = 0
            odd = 0

            for j in range(i, n):
                if nums[j] % 2 == 0:
                    even += 1
                else:
                    odd += 1

                if odd > 0 and even * b <= odd * a:
                    ans += 1

        return ans

