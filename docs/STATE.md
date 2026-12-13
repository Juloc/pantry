# pantry: state (2026-12-13, end of day)

**Repository exists (private, `dev` and `main`), made from base 2.0.1-dev.9.** The owner said yes to building on 2026-12-13 (relayed by the coordinator). `dev` holds the generated app plus the plan; no own feature is merged yet.

## Done

- `docs/PLAN.md`: purpose, screens, data, relation to cook / Produkte / life / receipts / JulOS, base parts, what base lacks, slices, and the owner's 14 decisions of 2026-12-12 and 2026-12-13.
- `docs/FEATURES.md`: features of seven shopping and stock apps. Mockups `docs/mockup-*.png` (made by `docs/mockup/make.py`).
- Agreed with the cook chief: the four calls state / add / withdraw / report_used. Agreed with the Produkte chief: pantry keeps a thin `items` (food_id, product_id, cached name); Produkte owns foods, barcodes, nutrition, prices; aisles, shops and places stay in pantry. Storage hints per food asked of Produkte.

## In progress

- **Branch `slice-1-skeleton`** (pushed, not merged): the example feature removed; places Liste `/`, Einkaufen `/shop`, Vorrat `/stock` with empty states; permissions `list.read` / `list.write`; one empty migration. **Not built or tested yet**: the build waited in devq until the end of the day and was stopped. Risks named by the builder: an empty migration or an empty `tools.en.txt` may be rejected by base checks; `Pantry.csproj` and docs may still name the example.
- The stock mockup source has quantities and best-before since 2026-12-13, but `docs/mockup-vorrat-*.png` is still the older picture (render was stopped).

## Next step

1. On `slice-1-skeleton`: `devq nice -n 10 dotnet build`, then `devq nice -n 10 dotnet test tests/Pantry.Tests`; fix what fails; look at the three pages at 375 px and wide; rewrite the README for Pantry; then one full check through devq and merge into `dev`.
2. Slice 2 (the list) as in `docs/PLAN.md`; the missing base parts (offline writes, quick-add with suggestions) are built in base on their own branch (C-14).

## Needs the owner

- Nothing blocking. Open small points (decide while building): the visible name ("Pantry"?), the accent colour, the default aisle order.
