
from collections import deque
from typing import List

class Solution:
    def canMouseWin(self, grid: List[str], catJump: int, mouseJump: int) -> bool:
        R, C = len(grid), len(grid[0])

        cells = []
        pos = {}

        for r in range(R):
            for c in range(C):
                if grid[r][c] != '#':
                    pos[(r, c)] = len(cells)
                    cells.append((r, c))

        n = len(cells)

        mouse = pos[next(
            (r, c) for r in range(R) for c in range(C)
            if grid[r][c] == 'M'
        )]

        cat = pos[next(
            (r, c) for r in range(R) for c in range(C)
            if grid[r][c] == 'C'
        )]

        food = pos[next(
            (r, c) for r in range(R) for c in range(C)
            if grid[r][c] == 'F'
        )]

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def get_moves(jump):
            moves = [[] for _ in range(n)]

            for i, (r, c) in enumerate(cells):
                moves[i].append(i)  # Stay in place

                for dr, dc in directions:
                    for step in range(1, jump + 1):
                        nr = r + dr * step
                        nc = c + dc * step

                        if not (0 <= nr < R and 0 <= nc < C):
                            break

                        if grid[nr][nc] == '#':
                            break

                        moves[i].append(pos[(nr, nc)])

            return moves

        mouse_moves = get_moves(mouseJump)
        cat_moves = get_moves(catJump)

        # Reverse transitions:
        # mouse_prev[x] = positions that can move to x
        # cat_prev[x] = positions that can move to x

        mouse_prev = [[] for _ in range(n)]
        cat_prev = [[] for _ in range(n)]

        for i in range(n):
            for j in mouse_moves[i]:
                mouse_prev[j].append(i)

            for j in cat_moves[i]:
                cat_prev[j].append(i)

        # outcome[m][c][turn]
        # 0 = Unknown, 1 = Mouse wins, 2 = Cat wins

        outcome = [[[0, 0] for _ in range(n)] for _ in range(n)]

        # Remaining possible moves for each state.
        degree = [[[0, 0] for _ in range(n)] for _ in range(n)]

        q = deque()

        for m in range(n):
            for c in range(n):
                for turn in range(2):

                    # Terminal states
                    if m == c or c == food:
                        outcome[m][c][turn] = 2
                        q.append((m, c, turn))

                    elif m == food:
                        outcome[m][c][turn] = 1
                        q.append((m, c, turn))

                    else:
                        degree[m][c][turn] = (
                            len(mouse_moves[m])
                            if turn == 0
                            else len(cat_moves[c])
                        )

        # Reverse BFS
        while q:
            m, c, turn = q.popleft()
            result = outcome[m][c][turn]

            if turn == 0:
                # Current state: Mouse's turn.
                # Previous state: Cat's turn.
                predecessors = [
                    (m, pc, 1) for pc in cat_prev[c]
                ]
            else:
                # Current state: Cat's turn.
                # Previous state: Mouse's turn.
                predecessors = [
                    (pm, c, 0) for pm in mouse_prev[m]
                ]

            for pm, pc, pt in predecessors:

                if outcome[pm][pc][pt] != 0:
                    continue

                # Which player is moving in predecessor?
                current_player = 1 if pt == 0 else 2

                # If the current player can choose a winning move,
                # this predecessor is immediately resolved.
                if result == current_player:
                    outcome[pm][pc][pt] = result
                    q.append((pm, pc, pt))

                else:
                    # This move leads to the opponent winning.
                    degree[pm][pc][pt] -= 1

                    # Every possible move loses.
                    if degree[pm][pc][pt] == 0:
                        outcome[pm][pc][pt] = result
                        q.append((pm, pc, pt))

        # Initially it is Mouse's turn.
        return outcome[mouse][cat][0] == 1
