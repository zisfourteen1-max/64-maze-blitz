#!/usr/bin/env python3
"""64-Maze Blitz: fastest Python shortest-path solver for batches of grid mazes.

Reads a batch of mazes and writes one line per maze: the minimum number of
4-directional steps from 'S' to 'E', or -1 if unreachable.

I/O: in grading, reads /input/<id>.in (the only file in /input) and writes
/output/<id>.out. When the harness runs without real mounts it passes the
same directories as MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR instead, so those
env vars are honoured with /input and /output as defaults. When /input holds
no .in file (e.g. the public sample check `python3 main.py < sample.txt`),
reads stdin and writes stdout instead.

Speed: one BFS per maze over a wall-padded flat grid. Walls are pre-marked in
a visited bytearray via a C-level translate, so each neighbour test is a
single bytearray lookup; depth is tracked by level boundaries in the queue
(no distance array); the queue is a list with a head index (faster than
deque). Python 3.13 stdlib only.
"""

import os
import sys

# translate table: '#' (35) -> 1 (blocked/visited), everything else -> 0
_WALL = bytes(1 if b == 35 else 0 for b in range(256))


def solve(data):
    toks = data.split()
    if not toks:
        return b""
    t = int(toks[0])
    out = []
    append = out.append
    i = 1
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        rows = toks[i:i + r]
        i += r
        w = c + 2
        # Flat grid with a 1-cell '#' border, so neighbours never need a
        # bounds check: row rr occupies [(rr+1)*w, (rr+2)*w).
        g = b"#" * w + b"#" + b"##".join(rows) + b"#" + b"#" * w
        s = g.find(83)  # 'S'
        e = g.find(69)  # 'E'
        vis = bytearray(g).translate(_WALL)
        vis[s] = 1
        q = [s]
        qapp = q.append
        head = 0
        level_end = 1  # queue length at the end of the current depth level
        d = 0
        ans = -1
        while head < len(q):
            if head == level_end:
                d += 1
                level_end = len(q)
            u = q[head]
            head += 1
            v = u - 1
            if not vis[v]:
                vis[v] = 1
                if v == e:
                    ans = d + 1
                    break
                qapp(v)
            v = u + 1
            if not vis[v]:
                vis[v] = 1
                if v == e:
                    ans = d + 1
                    break
                qapp(v)
            v = u - w
            if not vis[v]:
                vis[v] = 1
                if v == e:
                    ans = d + 1
                    break
                qapp(v)
            v = u + w
            if not vis[v]:
                vis[v] = 1
                if v == e:
                    ans = d + 1
                    break
                qapp(v)
        append(str(ans))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_path = None
    try:
        for name in os.listdir(in_dir):
            if name.endswith(".in"):
                in_path = in_dir + "/" + name
                break
    except OSError:
        pass
    if in_path is not None:
        with open(in_path, "rb") as f:
            data = f.read()
        result = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        out_path = out_dir + "/" + os.path.basename(in_path)[:-3] + ".out"
        with open(out_path, "wb") as f:
            f.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
