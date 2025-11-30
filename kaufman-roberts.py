import math

C = 4 

rho_voice = 30.0 / 12.0
rho_low   = 0.8 * 0.96 / 3.33
rho_high  = 0.2 * 0.96 / 3.33

rho = {'voice': rho_voice, 'low': rho_low, 'high': rho_high}
b   = {'voice': 1, 'low': 2, 'high': 3}

g = [0.0] * (C + 1)
g[0] = 1.0
for c in range(1, C + 1):
    s = 0.0
    for cls in ['voice', 'low', 'high']:
        bj = b[cls]
        if c - bj >= 0:
            s += bj * rho[cls] * g[c - bj]
    g[c] = s / c

Gsum = sum(g)
q = [val / Gsum for val in g]

B = {}
for cls in ['voice', 'low', 'high']:
    bj = b[cls]
    blocked_sum = sum(q[c] for c in range(C - bj + 1, C + 1))
    B[cls] = blocked_sum
