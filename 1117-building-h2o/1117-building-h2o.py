from threading import Barrier, Semaphore
from typing import Callable

class H2O:
    def __init__(self):
        self.hydrogen_slots = Semaphore(2)
        self.oxygen_slots = Semaphore(1)
        self.barrier = Barrier(3)

    def hydrogen(self, releaseHydrogen: Callable[[], None]) -> None:
        with self.hydrogen_slots:
            self.barrier.wait()
            releaseHydrogen()

    def oxygen(self, releaseOxygen: Callable[[], None]) -> None:
        with self.oxygen_slots:
            self.barrier.wait()
            releaseOxygen()