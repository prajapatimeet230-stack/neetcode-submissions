class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = defaultdict(set)
        in_degree = {char : 0 for word in words for char in word}
        for i in range(len(words)-1):
            w1 = words[i]
            w2 = words[i+1]
            min_len = min(len(w1),len(w2))
            if len(w1) >  len(w2) and w1[:min_len] == w2[:min_len]:
                return ""
            
            for j in range(min_len):
                if w1[j] != w2[j] :
                    u , v = w1[j] , w2[j]
                    if v not in graph[u]: 
                        graph[u].add(v)
                        in_degree[v] += 1
                    break
        q = deque()
        for key in in_degree:
            if in_degree[key] == 0 :
                q.append(key)
        res = []
        while q :
            char = q.popleft()
            res.append(char)
            for nei in graph[char]:
                in_degree[nei] -=1 
                if in_degree[nei] == 0:
                    q.append(nei)
                
        if len(res) < len(in_degree):
            return ""
        return "".join(res) 

            


        

            




        
        