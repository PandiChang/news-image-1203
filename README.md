# The Daily Sum — 3 December 2026 in one image

[![make.fun competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun rank](https://make.fun/badge/news-image-20261203/PandiChang/news-image-1203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard)
[![make.fun reward](https://make.fun/badge/news-image-20261203/PandiChang/news-image-1203/reward.svg)](https://make.fun/bounty/news-image-20261203)

Entry for the make.fun bounty [Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203).

## The entry

`main.py` (Python 3 + Pillow, no network) draws a one-page newspaper front
page — **The Daily Sum** — dated **Thursday, 3 December 2026**, and writes it
to `/output/entry.png` (1024×1024 PNG, ~0.13 MiB). The run is deterministic:
same code and bundled fonts, same bytes every time. If Pillow is unavailable
it falls back to copying `assets/entry.png`, the exact image the program
produces.

## The stories on the page

1. **Warren Buffett dies at 96** — the "Oracle of Omaha" who built Berkshire
   Hathaway into a $1.2 trillion empire; tributes poured in worldwide.
   Sources: Berkshire Hathaway statement (1 Dec 2026); WSJ, CNN, Barron's.
2. **Xi and Kim agree to tighten ties** — Kim Jong Un's first state visit to
   China in 15 years; Xi pledges "steadfast support" for North Korea.
   Sources: AP via The Manila Times, 3 Dec 2026.
3. **Senate passes Epstein files bill** — the US Senate passed the bill
   letting states and victims sue over the Epstein files, sending it to
   President Trump. Source: AP, 3 Dec 2026.
4. **India votes a bigger Parliament** — bills expand the Lok Sabha to 850
   seats and reserve 33% of seats for women. Sources: AFP and Indian press
   roundups, 3 Dec 2026.
5. **'Slopaganda' is Oxford's 2026 pick** — Oxford University Press named
   "slopaganda" (low-quality propaganda produced with generative AI) its
   Word of the Year 2026. Sources: Oxford University Press; Al Jazeera; CNN.

Also-today strip: storms flood Southern California (AFP) · Trump authorizes
US military aid to Syria (AP via Manila Times) · UN report finds evidence of
war crimes in the Lebanon fighting (UN / Scoop, 3 Dec 2026) · Haiti opens a
public hospital in defiance of the gangs (AP via Manila Times).

## Layout

- `main.py` — the drawing program (entry point required by the bounty).
- `fonts/` — Liberation Serif/Sans TTFs bundled under the SIL Open Font
  License 1.1 (see `fonts/NOTICE.md`) so rendering is byte-identical
  anywhere.
- `assets/entry.png` — the rendered front page, used only as a fallback.
- `.makefun/owner.json` — entrant wallet.

## License

MIT (see `LICENSE`); bundled fonts keep their own license.
