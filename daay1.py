
class Solution(object):
    def validArrangement(self, pairs):
        from collections import defaultdict

        adj = defaultdict(list)
        indegree = defaultdict(int)
        outdegree = defaultdict(int)

        for a, b in pairs:
            adj[a].append(b)
            outdegree[a] += 1
            indegree[b] += 1

        start = pairs[0][0]

        for a, b in pairs:
            if outdegree[a] - indegree[a] == 1:
                start = a
                break

        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if adj[node]:
                next_node = adj[node].pop()
                stack.append(next_node)
            else:
                path.append(stack.pop())

        path.reverse()

        ans = []

        for i in range(1, len(path)):
            ans.append([path[i - 1], path[i]])

        return ans
