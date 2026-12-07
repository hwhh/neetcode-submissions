from itertools import groupby

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:        
        result = []
        groups = defaultdict(list)
        for x in strs:
            groups[len(x)].append(x)
        print(groups)
        for group in groups.values():
            lookup = {}
            for word in group:
                sorted_word = ''.join(sorted(word))
                if sorted_word in lookup:
                    result[lookup[sorted_word]].append(word)
                else:
                    result.append([word])
                    lookup[sorted_word] = len(result) - 1
        return result
                 


        # act, cat, hat -> act, act, aht
    

