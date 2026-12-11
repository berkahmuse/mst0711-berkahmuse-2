from os import listdir

name = listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()

# Cheap header check: trivial / impossible cases skip the full parse.
head = data[:data.find(b"\n")].split()
n = int(head[0])
m = int(head[1])
if n == 1:
    answer = 0
elif m < n - 1:
    answer = -1
else:
    # Parse all integers in C via map(int, split), then pack each non-loop
    # edge into one int: weight in the high bits, endpoints in 16 bits each
    # (n <= 50000 < 65536). Sorting packed ints orders by weight exactly
    # (weights are exact Python ints, up to 2**62 - 1) and avoids building
    # and comparing tuples.
    it = map(int, data.split())
    next(it)
    next(it)
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(it, it, it) if u != v]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for p in edges:
        u = (p >> 16) & 65535
        v = p & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += p >> 32
            taken += 1
            if taken == need:
                break
    answer = total if taken == need else -1

with open("/output/" + name[:-3] + ".out", "w") as f:
    f.write(str(answer) + "\n")
