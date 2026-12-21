
from collections import deque

class Solution:
    def catMouseGame(self, graph):
        n = len(graph)

        # color[m][c][turn]
        # 0 = Draw, 1 = Mouse wins, 2 = Cat wins
        color = [[[0] * 2 for _ in range(n)] for _ in range(n)]

        # Number of possible moves from each state
        degree = [[[0] * 2 for _ in range(n)] for _ in range(n)]

        MOUSE, CAT = 0, 1

        # Calculate degrees
        for m in range(n):
            for c in range(n):
                degree[m][c][MOUSE] = len(graph[m])
                degree[m][c][CAT] = sum(1 for x in graph[c] if x != 0)

        queue = deque()

        # Terminal states:
        # Mouse reaches hole -> Mouse wins
        # Cat catches mouse -> Cat wins

        for c in range(n):
            for turn in range(2):
                color[0][c][turn] = 1
                queue.append((0, c, turn, 1))

        for m in range(n):
            if m == 0:
                continue

            for turn in range(2):
                color[m][m][turn] = 2
                queue.append((m, m, turn, 2))

        # Process states backward
        while queue:
            m, c, turn, winner = queue.popleft()

            if turn == MOUSE:
                # Previous player was Cat
                parents = [(m, pc, CAT) for pc in graph[c] if pc != 0]
            else:
                # Previous player was Mouse
                parents = [(pm, c, MOUSE) for pm in graph[m]]

            for pm, pc, pt in parents:

                if color[pm][pc][pt] != 0:
                    continue

                # If the previous player can win immediately
                if winner == pt + 1:
                    color[pm][pc][pt] = winner
                    queue.append((pm, pc, pt, winner))

                else:
                    # Otherwise, remove this losing move
                    degree[pm][pc][pt] -= 1

                    # If no winning move remains, opponent wins
                    if degree[pm][pc][pt] == 0:
                        opponent = 3 - (pt + 1)
                        color[pm][pc][pt] = opponent
                        queue.append((pm, pc, pt, opponent))

        return color[1][2][MOUSE]
