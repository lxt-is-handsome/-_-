# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# =========================
# Reaction rate equations
# =========================

# Single reaction: A -> B
def single_reaction(C, t, k):
    A = C[0]
    dAdt = -k * A
    return [dAdt]

# Series reaction: A -> B -> C
def series_reaction(C, t, k1, k2):
    A, B, Cc = C
    dAdt = -k1 * A
    dBdt = k1 * A - k2 * B
    dCdt = k2 * B
    return [dAdt, dBdt, dCdt]

# Parallel reaction: A -> B, A -> C
def parallel_reaction(C, t, k1, k2):
    A, B, Cc = C
    dAdt = -(k1 + k2) * A
    dBdt = k1 * A
    dCdt = k2 * A
    return [dAdt, dBdt, dCdt]

# =========================
# Main program
# =========================

print("Chemical Reaction Rate Simulator")
print("--------------------------------")
print("1: Single reaction (A -> B)")
print("2: Series reaction (A -> B -> C)")
print("3: Parallel reaction (A -> B, A -> C)")

choice = int(input("Please choose reaction type (1/2/3): "))

t_end = float(input("Enter reaction time (seconds): "))
t = np.linspace(0, t_end, 500)

plt.figure()

if choice == 1:
    A0 = float(input("Enter initial concentration of A: "))
    k = float(input("Enter rate constant k: "))

    C0 = [A0]
    sol = odeint(single_reaction, C0, t, args=(k,))

    plt.plot(t, sol[:, 0], label='[A]')
    plt.title("Single Reaction: A -> B")

elif choice == 2:
    A0 = float(input("Enter initial concentration of A: "))
    k1 = float(input("Enter rate constant k1 (A -> B): "))
    k2 = float(input("Enter rate constant k2 (B -> C): "))

    C0 = [A0, 0, 0]
    sol = odeint(series_reaction, C0, t, args=(k1, k2))

    plt.plot(t, sol[:, 0], label='[A]')
    plt.plot(t, sol[:, 1], label='[B]')
    plt.plot(t, sol[:, 2], label='[C]')
    plt.title("Series Reaction: A -> B -> C")

elif choice == 3:
    A0 = float(input("Enter initial concentration of A: "))
    k1 = float(input("Enter rate constant k1 (A -> B): "))
    k2 = float(input("Enter rate constant k2 (A -> C): "))

    C0 = [A0, 0, 0]
    sol = odeint(parallel_reaction, C0, t, args=(k1, k2))

    plt.plot(t, sol[:, 0], label='[A]')
    plt.plot(t, sol[:, 1], label='[B]')
    plt.plot(t, sol[:, 2], label='[C]')
    plt.title("Parallel Reaction: A -> B, A -> C")

else:
    print("Invalid selection")

plt.xlabel("Time (s)")
plt.ylabel("Concentration")
plt.legend()
plt.grid()
plt.show()
