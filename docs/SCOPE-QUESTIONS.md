# pantry: scope questions (first draft, 2026-11-27)

Status: **draft, not agreed.** Nothing is built and there is no repository. These are the questions to settle before `docs/SCOPE.md` is written.

## What pantry is (working idea)

pantry knows **what is at home, what is running out and what has to be bought**. It owns the stock and the shopping list of the household. It works on its own (own sign-in, no other app needed); opened through JulOS it is signed in at once. Other apps read from it or deliver into it through small interfaces.

## Questions for the owner

### A. What it is for

1. **What comes first in 1.0?** The shopping list (shared, live while in the shop) / the stock at home ("what do we have, what runs out") / both together from the start.
2. **Which things?** Food only / plus household (cleaning, paper) / plus drugstore and medicine / plus other things (animals, garden).
3. **Who uses it?** The owner and the second person as one household with one stock and one list (assumed, as in calendar and life) / more people of the family / separate lists per person.

### B. The stock

4. **How exact?** Simple states per item (have / low / out) / quantities (3 cans, 500 g) / quantities plus best-before dates and a warning before something spoils.
5. **Where?** One stock for the whole home / places (fridge, freezer, cellar, cupboard).
6. **How does something get in?** Tap by hand / scan the barcode with the phone (product data from a public database such as Open Food Facts, an outside service) / from a receipt in `receipts` / the AI reads a photo of the shopping / by voice or a sentence.
7. **How does something go out?** Tap "used up" / `cook` deducts the ingredients of a cooked recipe / nothing goes out by itself.
8. **"Runs out":** a minimum per item he sets / the app learns from how fast things are used and proposes / both.

### C. The shopping list

9. **Where does an item on the list come from?** By hand / automatically when something falls under its minimum / from a recipe or week plan in `cook` / proposals from the AI.
10. **In the shop:** sorted by aisle of one shop / several shops with their own order / no sorting. Must the list work without network in the shop?
11. **After shopping:** ticked items go into the stock by themselves / he confirms / nothing.
12. **Prices:** none / last price per item (from `receipts`) / a budget per week (that is `finance` territory).

### D. The AI (through the JulOS gateway, a daily limit)

13. What may it do? Proposals for the list from the plan and the stock / reading photos or receipts (note: the Codex bridge takes no images; images need an API-key provider in the gateway) / one sentence becomes several list items / "what can I cook with what is here" (probably `cook`'s job).

### E. What exists already (for the inventory)

14. **Mealie** runs today (stack `mealie`, the base of `cook`) and has its own shopping list and food list. Does he use them? Does anything else exist (a shopping-list app, a spreadsheet, Bring!, Google Keep)? Should data be taken over?

## Open boundaries with other apps (not to be decided by pantry alone)

| App | Boundary to settle | pantry's proposal |
|---|---|---|
| `todo` | todo's scope has "lists without a time (shopping, packing)"; todo's inventory proposes that pantry owns shopping | **pantry owns the shopping list**; todo keeps the other lists; pantry may deliver a task ("restock the cellar") into todo's door. Agree with the todo chief. |
| `cook` (chief may not exist yet) | Who owns ingredients, the food list and the shopping list from recipes? Mealie has both today. | cook owns recipes and the week's meal plan; it **delivers** missing ingredients onto pantry's list and **reads** the stock ("is it here?"); after cooking it may report what was used. One shared food name list is open: owned by pantry, read by cook? |
| `life` | life counts "shopping done" (its scope draft, area pantry) | pantry offers a small read capability (shopping runs done per day, items bought; no item names unless allowed). life owns no pantry data. |
| `receipts` | A scanned receipt lists what was bought | receipts may deliver bought items (and prices) into pantry's stock; pantry never reads receipts' images. |
| `calendar` | calendar's scope lists pantry as a source | pantry may deliver a date ("shopping on Saturday", "best before on Friday"). |
| `finance` | money spent on food | not pantry's: prices at most per item, budgets stay in finance. |
| `wishlist` | things to buy that are wishes, not supplies | stays in wishlist. |

## Out (proposal)

Online ordering from shops, offers and leaflets, nutrition and calories (that would be `health`), recipes (that is `cook`), a full price comparison.
