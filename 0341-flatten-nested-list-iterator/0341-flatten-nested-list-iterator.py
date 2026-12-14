# NestedInteger interface (normally provided by the judge):
# class NestedInteger:
#     def isInteger(self) -> bool: ...
#     def getInteger(self) -> int: ...
#     def getList(self) -> list: ...

class NestedIterator:

    def __init__(self, nestedList):
        self.stack = nestedList[::-1]

    def next(self) -> int:
        self.hasNext()  # make sure an integer is on top
        return self.stack.pop().getInteger()

    def hasNext(self) -> bool:
        while self.stack:
            if self.stack[-1].isInteger():
                return True
            nested = self.stack.pop().getList()
            self.stack.extend(reversed(nested))
        return False