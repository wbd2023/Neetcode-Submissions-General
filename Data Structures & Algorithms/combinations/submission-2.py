class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        path = []

        def backtrack(start: int) -> None:
            need = k - len(path)
            if need == 0:
                result.append(path.copy())
                return

            remaining = n - start + 1
            if remaining < need:
                return

            for i in range(start, n + 1):
                path.append(i)
                backtrack(i + 1)
                path.pop()

        backtrack(1)
        return result
