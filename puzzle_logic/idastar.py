def ida_star(start, N, heuristic_func):
    goal = tuple(range(N*N))
    H = heuristic_func
    start_t = tuple(start)

    def neighbors(s):
        z = s.index(0)
        r, c = divmod(z, N)
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if 0 <= nr < N and 0 <= nc < N:
                lst = list(s)
                lst[z], lst[nr*N + nc] = lst[nr*N + nc], lst[z]
                yield tuple(lst)

    def search(path, g, bound):
        node = path[-1]
        f = g + H(list(node), N)

        if f > bound:
            return f
        if node == goal:
            return "FOUND"

        mn = float("inf")
        for nb in neighbors(node):
            if nb not in path:
                path.append(nb)
                t = search(path, g+1, bound)
                if t == "FOUND":
                    return "FOUND"
                if t < mn:
                    mn = t
                path.pop()
        return mn

    bound = H(start, N)
    path = [start_t]

    while True:
        t = search(path, 0, bound)
        if t == "FOUND":
            return [list(p) for p in path], {}

        if t == float("inf"):
            return None, None

        bound = t
