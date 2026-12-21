
from typing import List
import random

class Solution:
    def findSecretWord(self, words: List[str], master: 'Master') -> None:

        def match(a, b):
            return sum(x == y for x, y in zip(a, b))

        for _ in range(30):
            if not words:
                return

            # Build the match-count groups for each candidate
            best_word = None
            best_score = float('inf')

            for word in words:
                groups = [0] * 7

                for candidate in words:
                    groups[match(word, candidate)] += 1

                worst_case = max(groups)

                if worst_case < best_score:
                    best_score = worst_case
                    best_word = word

            result = master.guess(best_word)

            if result == 6:
                return

            words = [
                word for word in words
                if match(best_word, word) == result
            ]
