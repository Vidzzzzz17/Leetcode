
from typing import List

class Solution:
    def countRatioSubarrays(self, nums: List[int], a: int, b: int) -> int:
        prefix = [0]

        for num in nums:
            if num % 2 == 0:
                prefix.append(prefix[-1] + b)
            else:
                prefix.append(prefix[-1] - a)

        vals = sorted(set(prefix))
        rank = {v: i + 1 for i, v in enumerate(vals)}

        m = len(vals)
        bit = [0] * (m + 1)

        def update(i):
            while i <= m:
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0
            while i > 0:
                total += bit[i]
                i -= i & -i
            return total

        ans = 0
        seen = 0

        for p in prefix:
            idx = rank[p]

            # Previous prefix sums >= current prefix sum
            ans += seen - query(idx - 1)

            update(idx)
            seen += 1

        return ans
