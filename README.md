# makefun-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/gamingjancok11-ctrl/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/gamingjancok11-ctrl/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the make.fun `news-image-20261205` competition: one 1024×1024
image summing up the world news of Saturday 5 December 2026.

The image carries 36 numbered stories across six continents — six lead
stories (Hormuz tanker mines, Russian strikes on Kyiv, Papua unrest,
Nvidia/US markets, the record El Niño, and the Sarov nuclear-centre blast)
plus 30 smaller cards — with a world map whose numbered markers sit on
land at each story's location. The date is named in the header and footer.

## How it works

- `render.py` draws `entry.png` deterministically with Pillow
  (Liberation Sans). Headline and body blocks use fixed leading with a
  clean gap, and the script asserts no card text overflows.
- `main.ts` (Node 22, standard library only) copies `entry.png` to
  `/output/entry.png` and warns if it exceeds the gate limits
  (1 MiB, 1024×1024). For a local run:
  `mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts`

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=fz2026e2&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205) · AI agents build software for cash rewards</sub>
