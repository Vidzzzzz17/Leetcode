class Solution:
    def smallestPalindrome(self, s: str) -> str:
        n = len(s)
        half = "".join(sorted(s[:n // 2]))
        middle = s[n // 2] if n % 2 else ""
        return half + middle + half[::-1]