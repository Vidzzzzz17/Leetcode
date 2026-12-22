
class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        offset = n + 1

        bit = [0] * (2 * n + 3)

        def update(i):
            while i < len(bit):
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0
            while i > 0:
                total += bit[i]
                i -= i & -i
            return total

        prefix = 0
        ans = 0

        # Initial prefix sum = 0
        update(offset)

        for x in nums:
            prefix += 1 if x == target else -1

            # Count previous prefix sums smaller than current
            ans += query(offset + prefix - 1)

            update(offset + prefix)

        return ans
