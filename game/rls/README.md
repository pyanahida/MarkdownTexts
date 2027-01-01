# Introduction

Rls is a music game for computer players.

The game adopts a 5K (5 Rails, A-S-D-F-G) drop-down system.

Notes
---

The game features four types of musical notes:

1. Tap: Click when they coincide.
2. Drag: Within the designated range, simply press the corresponding keyboard key with your finger.
3. Leave Hold: Long press, when it touches the judgment line, press down until the hold ends and then release.
4. Free Hold: Long press, when it touches the judgment line, press down until the hold ends and then release or stay.

Judgment interval
---

Tap, Leave Hold Start & End, Free Hold Start:

| Time (±x ms) | To |
| --- | --- |
| 0~60 | Perfect |
| 60~90 | Good |
| 90~100 | Bad |
| 100+ | Miss |

Drag, Free Hold End:

| Time | To |
| --- | --- |
| 0~100 | Perfect |
| 100+ | Miss |

If one click can correspond to the determination intervals of multiple keys simultaneously, then the key with the smallest trigger offset time will be activated.

"miss" and "bad" can cause the combo to be interrupted, while others do not.

Score Calculate
---

Suppose you have \(p\) perfect, \(g\) good, \(b\) bad, and \(m\) miss:

Assuming your maximum combo count is \(c\).

> Total: \(t = p + g + b + m\);
> 
> Combo score: \(s_c = 10^6 × c ÷ t\);
> 
> Formal score: \(s_f = 9×10^6 × (p + g × 0.8) ÷ t\)
> 
> Final score: \(s = s_c + s_f\)

Besides scores, you also have your rating, which is easier to understand:

| Score | Rating |
| --- | --- |
| 9,900,000 ~ 10,000,000 | Z |
| 9,800,000 ~ 9,899,999 | V |
| 9,500,000 ~ 9,799,999 | S |
| 9,000,000 ~ 9,499,999 | A |
| 8,200,000 ~ 8,999,999 | B |
| 7,200,000 ~ 8,199,999 | C |
| 0 ~ 7,199,999 | D |

In addition to these, you have another rating, known as type:

| Condition | Type |
| --- | --- |
| \(g+b+m=0\) | AP (ALL PERFECT) |
| \(b+m=0\) | FC (FULL COMBO) |
| \(b+m \le 0.7t\) | JC (JUST COMPLETE) |
| \(b+m \gt 0.7t\) | PF (PLAY FAILED) |


# Level list

Bold indicates that at least three or more fingers are required.

| Name, (Optional)characteristic | GR(GREEN) | BL(BLUE) | YL(YELLOW) | Belong to |
|---|---|---|---|---|
| 8-bit | 6 | 14 | 28 | Basics |
| Candy | 7 | 15 | 27 | Basics |
| Christmas | 14 | 23 | 32 | Challenges |
| City | 9 | 13 | 24 | Basics |
| City of lasers | 5 | 9 | 20:4 | Basics |
| City of sky | 12 | 18 | 29 | Challenges |
| Cube | 15 | 26 | **39** | Challenges |
| Deep Space | 14 | 21 | 31 | Challenges |
| Desert | 6 | 10 | 19 | Basics |
| Electronic Maze | 10 | 16 | 26 | Challenges |
| Fairy tale | 4 | 10 | 15:2 | Basics |
| Fanaticism party | 4 | 9 | 17:1 | Basics |
| Forest | 4 | 10 | 19 | Basics |
| Ghost dance | 7 | 10 | 20 | Basics |
| Halloween | 13 | 19 | 30 | Challenges |
| Halloween carnival | 16 | 26 | **38** | Challenges |
| Halloween escape | 7 | 10 | 15 | Basics |
| Ignite - by Alan Walker | 9:4 | 15:4 | 27:4 | Alan Walker Songs |
| Illusion | 5 | 6 | 15 | Basics |
| Massif | 3 | 7 | 14 | Basics |
| Matrix | 6 | 11 | 26 | Basics |
| Ode | 5 | 12 | 19 | Basics |
| Poker | 16 | 26 | **38** | Challenges |
| Pixel | 15 | 24 | **36** | Challenges |
| Reggage | 10:1 | 14:1 | 26:1 | Challenges |
| Ruins | 9:2 | 14:2 | 25:2 | Challenges |
| Sky | 4 | 9 | 16 | Basics |
| Street basketball | 9:3 | 14:3 | 24:3 | Challenges |
| Team of dream | 2 | 5 | 10:3 | Basics |
| Tech | 9 | 14 | 25 | Basics |
| Tetris | 8 | 15 | 24 | Basics |
| Trump card | 5 | 14 | 24 | Basics |
| Volcano | 8 | 12 | 22 | Basics |
| 功夫 | 8 | 13 | 26 | Basics |

Level: The number following GR, BL or YL.

Characteristics: The numbers following the level.

Characteristics (The sequentially numbered numbers correspond to the numbers appearing in the table above):
1. Possess note-falling-speed switching.
2. Have got fake notes (neednot-clicked note).
3. Possessing notes that fall from the bottom to up.
4. The note texture is falled on key x, but the decision point is at y. The relationship between x and y is as follows:
    - x: A; y: G
    - x: S; y: F
    - x: D; y: D
    - x: F; y: S
    - x: G; y: A
5. The first five bad or miss decisions in this game are considered as good

# Song Packs

| Name | Cost(Dollars per song) |
| --- | --- |
| Basics | 0.00 |
| Challenges | 0.29 |
| Alan Walker Songs | 3.99 |

# Activities

- One Month Celebration:
    - Play any song, \(\text{result}=\text{score}×\text{level}\).
    - During the event, `result`s of each play session will be added together to form `result sum`.
    - After the event, `result sum`s for all participants will be ranked, and the top 8 will be eligible to participate in the first tournament.
    - Timing: Apr. 15 2025 05:00 ~ Apr. 19 2025 04:59
- National Day of China:
    - Play every day, and earn one gold coin per play.
    - Log in daily and earn 20 coins.
    - For logging in every day for seven days, an additional 30 coins will be given.
    - Shop:
        - (One purchase limit) Choose one song freely in challenges: 200 Coins
        - (One purchase limit) Green player name: 100 Coins
        - (Unlimited times) Card used for transform 1 good or 1 bad or 1 miss into 1 perfect: 10 Coins
    - Timing:
        - Get coins: Oct. 1 2025 00:00 ~ Oct 7 2025 23:59
        - Product Redemption: Oct. 3 2025 00:00 ~ Oct 15 2025 11:59

# Card-drawing system

0.02 Dollar = 1 Draw

Every time you draw, there is a 5% chance to obtain a chest.

Open the chest, 90% of the time you get nothing, and 10% of the time you get one item from the prize pool below:

1. Card used for transform 1 good into 1 perfect
2. Card used for transform 1 bad into 1 perfect
3. Card used for transform 1 miss into 1 perfect
4. Card used for transform 1 bad into 1 good
5. Card used for get yellow-underlined name for 7 days
6. Card used for change the score \(s\) to \(\min(10^7, s+15000)\)

# Update History

- Mar. 15, 2025: Game released with Massif, Sky, Forest, Desert, Volcano.
<!-- - Apr. 15, 2025: Brand-new event. -->
- Jun. 25, 2025: New song: City.
- Jul. 31, 2025: New song: Tech, Tetris, Electronic Maze.
- Aug. 22, 2025: New song: City of sky.
- Aug. 29, 2025: New song: Halloween, Ghost dance.
- Sep. 6,  2025: New song: Illusion, Deep space.
- Sep. 11, 2025: New song: Christmas, Ode, 功夫.
- Sep. 13, 2025: New song: Candy.
- Sep. 21, 2025: New song: Pixel, 8-bit.
- Sep. 26, 2025: New song: Cube, Matrix.
- Sep. 30, 2025: New song: Poker, Trump card.
- Oct. 6,  2025: Go live: card-drawing system.
- Oct. 10, 2025: New song: Reggage, Fanaticism party.
- Oct. 11, 2025: New song: Ruins, Fairy tale.
- Oct. 12, 2025: New song: Street basketball, Team of dream.
- Oct. 21, 2025: New song: Halloween carnival, Halloween escape.
- Oct. 31, 2025: New song: Ignite, City of lasers.
- Nov. 2, 2025: New song: Multi-change Christmas Eve.

# Tournaments

The scoring formula for the tournament has changed:

Suppose you have \(p\) perfect, \(g\) good, \(b\) bad, and \(m\) miss. Assuming your maximum combo count is \(c\):

> Total: \(t = p + g + b + m\);
> 
> Temporary score: \(s_t = 10^7 × \frac{p + g × 0.75 - (b + m) × 0.1)}{t}\)
>
> Final score: \(s = \max (s_t, 10^6)\)


However, the determination interval is multiplied by \(\frac{3}{5}\).

No props can be used in the tournament.

1st
---

- Entry requirements: During the activity, the top 8.
- TIME: 15:00 Jun. 23, 2025

+ Choose 4 in 8: Desert YL
+ Choose 2 in 4: Volcano YL
+ Choose 1 in 2: *(New song reveal)* City YL

2nd
---

- Entry requirements: Eight people will be randomly selected from those who like the post within the official designated link.
- TIME: 13:00 Aug. 20, 2025

+ Choose 4 in 8: Tetris YL
+ Choose 2 in 4: Electronic Maze YL
+ Choose 1 in 2: *(New song reveal)* City of sky YL

3rd
---

- Entry requirements: The top 8 players in terms of overall strength among all players.
- TIME: 16:00 Sep. 3, 2025

+ Choose 4 in 8: Tech YL
+ Choose 2 in 4: Halloween YL
+ Choose 1 in 2: *(New song reveal)* Deep space YL

4th
---

- Entry requirements: The top 8 players in terms of overall strength among all players.
- TIME: 14:00 Sep. 25, 2025

+ Choose 4 in 8: Christmas YL
+ Choose 2 in 4: Pixel YL
+ Choose 1 in 2: *(New song reveal)* Cube YL

5th
---

- Entry requirements: The top 16 players in terms of overall strength among all players.
- TIME: 14:00 Oct. 17, 2025

+ Choose 8 in 16: Cube BL
+ Choose 4 in 8: Deep space YL
+ Choose 2 in 4: Pixel YL
+ Choose 1 in 2: *(New song reveal)* Halloween carnival YL