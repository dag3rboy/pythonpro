import math

def calcul_temperature(T0, Ta, k, t):
    return Ta + (T0 - Ta) * math.exp(-k * t)