class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()

        boats = 0
        left, right = 0, len(people) - 1

        while left <= right:
            lighter, heavier = people[left], people[right]

            if left == right:
                boats += 1
                break

            if lighter + heavier > limit:
                right -= 1
                boats += 1
                continue

            if lighter + heavier <= limit:
                left += 1
                right -= 1
                boats += 1
                continue

            assert_never()

        return boats
