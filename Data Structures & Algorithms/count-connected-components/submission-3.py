class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjacent = [[] for _ in range(n)]
        for x, y in edges:
            adjacent[x].append(y)
            adjacent[y].append(x)

        queue = deque()
        visited = set()

        result = 0
        for x in range(n):
            if x in visited:
                continue

            if not queue:
                queue.append(x)
                result += 1

            while queue:
                y = queue.popleft()
                visited.add(y)

                for ny in adjacent[y]:
                    if ny in visited:
                        continue

                    queue.append(ny)

        return result
