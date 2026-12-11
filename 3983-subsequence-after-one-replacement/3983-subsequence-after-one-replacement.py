class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # suf[i] = latest index in t where s[i:] can start matching
        # (negative if s[i:] cannot be matched)
        suf = [-1] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            suf[i] = j
            j -= 1

        # s is already a subsequence of t
        if suf[0] >= 0:
            return True

        # pre = index in t where the earliest match of s[:i] ends
        pre = -1
        for i, c in enumerate(s):
            # is there a free character in t for the replaced s[i]?
            if suf[i + 1] - pre >= 2:
                return True
            pre = t.find(c, pre + 1)
            if pre == -1:
                break

        return False