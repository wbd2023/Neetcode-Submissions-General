class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()

        boats = 0
        left, right = 0, len(people) - 1

        while left <= right:
            lighter, heavier = people[left], people[right]
            boats += 1

            if left == right:
                break

            elif lighter + heavier > limit:
                right -= 1
                continue

            else:
                left += 1
                right -= 1
                continue

        return boats
