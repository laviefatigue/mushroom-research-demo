# Art Bible — Mushroom Research Demo

World: `mushroom-research-demo` (`world-grammar.json` schema 2.0)  
Primary Unit: `units/mushroom-deck` (`kind: screen`)  
Mechanical Gate: `dup check --project . --all` (Design Unit Process v2)

---

## 1. Visual Direction & Editorial Identity

An editorial field-research dossier for a NW Portland metro gourmet mushroom study: warm dark-room archival ground paired with tactile parchment evidence slabs, crisp data typography, and primary visual evidence (maps, charts, interactive calculators, live tables) surfaced immediately on every spread.

- **Visual-First Hierarchy**: Every spread leads with its primary visual artifact (radial lead map, temperature band chart, species comparison grid, live unit-economics calculator, interactive lead finder, scalable buy list). Prose serves strictly as concise captions and decision callouts.
- **Natural Vertical Rhythm**: Spreads flow cleanly within a generous editorial grid without artificial `style.zoom` compression. Desktop viewports use a structured multi-column canvas; narrow/mobile viewports stack gracefully into single-column cards.
- **Fidelity Ladder**: `rung1-wireframe.svg` (monochrome orthographic layout schematic) -> `02-wip` flat structural implementation -> `03-dailies` sealed multi-viewport captures -> blind sighted cross-provider review -> published release.

---

## 2. Palette & Surface Tokens

| Token | Hex | Role |
|---|---|---|
| `--ground` | `#14110d` | Warm dark archival canvas ground |
| `--surface` | `#1d1913` | Elevated card & panel surface |
| `--surface-border` | `#332c22` | Hairline structural dividers & card borders |
| `--parchment` | `#ece2cc` | Primary light evidence slab & verdict card |
| `--parchment-deep` | `#e0d3b6` | Secondary parchment table header / callout tint |
| `--ink-light` | `#f2ead9` | Primary text on dark ground/surface |
| `--ink-muted` | `#b5a892` | Secondary captions & axis ticks on dark surface |
| `--ink-dark` | `#1d1913` | Primary text on parchment slabs |
| `--accent-rust` | `#c9622f` | Part 3 / action / warning / highlight accent |
| `--accent-sage` | `#6fa9a0` | Part 1 / biology / positive margin / viable band |
| `--accent-amber` | `#f0b54a` | Part 2 / market / tier-A best leads / focus indicator |

---

## 3. Typography

Loaded via Google Fonts with graceful system fallbacks:

- **Display / Spread Headings**: `Fraunces`, Georgia, serif — editorial optical sizing, tight tracking on H1/H2.
- **UI / Body / Tables**: `Inter`, system-ui, -apple-system, sans-serif — tabular numerals (`font-variant-numeric: tabular-nums`) for all financial and metric columns.
- **Data / Labels / Coordinates / Citations**: `JetBrains Mono`, ui-monospace, monospace — slide indices, metadata tags, financial outputs, citation chips.
- **Minimum Legible Floor**: All body copy, table cells, axis labels, and control labels must remain `>= 12px` computed font size at every supported viewport.

---

## 4. Explicit Structural Bans

1. **No pure `#000000` backgrounds or harsh flat `#ffffff` cards.** Always use the warm archival dark ground (`#14110d` / `#1d1913`) and warm parchment slabs (`#ece2cc` / `#e0d3b6`).
2. **Never rely on CSS `style.zoom` (< 1.0) shrinkage to cram overflowing slides.** Allow natural vertical reading rhythm within each spread and responsive reflow across breakpoints.
3. **Never hide primary visual evidence (lead map, charts, live calculator) behind secondary tabs or walls of prose.** Lead maps, climate curves, and the live calculator must render visibly on initial spread entry.
4. **Never render body or label text below `12px`, clipped tables, or overlapping cards** across all target viewports: `1920x1080`, `1440x900`, `1280x720`, `1024x768`, and `390x844`.
5. **Zero console errors, zero dead clicks, zero broken links.** Every roadmap link, citation jump (`#src-*`), filter, scaler, calculator input, and external GitHub repository source link must resolve cleanly without runtime errors.

---

## 5. Human Readability Ruling (v003)

Direct owner ruling on v002 (reviewing `s03`): *"Ok now make it readable for humans. That looks super dense."*

Every spread in v003+ enforces the following editorial standards on top of the existing palette and typography tokens:

1. **Zero Inline Citation Boxes**: Never render bordered amber pill boxes inline in headlines, leads, or mid-sentence copy. Style `.cite` as quiet, understated, unboxed muted mono links (`rgba(240, 181, 74, 0.72)`, underline on hover) and place each spread's clickable source links in one calm `Sources:` footer row at the bottom of the spread.
2. **Human-Scale Typography & Whitespace**: Center the reading canvas at `max-width: 1120px` with generous outer padding (`44px 48px 72px` desktop; `24px 20px 56px` mobile). Set primary body copy to `16px / 1.6` in high-contrast warm cream (`#ece4d5`), secondary copy to `15px / 1.55` (`#d5cab6`), and leads to `18px / 1.55` (`max-width: 60ch`). Maintain `36px–44px` vertical rhythm between major bands, `24px–28px` inside cards, and `20px–24px` grid gaps.
3. **Calm Minimal Eyebrows & Flat Surface Hierarchy**: Replace multi-part uppercase eyebrow banners with one quiet kicker (`03 · HOW THEY GROW`). Never nest bordered cards inside bordered cards; use subtle surface shifts (`#1b1712`), ultra-soft borders (`rgba(255, 244, 225, 0.08)`), and clean whitespace/hairlines.
4. **Natural Vertical Flow & Non-Overlapping Shell**: Stop cramping rich spreads into a single 1080p frame. Use a 3-row flex-column page shell (`header.top` + `.book-stage` + `nav.strip`) so scrollable spread content never slides underneath or gets clipped by the bottom navigation rail on any viewport.
