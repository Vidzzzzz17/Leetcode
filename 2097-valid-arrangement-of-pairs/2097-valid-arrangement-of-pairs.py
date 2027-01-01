
class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        from collections import defaultdict

        adj = defaultdict(list)
        degree = defaultdict(int)

        # Build the directed graph
        for u, v in pairs:
            adj[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Find the starting vertex
        start = pairs[0][0]

        for node, deg in degree.items():
            if deg == 1:
                start = node
                break

        # Hierholzer's algorithm
        path = []

        def dfs(node):
            while adj[node]:
                nxt = adj[node].pop()
                dfs(nxt)

            path.append(node)

        dfs(start)

        # Reverse the path
        path.reverse()

        # Convert vertices into pairs
        ans = []

        for i in range(1, len(path)):
            ans.append([path[i - 1], path[i]])

        return ans

