import random
from typing import List

class Solution:

    def __init__(self, nums: List[int]):
        self.original = nums[:]
        self.array = nums[:]

    def reset(self) -> List[int]:
        self.array = self.original[:]
        return self.array

    def shuffle(self) -> List[int]:
        n = len(self.array)
        for i in range(n):
            j = random.randint(i, n - 1)   # inclusive on both ends
            self.array[i], self.array[j] = self.array[j], self.array[i]
        return self.array