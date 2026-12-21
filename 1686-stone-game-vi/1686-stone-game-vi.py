
class Solution:
    def stoneGameVI(self, aliceValues, bobValues):
        n = len(aliceValues)

        # Sort stones by combined value (descending)
        stones = sorted(
            range(n),
            key=lambda i: aliceValues[i] + bobValues[i],
            reverse=True
        )

        alice = 0
        bob = 0

        for turn, i in enumerate(stones):
            if turn % 2 == 0:
                alice += aliceValues[i]
            else:
                bob += bobValues[i]

        if alice > bob:
            return 1
        elif alice < bob:
            return -1
        else:
            return 0
