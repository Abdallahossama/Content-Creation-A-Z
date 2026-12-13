"""Shared settings for the Dec 2026 trio. Every kit script takes the key as its first argument."""
import re
N = "D:/why habibi/_newchannel/"
V = {"bulger34": (N + "34_whitey_bulger/", "bulger_vo.wav"), "binladen35": (N + "35_bin_laden_house/", "binladen_vo.wav"), "fitz36": (N + "36_edmund_fitzgerald/", "fitz_vo.wav")}
def root(k): return V[k][0]
def wav(k): return V[k][0] + "vo/" + V[k][1]
def takes(k): return f"F:/LastHours_exports/_{k}_vo/"
def lines(p):
    """[(text, is_section_end)]"""
    L = []
    for l in open(p, encoding="utf-8"):
        l = l.strip()
        if not l: continue
        if l.startswith("##"):
            if L: L[-1] = (L[-1][0], True)
        else: L.append((l, False))
    return L
def chunks(t):
    g = []
    for x in re.split(r"(?<=[.?!])\s+", t):
        if g and len(g[-1]) < 55: g[-1] += " " + x
        else: g.append(x)
    if len(g) > 1 and len(g[-1]) < 18: g[-2:] = [g[-2] + " " + g[-1]]
    return g
def fast():
    """Windows throttles background console processes (EcoQoS): 13 Dec 2026 the voice ran 5x slower until this was switched off."""
    import ctypes; from ctypes import wintypes as w
    k = ctypes.WinDLL("kernel32"); k.GetCurrentProcess.restype = w.HANDLE
    k.SetProcessInformation.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD]
    class S(ctypes.Structure): _fields_ = [("V", w.ULONG), ("C", w.ULONG), ("M", w.ULONG)]
    s = S(1, 1, 0); return k.SetProcessInformation(k.GetCurrentProcess(), 4, ctypes.byref(s), ctypes.sizeof(s))
