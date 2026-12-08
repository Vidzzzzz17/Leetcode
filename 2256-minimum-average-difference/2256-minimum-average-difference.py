class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        best_idx, best_diff = 0, float('inf')

        for i, x in enumerate(nums):
            prefix += x
            left_avg = prefix // (i + 1)
            right_cnt = n - i - 1
            right_avg = (total - prefix) // right_cnt if right_cnt else 0
            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff, best_idx = diff, i

        return best_idx