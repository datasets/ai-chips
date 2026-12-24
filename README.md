AI chips have doubled in speed about every 16 months since 2008. The first chip here, an NVIDIA gaming card from June 2008, managed 0.6 trillion operations a second. AMD's Instinct MI455X, from July 2026, manages 40,000 trillion. The table covers 183 chips. Figures quoted here are from the download of 24 December 2026.

## What stands out

- **Part of the speed-up is a change in the sums.** The 2008 card's speed is for 32-bit numbers. The 2026 chip's is for 4-bit numbers, which are far less exact but good enough for much AI work. NVIDIA's GB300 is almost 190 times faster with 4-bit numbers than with 32-bit ones.
- **A dollar buys far more.** The 2008 card gave about 1 billion operations a second per dollar. NVIDIA's GB300, launched in 2025 at $43,000, gives about 350 billion.
- **The chips run hotter.** The 2008 card drew 236 watts. NVIDIA's VR200, from September 2026, is rated at 2,300.

## Data

`data/ai-chips.csv` has one row per chip: maker, type, release date, launch price, top speed in each number format, highest speed in any format, power, memory, manufacturing process, chip area and transistor count.

## Caveats

- **`max_ops` mixes number formats.** To compare like with like, use one column, such as `fp32_flops` for 32-bit numbers.
- Speeds are the makers' theoretical peaks. Real work runs slower.
- Prices are known for 60 of the 183 chips. They are launch prices, or Epoch's best source for one, and are not adjusted for inflation.
- 18 chips have no release date. Some of those are announced but not yet sold.
- The "16 months" is a straight-line fit to all chips with a date and a speed, not only the fastest.
- Epoch picks chips that trained a well-known model or are sold for AI work. Ordinary processors are left out.

## Source and licence

Epoch AI, [Data on machine learning hardware](https://epoch.ai/data/machine-learning-hardware). Epoch AI says: "Epoch AI's data is free to use, distribute, and reproduce provided the source and authors are credited under the Creative Commons Attribution license." That is CC BY 4.0. Please credit Epoch AI. We kept the numeric columns, renamed them, and left a speed blank where Epoch's file has a zero.

## Upkeep

Updated weekly from Epoch AI's file, which changes every few weeks.
