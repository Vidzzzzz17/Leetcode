from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        cnt = [0] * n
        for i in range(n):
            fi = items[i][0]
            c = 0
            for j in range(n):
                if j != i and items[j][0] % fi == 0:
                    c += 1
            cnt[i] = c

        dp = [0] * (budget + 1)
        for i in range(n):
            p = items[i][1]
            if p > budget:
                continue
            v = 1 + cnt[i]
            # 0/1 pass: first copy, which also triggers the free copies
            for b in range(budget, p - 1, -1):
                if dp[b - p] + v > dp[b]:
                    dp[b] = dp[b - p] + v
            # unbounded pass: extra copies, each worth 1
            for b in range(p, budget + 1):
                if dp[b - p] + 1 > dp[b]:
                    dp[b] = dp[b - p] + 1
        return max(dp)