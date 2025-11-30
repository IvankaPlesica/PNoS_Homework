import numpy as np

states = [
    (0,0,0), (0,0,1), (0,1,0), (0,2,0), (1,0,0),
    (1,0,1), (1,1,0), (2,0,0), (2,1,0), (3,0,0), (4,0,0)
]

rho_voice = 30 / 12
rho_low   = 0.8 * 0.96 / 3.33 
rho_high  = 0.2 * 0.96 / 3.33   

pi_tilde = []
for v,l,h in states:
    weight = (rho_voice**v / np.math.factorial(v)) * \
             (rho_low**l / np.math.factorial(l)) * \
             (rho_high**h / np.math.factorial(h))
    pi_tilde.append(weight)

G = sum(pi_tilde)

pi = [w / G for w in pi_tilde]

print("States")
for state, p in zip(states, pi):
    print(f"State {state}: = {p:.8f}")
