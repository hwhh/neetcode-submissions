class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        c1, c2 = {}, {}
        n = len(s1)

        for c in s1:
            c1[c] = c1.get(c, 0) + 1

        for i in range(len(s2)):
            c2[s2[i]] = c2.get(s2[i], 0) + 1

            if i >= n:
                outgoing = s2[i - n]
                c2[outgoing] -= 1

                if c2[outgoing] == 0:
                    del c2[outgoing]

            if c1 == c2:
                return True

        return False