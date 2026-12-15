"""64-Maze Speedrun: fewest steps S->E per maze, least CPU wins.

Hybrid BFS per maze:
- Dense mazes (mostly open): bitset BFS. The frontier is one big int;
  expanding a whole BFS level is four shifts and an AND, all in C.
  A level cap bounds the waste on dense-but-winding mazes, falling
  back to the cell BFS below.
- Sparse / corridor mazes: level BFS over a flat padded grid, walls
  pre-marked in a bytearray via bytes.translate, queue as a list.
"""
import os

_WALL = bytes(1 if i == 35 else 0 for i in range(256))            # '#' -> 1
_BITS = bytes(49 if i in (46, 83, 69) else 48 for i in range(256))  # . S E -> '1'


def solve_bits(rows, grid, R, C, cap):
    W = C + 2
    mask = 0
    bits = _BITS
    for r, row in enumerate(rows):
        mask |= int(row.translate(bits), 2) << (r * W + 1)
    s = grid.find(b'S')
    e = grid.find(b'E')
    sb = 1 << ((s // C) * W + 1 + (C - 1 - s % C))
    eb = 1 << ((e // C) * W + 1 + (C - 1 - e % C))
    rem = mask ^ sb
    f = sb
    depth = 0
    while f:
        depth += 1
        if depth > cap:
            return None
        f = ((f << 1) | (f >> 1) | (f << W) | (f >> W)) & rem
        if f & eb:
            return depth
        rem ^= f
    return -1


def solve_cell(rows, grid, R, C):
    W = C + 2
    pad = b'#' * W
    vis = bytearray((pad + b'#' + b'##'.join(rows) + b'#' + pad).translate(_WALL))
    s = grid.find(b'S')
    e = grid.find(b'E')
    sp = (s // C + 1) * W + s % C + 1
    ep = (e // C + 1) * W + e % C + 1
    vis[sp] = 1
    q = [sp]
    append = q.append
    head = 0
    depth = 0
    while head < len(q):
        tail = len(q)
        depth += 1
        for pos in q[head:tail]:
            n = pos - 1
            if not vis[n]:
                if n == ep:
                    return depth
                vis[n] = 1
                append(n)
            n = pos + 1
            if not vis[n]:
                if n == ep:
                    return depth
                vis[n] = 1
                append(n)
            n = pos - W
            if not vis[n]:
                if n == ep:
                    return depth
                vis[n] = 1
                append(n)
            n = pos + W
            if not vis[n]:
                if n == ep:
                    return depth
                vis[n] = 1
                append(n)
        head = tail
    return -1


def solve(rows, R, C):
    grid = b''.join(rows)
    open_cells = len(grid) - grid.count(b'#')
    if R * C > 900 and open_cells * 100 > R * C * 62:
        ans = solve_bits(rows, grid, R, C, open_cells // 24)
        if ans is not None:
            return ans
    return solve_cell(rows, grid, R, C)


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = [n for n in os.listdir(in_dir) if n.endswith('.in')][0]
    with open(os.path.join(in_dir, name), 'rb') as fh:
        tok = fh.read().split()
    t = int(tok[0])
    i = 1
    out = []
    for _ in range(t):
        R = int(tok[i])
        C = int(tok[i + 1])
        i += 2
        out.append(str(solve(tok[i:i + R], R, C)))
        i += R
    with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as fh:
        fh.write('\n'.join(out) + '\n')


main()
