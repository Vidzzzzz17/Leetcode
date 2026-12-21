
class Solution:
    def stoneGameVII(self, stones: List[int]) -> int:
        n = len(stones)

        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + stones[i]

        dp = [[0] * n for _ in range(n)]

        for length in range(2, n + 1):
            for left in range(n - length + 1):
                right = left + length - 1

                total = prefix[right + 1] - prefix[left]

                remove_left = total - stones[left] - dp[left + 1][right]
                remove_right = total - stones[right] - dp[left][right - 1]

                dp[left][right] = max(remove_left, remove_right)

        return dp[0][n - 1]

