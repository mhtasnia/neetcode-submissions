class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = defaultdict(list)

        for word in strs:
            #key = ''.join(sorted(word))
            count = [0] * 26

            for c in word:
                count[ord(c) - ord("a")] += 1
            hashmap[tuple(count)].append(word)
            
        return list(hashmap.values())
        