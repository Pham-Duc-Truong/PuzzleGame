import random

def is_solvable(state, N):
    inv = 0
    arr = [x for x in state if x != 0]

    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] > arr[j]:
                inv += 1

    if N % 2 == 1:
        return inv % 2 == 0   # N lẻ

    zero_row = N - (state.index(0) // N)
    return (zero_row % 2 == 0) ^ (inv % 2 == 1)


def shuffle_state_solvable(N):
    state = list(range(N*N))
    while True:
        random.shuffle(state)
        if is_solvable(state, N):
            return state
def shuffle_state_easy(N, steps=20):
    state = list(range(N * N))
    zero = N * N - 1

    moves = [-1, 1, -N, N]

    for _ in range(steps):
        r, c = divmod(zero, N)
        possible = []

        for m in moves:
            nz = zero + m
            if 0 <= nz < N * N:
                nr, nc = divmod(nz, N)
                if abs(nr - r) + abs(nc - c) == 1:
                    possible.append(nz)

        if possible:
            nxt = random.choice(possible)
            state[zero], state[nxt] = state[nxt], state[zero]
            zero = nxt

    return state
