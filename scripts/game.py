# Independent check of Note III (D.U.D.E.N.E.Y.).
import sys
from functools import lru_cache

def pearls_explicit(Y, N):
    # explicit state (n, banned) ; lose(n,b) = no move a != b, a<=min(Y,n), with lose(n-a,a)
    lose = [[False]*(Y+2) for _ in range(N+1)]  # banned index 0 = none
    for n in range(N+1):
        for b in range(Y+1):
            win = False
            for a in range(1, min(Y, n)+1):
                if a != b and lose[n-a][a]:
                    win = True; break
            lose[n][b] = not win
    return [n for n in range(N+1) if lose[n][0]]

def W_table(Y, N):
    W = []
    for n in range(N+1):
        s = []
        for a in range(1, min(Y, n)+1):
            w = W[n-a]
            if len(w) == 0 or (len(w) == 1 and w[0] == a):
                s.append(a)
        W.append(s)
    return W

def pearls(Y, N):
    W = W_table(Y, N)
    return [n for n in range(N+1) if not W[n]]

def gaps(p):
    return [p[i+1]-p[i] for i in range(len(p)-1)]

def v2(n):
    c = 0
    while n % 2 == 0: n//=2; c+=1
    return c

# 1. recurrence vs explicit
for Y in range(1, 25):
    N = 40*(Y+2)
    assert pearls_explicit(Y, N) == pearls(Y, N), Y
print("recurrence (3) == explicit game for Y=1..24")

# 2. equal-gap criterion
bad = []
for Y in range(1, 1025):
    E = Y+1
    N = 40*E
    g = gaps(pearls(Y, N))
    allE = len(g) > 0 and all(x == E for x in g) and len(g) >= 38
    pred = (v2(E) % 2 == 0)
    if allE != pred: bad.append((Y, g[:6]))
print("equal-gap criterion mismatches (40 blocks, Y<=1024):", bad[:10], len(bad))

# 3. long period family
for k in range(2, 9):
    E = 2**(2*k+1); Y = E-1; D = E+1
    reps = 4
    N = reps*(k*E + D) + 2*D
    g = gaps(pearls(Y, N))
    expect = ([D] + [E]*k)*reps
    print(k, Y, g[:len(expect)] == expect, g[:k+2])
