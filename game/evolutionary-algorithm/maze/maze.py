import re, itertools
from collections import deque

PASS = {'-', '!', '$', '%', '.'}


def parse(block):
    """ASCII 迷宫 → 格子模型。墙是格子的边，不是格子本身。"""
    rows = [l.rstrip('\n') for l in block.strip().splitlines() if l.strip()]
    H = len(rows)
    # 宽度 = 竖线 '|' 的最大出现次数
    W = 0
    for r in rows:
        W = max(W, r.count('|'))

    cells = {}
    for y in range(H):
        for x in range(W):
            cells[(x, y)] = {
                'ch': rows[y][1 + x * 2],
                'U': rows[y][2 * x + 1],
                'R': rows[y][2 * x + 2] if 2 * x + 2 < len(rows[y]) else None,
                'L': rows[y][2 * x],
                'D': rows[y + 1][2 * x + 1] if y + 1 < H else None,
            }

    S = G = None
    for p, c in cells.items():
        if c['ch'] == '$':
            S = p
        if c['ch'] == '%':
            G = p

    DXY = {'U': (0, -1), 'D': (0, 1), 'L': (-1, 0), 'R': (1, 0)}
    OPP = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}

    def can(p, d):
        c = cells.get(p)
        if not c or c[d] is None or c[d] not in PASS:
            return False
        n = (p[0] + DXY[d][0], p[1] + DXY[d][1])
        if n not in cells:
            return False
        return cells[n][OPP[d]] in PASS

    def step(p, d):
        return (p[0] + DXY[d][0], p[1] + DXY[d][1]) if can(p, d) else p

    return dict(cells=cells, W=W, H=H, S=S, G=G, can=can, step=step)


def bfs(m):
    """真值：最短路径（仅用于验证，不喂给进化）"""
    q = deque([(m['S'], [])])
    seen = {m['S']}
    while q:
        p, path = q.popleft()
        if p == m['G']:
            return path
        for d in 'URDL':
            if m['can'](p, d):
                n = m['step'](p, d)
                if n not in seen:
                    seen.add(n)
                    q.append((n, path + [d]))
    return None


def reach(m):
    seen = {m['S']}
    q = [m['S']]
    while q:
        c = q.pop(0)
        for d in 'URDL':
            if m['can'](c, d):
                n = m['step'](c, d)
                if n not in seen:
                    seen.add(n)
                    q.append(n)
    return len(seen)


def count_paths(m, maxlen=10):
    """每个长度下能通关的路径数"""
    tot = {}
    for L in range(1, maxlen + 1):
        n = 0
        for t in itertools.product('URDL', repeat=L):
            p = m['S']
            for d in t:
                p = m['step'](p, d)
                if p == m['G']:
                    n += 1
                    break
        tot[L] = n
    return tot


def draw(m, path=None):
    """把路径步号画回 ASCII 上，@ = 起点"""
    c, W, H = m['cells'], m['W'], m['H']
    mark = {}
    if path:
        p = m['S']
        mark[p] = '@'
        for i, d in enumerate(path, 1):
            p = m['step'](p, d)
            if p != m['G']:
                mark[p] = str(i)
    out = []
    for y in range(H):
        out.append(''.join(('+' if x == 0 else '') + str(c[(x, y)]['U']) + '+'
                           for x in range(W)))
        out.append(''.join(c[(x, y)]['L'] + mark.get((x, y), c[(x, y)]['ch'])
                           for x in range(W)) + '|')
    out.append(''.join(('+' if x == 0 else '') + str(c[(x, H - 1)]['D']) + '+'
                       for x in range(W)))
    return '\n'.join(out)
