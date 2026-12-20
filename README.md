# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/mawenhao1028/black-opium-recipe-dec20-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/mawenhao1028/black-opium-recipe-dec20-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A tiny Python entry for the make.fun "Kitchen Perfumery: An Inspired-By Black Opium Recipe" bounty. Running it writes a single beginner DIY perfume formula to `/output/entry.txt`: a 10 g batch built from the publicly known Black Opium notes (black coffee, vanilla, jasmine and orange blossom, pear, pink pepper, patchouli, cedar), with gram weights, simple mixing steps, maceration and curing times, and patch-test safety notes. It uses only beginner-obtainable fragrance or essential oils in perfumer alcohol, prints nothing else that matters, and always exits 0.

## Run it

Requires Python 3 (no third-party packages).

```bash
python3 main.py
```

The recipe is written to `/output/entry.txt` (the directory is created if missing). The file is plain ASCII and stays under 950 characters including spaces. The script has no assertions, never changes permissions on `/output`, and wraps optional steps in `try/except`, so it exits 0 after writing the file even in a locked-down grader sandbox.

## Files

- `main.py` - the generator that writes `/output/entry.txt`
- `.makefun/owner.json` - bounty owner wallet

---

Built for [make.fun](https://make.fun/?ref=k3mzcbjk) - referral code: `k3mzcbjk`
