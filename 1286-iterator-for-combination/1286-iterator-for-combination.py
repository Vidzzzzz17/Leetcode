class CombinationIterator:

    def __init__(self, characters: str, combinationLength: int):
        self.chars = characters
        self.k = combinationLength
        self.indices = list(range(combinationLength))
        self.has_next = True

    def next(self) -> str:
        result = "".join(self.chars[i] for i in self.indices)
        self._advance()
        return result

    def hasNext(self) -> bool:
        return self.has_next

    def _advance(self) -> None:
        n, k = len(self.chars), self.k

        i = k - 1
        while i >= 0 and self.indices[i] == n - k + i:
            i -= 1

        if i < 0:
            self.has_next = False
            return

        self.indices[i] += 1
        for j in range(i + 1, k):
            self.indices[j] = self.indices[j - 1] + 1


operations = ["CombinationIterator","next","hasNext","next","hasNext","next","hasNext"]
arguments = [["abc", 2], [], [], [], [], [], []]

iterator = CombinationIterator(*arguments[0])
output = [None]

for operation, args in zip(operations[1:], arguments[1:]):
    output.append(getattr(iterator, operation)(*args))

print(output)
# [None, 'ab', True, 'ac', True, 'bc', False]