"""How many sub-agents may write scenes in parallel right now. Prints one number (1 to 4).
Rule (Tanmay, 23 Dec 2026): never more than 4, and 4 only when RAM is very free; recommended 2 to 3.
usage: python kit\\ram_agents.py [--verbose]
"""
import ctypes
import sys


def free_total_gb():
    if sys.platform.startswith("win"):
        class M(ctypes.Structure):
            _fields_ = [("l", ctypes.c_ulong), ("load", ctypes.c_ulong), ("tot", ctypes.c_ulonglong), ("av", ctypes.c_ulonglong),
                        ("a", ctypes.c_ulonglong), ("b", ctypes.c_ulonglong), ("c", ctypes.c_ulonglong), ("d", ctypes.c_ulonglong), ("e", ctypes.c_ulonglong)]
        m = M()
        m.l = ctypes.sizeof(M)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m))
        return m.av / 2**30, m.tot / 2**30
    info = {}
    for line in open("/proc/meminfo"):
        k, v = line.split(":")
        info[k] = float(v.split()[0]) / 2**20
    return info["MemAvailable"], info["MemTotal"]


def agents(free):
    if free >= 12:
        return 4
    if free >= 7:
        return 3
    if free >= 4:
        return 2
    return 1


if __name__ == "__main__":
    f, t = free_total_gb()
    n = agents(f)
    if "--verbose" in sys.argv:
        print("free %.1f GB of %.1f GB -> %d agents (cap 4, usual 2 to 3)" % (f, t, n))
    else:
        print(n)
