
class Solution:
    def goodTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)

        # Map each value to its position in nums2
        pos = [0] * n

        for i, x in enumerate(nums2):
            pos[x] = i

        # Convert nums1 into positions in nums2
        arr = [pos[x] for x in nums1]

        bit = [0] * (n + 1)

        def update(i):
            i += 1
            while i <= n:
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0
            while i > 0:
                total += bit[i]
                i -= i & -i
            return total

        ans = 0

        for i, x in enumerate(arr):
            # Elements before i that are smaller than x
            left = query(x)

            # Elements after i that are greater than x
            right = (n - 1 - x) - (i - left)

            ans += left * right

            update(x)

        return ans
