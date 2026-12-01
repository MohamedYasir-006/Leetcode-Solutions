class Solution:
    def numRabbits(self, answers):
        count = {}

        for ans in answers:
            count[ans] = count.get(ans, 0) + 1

        total = 0

        for ans, freq in count.items():
            group_size = ans + 1
            groups = (freq + group_size - 1) // group_size
            total += groups * group_size

        return total