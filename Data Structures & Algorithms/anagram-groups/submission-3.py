class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = [] 
        mp = {}

        for word in strs:
            sorted_word = sorted(word)

            if "".join(sorted_word) not in mp:
                mp["".join(sorted_word)] = [word] 
            
            else:
                mp["".join(sorted_word)].append(word)
        
        for value in mp.values():
            output.append(value)
        
        return output 
