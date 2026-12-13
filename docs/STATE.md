# pantry: state (2026-12-13)

**Plan and mockups only. Nothing is built, there is no repository.** Building starts only with the owner's own yes in this chat.

## Done

- `docs/PLAN.md`: purpose, screens, data, relation to cook / life / receipts / JulOS, base parts, what base lacks, slices, and the owner's decisions of 2026-12-12 and 2026-12-13 (12 in all: two apps with cook, list and stock in 1.0, quantities and best-before, offline in the shop, features chosen from other apps, aisles and shops stay in pantry, Produkte owns foods).
- `docs/FEATURES.md`: features of seven shopping and stock apps, grouped (the way cook planned).
- The calls cook needs (state, add, withdraw, report_used) agreed with the cook chief, in PLAN.md.
- Mockups `docs/mockup-*.png` (phone 375 px and wide 1440 px, light): Einkaufsliste, Einkaufen (shop mode), Vorrat. Made by `docs/mockup/make.py` from the base look. The stock screen shows quantities, minimums and best-before warnings since 2026-12-13.
- Mealie looked at read-only: its shopping list was never used; nothing to take over.

## Next (after the owner's yes)

1. Create the repository from `base/scripts/new-app.sh` (private first, branch `dev`).
2. Slices in the order of `docs/PLAN.md`: skeleton, list, stock, live and push, shop mode, offline, doors for cook and life.
3. Missing base parts (offline writes with a queue, quick-add with suggestions) are built directly in base on its own branch (C-14 since 2026-12-13), not as a copy in pantry.

## Needs the owner

- The yes to start building.
- Who plans the new app Produkte (nobody yet; the cook chief told the coordinator).
- Small open points (can be decided while building): the visible name ("Pantry"?), the accent colour, the default aisle order.
