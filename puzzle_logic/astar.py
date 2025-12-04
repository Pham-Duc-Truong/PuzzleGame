import heapq

def get_neighbors(s, N):
    z = s.index(0)
    r, c = divmod(z, N)
    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr, nc = r+dr, c+dc
        if 0 <= nr < N and 0 <= nc < N:
            ns = s[:]
            ns[z], ns[nr*N + nc] = ns[nr*N + nc], ns[z]
            yield ns

def a_star(start, N, heuristic_func):
    goal = list(range(N*N))
    H = heuristic_func
    pq = [(H(start, N), 0, tuple(start), [])]
    visited = {tuple(start)}
    info_dict = {}

    while pq:
        f, g, cur, path = heapq.heappop(pq)
        cur = list(cur)
        info_dict[tuple(cur)] = (g, f)

        if cur == goal:
            return path + [cur], info_dict

        for nb in get_neighbors(cur, N):
            t = tuple(nb)
            if t in visited:
                continue
            visited.add(t)

            g_next = g + 1
            f_next = g_next + H(nb, N)
            heapq.heappush(pq, (f_next, g_next, t, path + [cur]))

    return None, None
