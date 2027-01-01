import random, math


def make_eval(m, budget, wall_pen=0.0):
    """
    reward 设计要点：
    - 抵达终点 → 大基础分 + 早到奖励（步数越少越高）
    - 未抵达   → 按剩余曼哈顿距离给负分
    - 撞墙罚分默认 0：撞墙不致死、位置不变，是「无害信息」，
      重罚它会在适应度地形上造出假的局部最优，反而挡住中性漂变
    """
    def evaluate(path):
        pos = m['S']
        hits = 0
        for i, a in enumerate(path[:budget]):
            nxt = m['step'](pos, a)
            if nxt == pos:
                hits += 1
            pos = nxt
            if pos == m['G']:
                return 1000 - (i + 1) * 10 - hits * wall_pen
        dx = abs(m['G'][0] - pos[0])
        dy = abs(m['G'][1] - pos[1])
        return -(dx + dy) * 10 - hits * wall_pen
    return evaluate


def evolve(m, budget, generations=60, pop_size=60, mut=0.15,
           elite=6, wall_pen=0.0, seed=None, verbose=False):
    if seed is not None:
        random.seed(seed)
    evaluate = make_eval(m, budget, wall_pen)
    moves = 'URDL'

    def rand_path():
        return [random.choice(moves) for _ in range(budget)]

    def mutate(p):
        p = p[:]
        # 基因级变异 + 偶尔整段重写，避免种群过早塌缩
        for i in range(len(p)):
            if random.random() < mut:
                p[i] = random.choice(moves)
        if random.random() < 0.1:
            i = random.randrange(len(p))
            p[i] = random.choice(moves)
        return p

    def cx(a, b):
        k = random.randint(1, budget - 1)
        return a[:k] + b[k:]

    pop = [rand_path() for _ in range(pop_size)]
    best = None
    history = []

    for gen in range(generations):
        scored = sorted(((evaluate(p), p) for p in pop), key=lambda x: -x[0])
        bs, bp = scored[0]
        history.append(bs)

        # 记录首个通关个体
        if bs >= 1000 and best is None:
            best = bp[:]

        if verbose and gen % 10 == 0:
            print(f'  gen{gen:3d} best={bs:7.1f} '
                  f'{"REACHED " + "".join(bp) if bs >= 1000 else ""}')

        if bs >= 1000 and best and ''.join(best) == ''.join(bp):
            # 已通关且稳定，继续压步数
            pass

        top = [p for _, p in scored[:elite]]
        pop = top[:]
        while len(pop) < pop_size:
            a, b = random.sample(top, 2)
            pop.append(mutate(cx(a, b)))

    return best, history


def anneal(m, budgets=(20, 16, 14, 12, 10, 9), gens_each=50, seed=7, verbose=True):
    """
    两阶段课程：
    1) 宽预算先找到「能通关」的可行解
    2) 逐档收紧预算，把种群挤向最短路径
    """
    cur = None
    for b in budgets:
        pop_size = 60
        # 用上一档的最优解做种子，注入初始种群
        random.seed(seed + b)
        moves = 'URDL'
        if cur:
            seed_pop = [cur[:] for _ in range(pop_size // 3)]
            while len(seed_pop) < pop_size:
                p = cur[:]
                for i in range(len(p)):
                    if random.random() < 0.2:
                        p[i] = random.choice(moves)
                seed_pop.append(p)
        else:
            seed_pop = None

        best, hist = evolve(m, b, generations=gens_each, pop_size=pop_size,
                            seed=seed + b)
        tag = ''.join(best) if best else '—'
        reached = best is not None
        if verbose:
            print(f'  预算{b:2d}步: {"✅" if reached else "❌"} {tag}')
        if reached:
            cur = best
        elif cur:
            # 收紧过猛，保留上一档成果重试一次
            best2, _ = evolve(m, b, generations=gens_each, pop_size=pop_size,
                              seed=seed + b + 100)
            if best2:
                cur = best2
                if verbose:
                    print(f'        重试✅ {"".join(best2)}')
    return cur
