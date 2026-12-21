class DSU:
    def __init__(self, n: int) -> None:
        self.rank = [0] * n
        self.parent = list(range(n))

    def find(self, x: int) -> int:
        if self.parent[x] == x:
            return x

        self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        px, py = self.find(x), self.find(y)

        if px == py:
            return False

        if self.rank[py] > self.rank[px]:
            px, py = py, px
        elif self.rank[px] == self.rank[py]:
            self.rank[px] += 1

        self.parent[py] = px
        return True

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu, result = DSU(n), n
    
        for x, y in edges:
            if dsu.union(x, y):
                result -= 1

        return result
