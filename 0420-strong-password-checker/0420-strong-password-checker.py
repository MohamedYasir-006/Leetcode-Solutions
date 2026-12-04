class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)

        missing = 3 - sum([
            any(c.islower() for c in password),
            any(c.isupper() for c in password),
            any(c.isdigit() for c in password)
        ])

        changes = 0
        one = 0
        two = 0
        i = 2

        while i < n:
            if password[i] == password[i - 1] == password[i - 2]:
                length = 2
                while i < n and password[i] == password[i - 1]:
                    length += 1
                    i += 1

                changes += length // 3

                if length % 3 == 0:
                    one += 1
                elif length % 3 == 1:
                    two += 1
            else:
                i += 1

        if n < 6:
            return max(missing, 6 - n)

        elif n <= 20:
            return max(missing, changes)

        else:
            delete = n - 20

            changes -= min(delete, one)
            changes -= min(max(delete - one, 0), two * 2) // 2
            changes -= max(delete - one - 2 * two, 0) // 3

            return delete + max(missing, changes)