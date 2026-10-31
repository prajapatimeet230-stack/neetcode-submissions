class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = defaultdict(set)
        in_degree = {char : 0 for word in words for char in word}
        for i in range(len(words)-1):
            str1 = words[i]
            str2 = words[i+1]
            min_len = min(len(str1),len(str2))

            if len(str1)>len(str2) and str1[:min_len] == str2[:min_len]:
                return ""

            for j in range(min_len):
                if str1[j] != str2[j]:
                    u,v = str1[j] , str2[j]
                    if v not in graph[u]:
                        graph[u].add(v)
                        in_degree[v] += 1
                    break
        q = deque()
        for char in in_degree:
            if in_degree[char] == 0 :
                q.append(char)
        result = []
        while q :
            char = q.popleft()
            result.append(char)
            for nei in graph[char]:
                in_degree[nei] -=1 
                if in_degree[nei] == 0:
                    q.append(nei)
        if len(result) < len(in_degree):
            return ""
        return "".join(result)


        
        