from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        freq = [0] * (n + 1)
        for f, _ in items:
            freq[f] += 1

        # total[f] = number of items whose factor is a multiple of f
        total = [0] * (n + 1)
        for f in range(1, n + 1):
            s = 0
            for k in range(f, n + 1, f):
                s += freq[k]
            total[f] = s

        m = min(p for _, p in items)
        order = sorted(range(n), key=lambda i: items[i][1])

        rem = budget
        c = 0
        for i in order:
            f, p = items[i]
            if p >= 2 * m:
                break
            cnt = total[f] - 1
            if cnt == 0:
                continue
            t = min(cnt, rem // p)
            c += t
            rem -= t * p
            if t < cnt:
                break
        return 2 * c + rem // m