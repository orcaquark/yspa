import matplotlib.pyplot as plt
import numpy as np
from astropy.table import Table
import pandas as pd
import math
import scipy
from scipy.interpolate import interp1d
from matplotlib.colors import LogNorm

def alphabet_position_diff(s1, s2):
    def char_to_pos(c):
        c = c.lower()
        if 'a' <= c <= 'z':
            return ord(c) - ord('a') + 1
        return 0  # for non-alphabetic characters

    if len(s1) != len(s2):
        raise ValueError("Strings must be the same length")

    differences = []
    for a, b in zip(s1, s2):
        pos_a = char_to_pos(a)
        pos_b = char_to_pos(b)
        dif = (pos_b - pos_a) % 26
        differences.append(dif)

    return differences

# Example usage:
s1 = "znitjqfdvwadsxysxoezxpvq"
s2 = "httpsdrivegooglecomfiled"
print(alphabet_position_diff(s1, s2)) 


str = 'znitj://qfdvw.adsxys.xoe/zxpv/q/1iR7Z7fwMPGsCH3abLwC6OReEUguVR7Nf/jdeo?oht=juomifa'
str_e = 'httpsdrivegooglecomfiled'

