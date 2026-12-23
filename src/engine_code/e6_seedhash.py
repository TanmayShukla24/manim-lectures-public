MASK = 0xFFFFFFFFFFFFFFFF
SEED_CACHE = {}


def mix(x):
    x = (x + 0x9E3779B97F4A7C15) & MASK
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & MASK
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & MASK
    return x ^ (x >> 31)


def hash64(key, seed):
    m = SEED_CACHE.get(seed)
    if m is None:
        m = mix(seed)
        SEED_CACHE[seed] = m
    return mix((key & MASK) ^ m)


def slot(key, seed, size):
    return hash64(key, seed) % size
