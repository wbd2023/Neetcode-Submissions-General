class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []

        current = [[]]
        for i in range(1, n + 1):
            after = current.copy()

            for candidate in current:
                new = candidate.copy()
                new.append(i)

                if len(new) == k:
                    result.append(new)
                    continue

                after.append(new)

            current = after

        return result
