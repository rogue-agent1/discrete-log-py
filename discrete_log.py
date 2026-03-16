#!/usr/bin/env python3
"""Baby-step giant-step — discrete log: find x s.t. g^x ≡ h (mod p)."""
import math

def baby_giant(g, h, p):
    m = math.isqrt(p) + 1
    # Baby step: g^j for j in [0, m)
    table = {}; val = 1
    for j in range(m):
        table[val] = j; val = val * g % p
    # Giant step: h * g^(-m*i)
    factor = pow(g, -m, p)  # g^(-m) mod p
    gamma = h
    for i in range(m):
        if gamma in table:
            return i * m + table[gamma]
        gamma = gamma * factor % p
    return None

def main():
    # 2^x ≡ 8 (mod 13) → x=3
    print(f"2^x ≡ 8 (mod 13): x = {baby_giant(2, 8, 13)}")
    # 3^x ≡ 13 (mod 17)
    print(f"3^x ≡ 13 (mod 17): x = {baby_giant(3, 13, 17)}")

if __name__ == "__main__": main()
