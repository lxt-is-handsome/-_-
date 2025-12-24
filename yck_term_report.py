import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# =========================
# 反應速率方程
# =========================

# 單一反應 A -> B
def single_reaction(C, t, k):
    A = C[0]
    dAdt = -k * A
    return [dAdt]

# 連續反應 A -> B -> C
def series_reaction(C, t, k1, k2):
    A, B, Cc = C
    dAdt = -k1 * A
    dBdt = k1 * A - k2 * B
    dCdt = k2 * B
    return [dAdt, dBdt, dCdt]

# 平行反應 A -> B, A -> C
def parallel_reaction(C, t, k1, k2):
    A, B, Cc = C
    dAdt = -(k1 + k2) * A
    dBdt = k1 * A
    dCdt = k2 * A
    return [dAdt, dBdt, dCdt]

# =========================
# 主程式
# =========================

print("化學反應速率模擬器")
print("1: 單一反應 A → B")
print("2: 連續反應 A → B → C")
print("3: 平行反應 A → B, A → C")

choice = int(input("請選擇反應類型 (1/2/3): "))

t_end = float(input("請輸入反應時間 (秒): "))
t = np.linspace(0, t_end, 500)

plt.figure()

if choice == 1:
    A0 = float(input("請輸入 A 的初始濃度: "))
    k = float(input("請輸入反應速率常數 k: "))

    C0 = [A0]
    sol = odeint(single_reaction, C0, t, args=(k,))

    plt.plot(t, sol[:, 0], label='[A]')
    plt.xlabel("時間 (s)")
    plt.ylabel("濃度")
    plt.title("單一反應 A → B")

elif choice == 2:
    A0 = float(input("請輸入 A 的初始濃度: "))
    k1 = float(input("請輸入 k1 (A → B): "))
    k2 = float(input("請輸入 k2 (B → C): "))

    C0 = [A0, 0, 0]
    sol = odeint(series_reaction, C0, t, args=(k1, k2))

    plt.plot(t, sol[:, 0], label='[A]')
    plt.plot(t, sol[:, 1], label='[B]')
    plt.plot(t, sol[:, 2], label='[C]')
    plt.xlabel("時間 (s)")
    plt.ylabel("濃度")
    plt.title("連續反應 A → B → C")

elif choice == 3:
    A0 = float(input("請輸入 A 的初始濃度: "))
    k1 = float(input("請輸入 k1 (A → B): "))
    k2 = float(input("請輸入 k2 (A → C): "))

    C0 = [A0, 0, 0]
    sol = odeint(parallel_reaction, C0, t, args=(k1, k2))

    plt.plot(t, sol[:, 0], label='[A]')
    plt.plot(t, sol[:, 1], label='[B]')
    plt.plot(t, sol[:, 2], label='[C]')
    plt.xlabel("時間 (s)")
    plt.ylabel("濃度")
    plt.title("平行反應 A → B, A → C")

else:
    print("輸入錯誤")

plt.legend()
plt.grid()
plt.show()
