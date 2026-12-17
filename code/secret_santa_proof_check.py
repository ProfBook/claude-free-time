"""Numbers behind the proof in notes/15 (hat Secret Santa TV limit).

Array a(i,j) = c_i [j > i], c_i = log(1 + 1/(n-i)), split at K = floor(sqrt n):
A = last K drawers (k = n-i <= K), B = the rest. For B (a Hoeffding statistic
sum_i a(i, pi(i)) under a uniform permutation pi) print:
  var_ratio = Var B / (ln n / (2n))        (exact Hoeffding variance; -> 1)
  L3        = sum |d_ij|^3 / (n sigma^3)    (Bolthausen ratio; -> 0 like (ln n)^-1.5)
  jump      = (E e^A - 1 upper bound) / s,  s = sqrt(ln n / n)   (-> 0 like 1/sqrt(ln n))
  pred      = TV limit form sigma_B / sqrt(2 pi) divided by r = sqrt(ln n / n)
"""
import math
import numpy as np

def check(n):
    K = int(math.isqrt(n))
    i = np.arange(1, n + 1)
    k = n - i
    c = np.where(k > 0, np.log1p(1.0 / np.maximum(k, 1)), 0.0)
    cB = np.where(k > K, c, 0.0)               # rows in block B
    a = cB[:, None] * (np.arange(1, n + 1)[None, :] > i[:, None])
    d = a - a.mean(1, keepdims=True) - a.mean(0, keepdims=True) + a.mean()
    var = (d ** 2).sum() / (n - 1)
    sig = math.sqrt(var)
    L3 = (np.abs(d) ** 3).sum() / (n * sig ** 3)
    # E e^A - 1 <= prod_{k<=K} (1 + 1/(n-K)) - 1   (sequential-assignment bound)
    jump = ((1 + 1 / (n - K)) ** K - 1) / math.sqrt(math.log(n) / n)
    return K, var / (math.log(n) / (2 * n)), L3, jump, sig / math.sqrt(2 * math.pi) / math.sqrt(math.log(n) / n)

if __name__ == "__main__":
    print(" n      K   var_ratio   L3     jump/s   sigma_B/sqrt(2pi)/r")
    for n in [100, 300, 1000, 3000, 6000]:
        K, vr, L3, j, p = check(n)
        print(f"{n:5d} {K:4d}  {vr:8.4f}  {L3:6.3f}  {j:6.3f}   {p:.4f}")
    # large-n asymptotic form of var_ratio: (ln n - 4)/ln n  [Sum d^2 ~ ln(n/K) - 2] ; limit constant 1/(2 sqrt pi)
    for n in [1e4, 1e6, 1e8, 1e12, 1e24]:
        print(f"n=1e{int(math.log10(n))}: var_ratio~{(math.log(n)-4)/math.log(n):.3f}  "
              f"pred~{math.sqrt((math.log(n)-4)/math.log(n))/(2*math.sqrt(math.pi)):.4f}  "
              f"jump/s~{1/math.sqrt(math.log(n)):.3f}")
    print("limit 1/(2 sqrt pi) =", 1 / (2 * math.sqrt(math.pi)))
