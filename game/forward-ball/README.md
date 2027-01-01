# 游戏

游戏名：前行的小球 (Forward Ball)

# 基本玩法

玩家操控小球，在2D平面上赛跑。

# 地图

地图为宽5高n的正方形网格，从下往上，y越来越大，从左往右，x越来越大。

最底排位y=1，最左列为x=1。

按下开始按钮后，小球自动前行。玩家左右滑动屏幕，使小球左右移动，从而躲开虚空和障碍。小球半径为$\frac{1}{2}$。

小球的移动速度取决于"球速"$v$，每秒`y+=v`。

渲染时，地图向下移动，小球只左右动，30FPS即可。

# 格子

每个格子都可以存储一个Floor和一个Barrier。

## Floor

Floor的判定区间就是这个格子所在的正方形。

1. Void
    - 什么也不放置。
    - 一旦小球有70%及以上的部分与场上所有void的并集重合，那么游戏结束。
    - Void是唯一一个让改格子不能有Barrier的类别。
    - Void是所有Floor里唯一一个默认不渲染边框和填充颜色的类别。
2. Land
    - 基本的道路，平平无奇。
    - 填充色用`scene["land"]`，边框色用`scene["border"]`。
3. Jump
    - 小球只要10%与之重合，就将小球的`fly`设为`true`，持续4格。
    - `fly`为真期间，小球无视void造成的游戏结束。
    - 填充色用`scene["jump"]`，边框色用`scene["border"]`。

## Barriers

### 类别

分为4类：

| 类别 | 对`fly`的小球有"影响" | 对`!fly`的小球有"影响" |
| --- | --- | --- |
| A | 无 | 有 |
| B | 有 | 无 |
| C | 有 | 有 |
| D | 无 | 无 |

### 判定区间

每个barriers都有`x` `y` `type` `dx` `dy`属性。`type`就是`A-D`，`x` `y`是障碍位置，那么，`dx` `dy`是干什么的呢？

---

文档里没有给出时，`dx` `dy`默认值都是`0`。

对于$x \in [x, x+dx]$且$y \in [y, y+dy]$内的所有格子称为Hindarea。

除了$(x, y)$必须在非Void上以外，其余的在谁上都可以。 图标渲染时只渲染在$(x, y)$上

---

Barriers的判定区间为Hindarea所在正方形的四边中点依次连接得到的小正方形，这个正方形叫做"Bararea"。

一旦小球20%以上与所有"Bararea"的并集重合，那么游戏结束。这种游戏结束的重合称之为"影响"。

---

1. Bollard
    - 分类：A
2. JackUp
    - 分类：B
3. JackDowm
    - 分类：A
4. HammerLeft
    - 分类：A
    - dx：-2
5. HammerRight
    - 分类：A
    - dx：2
6. BarLeft
    - 分类：A
    - dx：-2
7. BarRight
    - 分类：A
    - dx：2
8. PendulumLeft
    - 分类：A
    - dx：-1
9. PendulumRight
    - 分类：A
    - dx：1
10. Wheel
    - 分类：A
11. Hexagram
    - 分类：B
12. Cannon
    - 分类：A
    - dy：-5
13. Cannon2
    - 分类：A
    - dy：-5

---

贴图位于`./assets/texture/barrier/<修正后名字>.png`，大小均为256*256px。

名字修正规则：
1. 原名为上文中的驼峰名
2. 第一步：将第一个大写字母改为小写
3. 第二步：后续所有的大写字母改为小写并在前面插入下划线，数字原样保留
4. 例如：`TestFoo` → `test_foo`

# 场景

## 切换场景

通过指定的配置，可以使小球在`y=指定值`时切换场景。

配置也可以记录初始场景。

## 场景对象

每一个场景的名字都符合PEP8标准变量名命名法。结构如下：

```json
{
    "land": "#RRGGBB",
    "border": "#RRGGBB",
    "jump": "#RRGGBB",
    "glass": "#RRGGBBAA",
    "glass_border": "#RRGGBB",
    "glass_border_width": number,
    "background": "#RRGGBB"
}
```

# 项目结构

```text
/
+---index.html # 游玩用
+---edit.html # 可以导入或导出json的关卡编辑器
+---ForwardBall.md # 你现在读的文件
+---css/
|   +---style.css
|   # 还可以有更多
+---js/
|   # index.html的代码实现
+---js_edit/
|   # edit.html的代码实现
+---assets/
|   +---texture/ # 贴图
|       +---barrier/ # 障碍贴图
|       +---scene/ # 场景json配置文件
```

项目支持Es Module，按ES6+处理即可。
