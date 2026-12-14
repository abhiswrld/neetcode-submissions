class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if(len(s) != len(t)):
            return False
        #use two hashmaps and compare them in the end
        hashmap_s = {}
        hashmap_t = {}

        for i in range(len(s)):
            hashmap_s[s[i]] = 1 + hashmap_s.get(s[i], 0)
        for j in range(len(t)):
            hashmap_t[t[j]] = 1 + hashmap_t.get(t[j], 0)
        
        return hashmap_s == hashmap_t