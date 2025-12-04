def manhattan(s, N):
    return sum(abs(divmod(v, N)[0] - divmod(i, N)[0]) +
               abs(divmod(v, N)[1] - divmod(i, N)[1])
               for i, v in enumerate(s) if v)

def h1(s, N):
    return sum(v and v != i for i, v in enumerate(s))

def h4(s, N):
    return sum(((divmod(v, N)[0]-divmod(i, N)[0])**2 +
                (divmod(v, N)[1]-divmod(i, N)[1])**2)**0.5
               for i, v in enumerate(s) if v)

def h3(s, N):
    # linear conflict
    man = manhattan(s, N)
    c = 0
    for r in range(N):
        row = s[r*N:(r+1)*N]
        for i in range(N):
            for j in range(i+1, N):
                a, b = row[i], row[j]
                if a and b and a//N == b//N and a > b:
                    c += 1
    return man + 2*c

def linear_conflict(state, N):
    man = 0
    lc = 0
    for i in range(N):
        for j in range(N):
            val = state[i*N + j]
            if val == 0:
                continue
            goal_r, goal_c = divmod(val, N)
            man += abs(goal_r - i) + abs(goal_c - j)
            # Linear Conflict: cùng hàng
            if goal_r == i:
                for k in range(j+1, N):
                    val2 = state[i*N + k]
                    if val2 != 0 and divmod(val2, N)[0] == i and val > val2:
                        lc += 2
            # Linear Conflict: cùng cột
            if goal_c == j:
                for k in range(i+1, N):
                    val2 = state[k*N + j]
                    if val2 != 0 and divmod(val2, N)[1] == j and val > val2:
                        lc += 2
    return man + lc

