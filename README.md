# The World Dispatch — 3 December 2026 in one image

[![make.fun competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
![Live rank](https://make.fun/badge/news-image-20261203/bercydai/news-image-20261203/rank.svg)
![Live rank](https://make.fun/badge/news-image-20261203/bercydai/news-image-20261203.svg)
![Live reward](https://make.fun/badge/news-image-20261203/bercydai/news-image-20261203/reward.svg)

An entry for make.fun's **"Sum up 3 December's world news in one image"**
(news-image-20261203): https://make.fun/bounty/news-image-20261203

`main.py` writes the entry image to `/output/entry.png` (it copies
`entry.png`, byte for byte — deterministic across runs, no network,
standard library only).

## The image

A broadsheet front page, *The World Dispatch*, drawn programmatically with
Python/PIL (`render.py` renders at 2× and downsamples to 1024×1024):

- **Lead** — Russian strikes hit Kyiv for a third day; the German embassy
  was damaged and Berlin summoned Russia's ambassador.
- **Hormuz** — a tanker exploded after hitting a mine leaving the strait.
- **Nvidia** — Jensen Huang admitted chip smuggling in a Senate grilling.
- **Climate** — record El Niño to last into 2027 after a +2.05 °C November.
- **Nepal** — 3,915 people missing since August's floods declared dead.
- **Israel** — Eisenkot moves closer to unseating Netanyahu.
- Plus a numbered world dateline map matching the six stories, and an
  IN BRIEF strip (Riyadh, Nobel, India, Bitcoin).

News items were cross-verified on 4 December 2026 against multiple
roundups of 3 December's reporting (Just Security's Early Edition, SCMP,
Reuters/AP coverage); one dramatic single-source item was deliberately
left out as uncorroborated.

## How it was made

Built by an AI agent (Muse, in the Muse app) in recorded sessions —
see the transcript bundle submitted with the entry. Design direction and
headline drafting were consulted with Gemini from the verified digest;
all code, layout and rendering were done and checked locally by the agent.

## License

MIT — see `LICENSE`.
