# 题目 / Question

标记 `✔️` 为已完成

The ones marked with `✔️` are the completed questions.

## 第一题 / Q1 ✔️

```maze
+=+=+=+
|.!.!.|
+-+-+-+
|.|%|.|
+-+=+-+
|.!$!.|
+=+=+=+
```

base64校验 / base64 verify：`Kz0rPSs9Kwp8LiEuIS58CistKy0rLSsKfC58JXwufAorLSs9Ky0rCnwuISQhLnwKKz0rPSs9Kw==`

> 算法答案 / result by algorithm：`luurd`


## 第二题 / Q2 ✔️

```maze
+=+=+=+=+
|.!.!.!.|
+-+-+=+-+
|.|.|%|.|
+-+-+-+-+
|.|.!.|.|
+-+=+=+-+
|.!$!.|.|
+=+=+=+=+
```

base64校验 / base64 verify：`Kz0rPSs9Kz0rCnwuIS4hLiEufAorLSstKz0rLSsKfC58LnwlfC58CistKy0rLSstKwp8LnwuIS58LnwKKy0rPSs9Ky0rCnwuISQhLnwufAorPSs9Kz0rPSs=`

> 算法答案 / result by algorithm：`luuurddru`


# 算法 / Algorithm

1. 使用进化算法不断尝试，找到可以到达终点的路
2. 使用进化算法不断优化，尽可能找到最短路径
3. 使用BFS或其他算法验证是否正确

编程语言Python，代码见`./py/`

---

1. Use evolutionary algorithms to keep trying and find your way to the finish line
2. Use evolutionary algorithms to continuously optimize and find the shortest path possible
3. Use BFS or other algorithms to verify whether it is correct

Programming language is Python, code see `./py/`



# 图例

- `+`: 每个格子的角，因为不能斜着走，所以不用管这些地方是否可以通行
- `-`：格子上下两边，可通行
- `=`：格子上下两边，不可通行
- `!`：格子左右两边，可通行
- `|`：格子左右两边，不可通行
- `$`：起点（`.`的子类）
- `%`：终点（`.`的子类）
- `.`：可通行格子

它只能停留在`.`及其子类上，其余格子不允许停留。例如：

- `r l`就是跨越`!`抵达另一个`.`或其子类，或者撞到`|`而移动失败
- `u d`就是跨越`-`抵达另一个`.`或其子类，或者撞到`=`而移动失败

---

- `+`: Corners of each cell; since diagonal movement is not allowed, these areas do not need to be checked for passability
- `-`: Top and bottom edges of a cell, passable
- `=`: Top and bottom edges of a cell, impassable
- `!`: Left and right edges of a cell, passable
- `|`: Left and right edges of a cell, impassable
- `$`: Start point (subclass of `.`)
- `%`: End point (subclass of `.`)
- `.`: Passable cell

It can only stay on `.` and its subclasses; staying on other cells is not allowed. For example:
- `r l` means moving across `!` to reach another `.` or its subclass, or failing to move if hitting `|`
- `u d` means moving across `-` to reach another `.` or its subclass, or failing to move if hitting `=`