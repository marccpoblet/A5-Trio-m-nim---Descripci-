def minTrioDegree(n: int, edges: list[list[int]]) -> int:
    if n < 3:
        return -1

    adj_matrix = [[False] * (n + 1) for _ in range(n + 1)]
    adj_list = [[] for _ in range(n + 1)]
    degrees = [0] * (n + 1)
    
    for u, v in edges:
        if not adj_matrix[u][v]:
            adj_matrix[u][v] = True
            adj_matrix[v][u] = True
            adj_list[u].append(v)
            adj_list[v].append(u)
            degrees[u] += 1
            degrees[v] += 1
            
    min_deg = float('inf')
    
    for u, v in edges:
        if u > v:
            u, v = v, u
            
        list_u = adj_list[u]
        list_v = adj_list[v]
        
        if len(list_u) > len(list_v):
            smaller = list_v
            other = u
        else:
            smaller = list_u
            other = v
            
        for w in smaller:
            if w > v and adj_matrix[other][w]:
                deg = degrees[u] + degrees[v] + degrees[w] - 6
                if deg < min_deg:
                    min_deg = deg
                    
    return min_deg if min_deg != float('inf') else -1


if __name__ == "__main__":
    print(minTrioDegree(6, [[1, 2], [1, 3], [2, 3], [1, 4], [2, 5], [3, 6], [4, 5], [5, 6]]))  
    print(minTrioDegree(7, [[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 6], [6, 4], [6, 7]]))  
