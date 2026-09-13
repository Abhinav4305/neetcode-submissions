class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        for char in s:
            count[char] = count.get(char, 0) + 1
        
        sorted_count = sorted(count.values(), reverse=True)
        n = len(s)
    
        results = []
    
        for num in sorted_count:
            if num + k <= n:
                results.append(num + k)
            
        return results[0]
            



        