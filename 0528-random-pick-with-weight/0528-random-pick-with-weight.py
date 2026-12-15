import random
from bisect import bisect_left
from itertools import accumulate
from typing import List

class Solution:

    def __init__(self, w: List[int]):
        self.prefix = list(accumulate(w))
        self.total = self.prefix[-1]

    def pickIndex(self) -> int:
        target = random.randint(1, self.total)   # inclusive on both ends
        return bisect_left(self.prefix, target)