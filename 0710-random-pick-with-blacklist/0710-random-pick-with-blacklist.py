
class Solution:

    def __init__(self, n: int, blacklist: List[int]):
        self.m = n - len(blacklist)
        tail_black = {b for b in blacklist if b >= self.m}
        self.mapping = {}
        cur = self.m
        for b in blacklist:
            if b < self.m:
                while cur in tail_black:
                    cur += 1
                self.mapping[b] = cur
                cur += 1

    def pick(self) -> int:
        r = random.randint(0, self.m - 1)
        return self.mapping.get(r, r)
        