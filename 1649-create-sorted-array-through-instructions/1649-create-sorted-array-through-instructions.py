
class Solution:
    def createSortedArray(self, instructions: List[int]) -> int:
        MOD = 10**9 + 7
        n = max(instructions)

        bit = [0] * (n + 1)

        def update(i):
            while i <= n:
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0
            while i > 0:
                total += bit[i]
                i -= i & -i
            return total

        cost = 0

        for i, x in enumerate(instructions):
            less = query(x - 1)
            less_or_equal = query(x)
            greater = i - less_or_equal

            cost += min(less, greater)
            cost %= MOD

            update(x)

        return cost
