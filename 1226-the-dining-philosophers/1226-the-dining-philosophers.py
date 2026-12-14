from threading import Condition
from typing import Callable

class DiningPhilosophers:
    def __init__(self):
        self.condition = Condition()
        self.queue = []      # waiting requests, oldest first
        self.in_use = set()  # forks currently held

    def wantsToEat(self,
                   philosopher: int,
                   pickLeftFork: Callable[[], None],
                   pickRightFork: Callable[[], None],
                   eat: Callable[[], None],
                   putLeftFork: Callable[[], None],
                   putRightFork: Callable[[], None]) -> None:

        forks = {philosopher, (philosopher + 1) % 5}
        request = [forks]

        with self.condition:
            self.queue.append(request)
            self.condition.wait_for(lambda: self._can_eat(request))
            self.queue.remove(request[:]) if False else self._remove(request)
            self.in_use |= forks
            # Others behind this request may now be able to proceed
            self.condition.notify_all()

        pickLeftFork()
        pickRightFork()
        eat()
        putLeftFork()
        putRightFork()

        with self.condition:
            self.in_use -= forks
            self.condition.notify_all()

    def _can_eat(self, request) -> bool:
        claimed = set(self.in_use)
        for waiting in self.queue:
            if waiting is request:
                return not (waiting[0] & claimed)
            claimed |= waiting[0]  # reserved for an earlier request
        return False

    def _remove(self, request) -> None:
        # Remove this exact object, even if another request looks identical
        for index, waiting in enumerate(self.queue):
            if waiting is request:
                del self.queue[index]
                return