class Solution:
    def simplifiedFractions(self, n: int) -> list[str]:
        result = []

        for denominator in range(2, n + 1):
            for numerator in range(1, denominator):
                a = numerator
                b = denominator

                while b:
                    a, b = b, a % b

                if a == 1:
                    result.append(str(numerator) + "/" + str(denominator))

        return result