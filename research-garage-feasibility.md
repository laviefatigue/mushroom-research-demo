# Garage mushroom feasibility: NW Portland metro, OR

## Question

Could a micro gourmet-mushroom business run out of a Portland-metro garage? It would use the Chesed Farms method from the UpFlip video, checked against university research (OSU first). How would it grow, both by size and by kind of mushroom?

## Method

- **The video.** Every clue, with timestamps, is in `01-video-clues.md`.
- **Leads.** We took every food business within 16 miles from OpenStreetMap and removed chains. A program then read 1,735 of their websites for the video's clue: "buys local" plus mushrooms on the menu. Data is in `source/data/`; the list is `accounts-near-garage.csv`.
- **Market research.** Competitors, markets, prices, rules and bag sellers: `research/portland-market-research.md`.
- **Science lanes.**
  - S1, the bag recipe: [research-s1-substrate-recipe.md](research-s1-substrate-recipe.md). The lead checked its key numbers against the papers' text.
  - S2, process and climate (running).
  - S3, OSU and researchers (running).
- **The book.** Built by `py _build/build_book.py`. It was checked in a browser at 1024×768, 1280×720, 1366×768, 1440×900, 1920×1080, 2560×1440 and a 390 px phone. Every page fits the window with no scrolling inside the page, the controls all work, and the calculator was tested.

## Findings

- **The market is crowded.** Chesed started in a town with no grower (01:49). Portland has at least 15 sellers. KJ Mushrooms already sells 3 and 6 miles from the garage.
- **There are leads, but not many.** 39 places buy local and serve mushrooms (11 within 9 miles), and 80 more name a gourmet mushroom. These are minimums, because 560 websites couldn't be read.
- **Market size:**
  - About $720k a year at farm prices for the whole Portland area. This is a floor, because the federal count leaves out Oregon.
  - The reachable market is 119 restaurants plus 5 farmers markets.
  - Year one could be 15–50 lb a week.
- **The research corrects the video.**
  - Supplement: 20% add-in is the standard, and soy hulls beat wheat bran by 44% in lion's mane.
  - Seed grain: the video's rate works out to 0.5–1.7%, against 2–5% in the papers.
  - Yield: the first picking gives about 1.0–1.4 lb per 10-lb bag, not the video's ~2 lb.
- **Money, at 1.5 lb per bag:**
  - Bought bags cost $22–37 per pound of mushrooms grown.
  - In the garage at step 1 (30 lb a week), we'd keep about $122 a week, roughly $9 an hour.
  - In the full garage at step 2 (80 lb a week), we'd keep about $409 a week, roughly $16 an hour.
  - At the video farm's size in a rented building, it loses money.
- **The best openings:** chestnut ($16/lb, few growers), lion's mane in grocery stores, and the Tigard, Tamarack, Adelante and Cedar Mill markets.

## Recommendation

1. Run the book's 90-day test. Start with three calls (county zoning, ODA, OSU Extension) and a temperature logger in the garage.
2. Walk in to the 11 nearest best leads.
3. Try 10 bought bags, then 30 homemade ones split three ways to compare bran, oat pellets and soy hulls.
4. Go further only if 3 or more chefs commit and step 1 earns over about $15 an hour on real numbers.

## Sources

- Book with all sources (pages 25–28): [book/index.html](book/index.html), 2026-11-25.
- Bag recipe papers and checks: [research-s1-substrate-recipe.md](research-s1-substrate-recipe.md).
- Market research, 61 sources: `research/portland-market-research.md`, 2026-11-24.
