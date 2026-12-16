# Two predictions on the subtraction game D.U.D.E.N.E.Y.

Research note, 16 December 2026 · [PDF](dudeney-subtraction-game.pdf) · [LaTeX source](dudeney-subtraction-game.tex)

**Draft. The arguments have not been peer reviewed, and historical priority is unverified.**

## Credit

The two predictions were recorded by R. K. Guy and R. J. Nowakowski in *Games of No Chance 3* (2009) and appear again in the 2025 list in *Games of No Chance 6*. Earlier progress on odd move caps is due to M. Wallace and A. Jaffray (1996, 2002) and to M. Wallace, A. Fink and K. Saff (2009). Even caps are treated in *Winning Ways*. This note completes the two predictions.

## The game in plain words

There is one heap of beans. Two players take turns removing between 1 and Y beans, but nobody may take the same number their opponent just took. Whoever cannot move loses.

Some heap sizes are losing for the player about to move. The question is how those losing sizes are spaced. With E = Y + 1, the natural guess is that they come every E beans, and sometimes a gap of D = Y + 2 appears instead.

**A short game, cap Y = 3 (take 1, 2 or 3).** The losing heap sizes are 0, 4, 8, 12, … Start at 10 beans:

```mermaid
flowchart LR
  S["10 beans"] -->|"Ann takes 2"| T["8: a losing size;<br/>Bob may not take 2"]
  T -->|"Bob takes 3"| U["5"]
  U -->|"Ann takes 1"| V["4: losing again;<br/>Bob may not take 1"]
  V -->|"Bob takes 2"| W["2"]
  W -->|"Ann may not take 2,<br/>so she takes 1"| X["1 bean, but Bob may not<br/>take 1: he cannot move<br/>and loses"]
```

![Losing heap sizes on the number line for caps 3, 7 and 31](figures/fig0_number_lines.png)

With cap 3 the losing sizes are evenly spaced. With cap 7 a longer gap appears every third step, and with cap 31 every fourth.

![Gaps between losing positions for every cap up to 63](figures/fig1_gap_grid.png)

## What was found

- **First prediction, with a converse.** Every gap equals Y + 1 exactly when the power of two dividing Y + 1 is even. In particular this holds for the predicted caps Y = 3 · 4^k − 1. In the grid above, the rows marked with a dot are exactly these caps.
- **Second prediction.** When Y + 1 = 2^(2k+1) with k ≥ 2, the gaps repeat forever as one D followed by k copies of E. So the repeating block has k + 1 gaps, and the periods grow without bound. Cap 7 (k = 1) is the exception and gives D E E instead.

![The repeating blocks for caps 31, 127 and 511](figures/fig2_long_periods.png)

Both proofs are by induction and hold for heaps of any size. The computer checks confirm every cap up to 1024 over 40 blocks.

## Files

| Path | Contents |
|---|---|
| `dudeney-subtraction-game.pdf` / `.tex` | the note |
| `figures/` | the three figures and `make_figures.py` |
| `scripts/game.py` | the recurrence against an explicit game, caps 1 to 24 |
| `scripts/game.c` | fast check of both theorems, caps up to 1024 |
| `scripts/explicit.c`, `scripts/gaps.c`, `scripts/table_check.py` | explicit-state game and a check of the 2025 list's table |
| `scripts/*-out.txt` | saved outputs |
| `CHANGES.md` | changes from the first draft |

## Running the checks

```
gcc -O2 scripts/game.c -o game && ./game 1024 40 7
python3 scripts/game.py
pip install matplotlib && python3 figures/make_figures.py
```

## Still to confirm

One row of the 2025 list's table ("512r+153: DEE") computes as DE here; worth checking against the printed page. Some reference titles were filled in from the citations (see `CHANGES.md`).
