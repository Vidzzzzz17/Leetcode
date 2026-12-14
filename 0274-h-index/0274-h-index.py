class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        counts = [0] * (n + 1)

        for c in citations:
            counts[min(c, n)] += 1

        papers = 0
        for h in range(n, -1, -1):
            papers += counts[h]  # papers with at least h citations
            if papers >= h:
                return h