class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        graph = defaultdict(list)
        indegree = {}
        for word in words:
            for char in word:
                if char not in indegree:
                    indegree[char] = 0

        for i in range(len(words)-1):
            w1,w2 = words[i] , words[i+1]
            min_l = min(len(w1) , len(w2))
            found = False
            for j in range(min_l):
                if w1[j] != w2[j]:
                    if w2[j] not in graph[w1[j]]:
                        graph[w1[j]].append(w2[j])
                        indegree[w2[j]] += 1
                    found = True
                    break
                if not found and len(w1) > len(w2):
                    return ""

        q = deque()
        for key,val in indegree.items():
            if val == 0:
                q.append(key)
        order = []
        while q:
            char = q.popleft()
            order.append(char)
            for next_char in graph[char]:
                indegree[next_char] -= 1
                if indegree[next_char] == 0:
                    q.append(next_char)
        if len(order) != len(indegree):
            return ""
        return "".join(order)

        
    
            




            


        

            




        
        