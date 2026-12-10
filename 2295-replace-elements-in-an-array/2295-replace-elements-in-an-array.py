from typing import List

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        index = {value: i for i, value in enumerate(nums)}

        for old, new in operations:
            i = index.pop(old)
            nums[i] = new
            index[new] = i

        return nums