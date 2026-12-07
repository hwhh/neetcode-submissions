class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)

        for s in strs:
            groups[self.bucket(s)].append(s)

        return list(groups.values())

    def bucket(self, s):
        chars = [0] * 26

        for c in s:
            chars[ord(c) - ord('a')] += 1

        return tuple(chars)