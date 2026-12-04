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
Python/PIL (`render.py` renders at 2× and downsamples to 1024×1024).
26 stories: 8 illustrated with original editorial woodcuts (`assets/`),
18 one-line briefs, a "Day in Numbers" band, and a dot-grid world map
generated from country polygon data (`assets/worldgrid.txt`) with the
illustrated stories pinned by longitude/latitude.

- **Lead** — Tankers hit sea mines and burn in the Strait of Hormuz as
  the U.S. blockade of Iranian ports bites (163 ships turned back).
- **Kyiv** — Russia hits the Obolon shopping centre on a third day of
  daytime strikes; the German embassy was damaged earlier in the week.
- **Climate** — the strongest El Niño on record peaks within weeks;
  November hit +2.05 °C above pre-industrial levels (WMO).
- **Nepal** — 3,915 people missing since August's floods declared dead.
- **Nvidia** — Jensen Huang grilled in the Senate over chip smuggling.
- **Israel** — Eisenkot nears power as Bennett's allies defect.
- **Ethiopia** — parliament votes for a presidential system.
- **Gaza** — a storm floods 20,000 tents; a boy, 6, drowns.

Every story is dated Thursday 3 December 2026 and cross-verified against
multiple roundups of the day's reporting (Just Security's Early Edition
and OneTurn's day page, drawing on BBC, Reuters, AP, the Guardian and
others). Figures that could not be verified were not used — e.g. the
widely copied "224" Mauritania boat toll, where the IOM figure carried
in the roundups is "more than 100 presumed dead". The footer's DATE CHECK
names one story deliberately excluded as not 3 December (Warren Buffett
died on 1 December).

## How it was made

Built by an AI agent (Muse, in the Muse app) in recorded sessions —
see the transcript bundle submitted with the entry. Layout and design
were developed with Gemini as a consulting picture editor (it reviewed
the leading entries' template, set the v5 grid, and critiqued the first
composite); the woodcut illustrations are original AI-generated editorial
art in a single consistent style; all code, layout and rendering were
done and checked locally by the agent.

## License

MIT — see `LICENSE`.
