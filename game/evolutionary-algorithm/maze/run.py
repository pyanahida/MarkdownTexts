from maze import parse, bfs, count_paths, draw, reach
from evolve import anneal

M1 = '''
+=+=+=+
|.!.!.|
+-+-+-+
|.|%|.|
+-+=+-+
|.!$!.|
+=+=+=+
'''

M2 = '''
+=+=+=+=+
|.!.!.!.|
+-+-+=+-+
|.|.|%|.|
+-+-+-+-+
|.|.!.|.|
+-+=+=+-+
|.!$!.|.|
+=+=+=+=+
'''


def check(name, block, budgets):
    m = parse(block)
    print(f'===== {name}  {m["W"]}x{m["H"]}格  S={m["S"]} G={m["G"]} =====')
    print(draw(m))

    truth = bfs(m)
    print(f'BFS最短: {"".join(truth).upper()} | 步数: {len(truth)}')
    print('路径数/长度:', count_paths(m, 8))
    print('可达格:', reach(m), '/', m['W'] * m['H'])

    print('--- 进化（预算退火）---')
    got = anneal(m, budgets)
    if got:
        # 模拟实际执行（截断：到终点即停）
        pos, used, hits = m['S'], 0, 0
        for i, a in enumerate(got, 1):
            nxt = m['step'](pos, a)
            if nxt == pos:
                hits += 1
            pos = nxt
            if pos == m['G']:
                used = i
                break
        ok = (pos == m['G'])
        print(f'进化答案: {"".join(got).upper()}')
        print(f'执行: {"✅通关" if ok else "❌未通关"} '
              f'有效{used}步 撞墙{hits}次  BFS最优{len(truth)}步')
        if ok:
            print(draw(m, got[:used]))
    print()


check('第一题', M1, (10, 8, 6, 5))
check('第二题', M2, (20, 16, 14, 12, 10, 9))
