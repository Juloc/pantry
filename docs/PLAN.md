# pantry: plan (2026-12-11, decisions 2026-12-12 and 2026-12-13)

Status: **plan and mockup only.** Nothing is built, there is no repository. Building starts only after the owner's yes. The owner's answers to the open decisions are at the end ("Decisions").

## What pantry is for

pantry is the household's **shopping list and stock**: what has to be bought, what is at home, what runs out. The first job is the shopping list the whole household shares on the phone: anyone adds an item in two seconds, the one in the shop ticks it off, the others see it at once. The stock grows out of the list: what was bought is at home, what is used up goes back on the list.

Three promises, in this order:

1. **Fast to add.** One field at the top, suggestions from what the household bought before, one tap. "3 Milch" is understood as amount and item.
2. **Works in the shop.** Sorted by the aisles of the chosen shop, big rows, one tap ticks. It keeps working without network and catches up when the network is back.
3. **Shared and live.** Everybody in the household sees the same list; a new item from the other person appears without reloading (and as a push on the phone, if wanted).

Out: online ordering, offers and leaflets, prices and budgets (`finance`), nutrition (`health`), recipes and the meal plan (`cook`), wishes (`wishlist`).

## What exists today (stock-taking)

- **Mealie** (stack `mealie`, v3.29.0, SQLite) was looked at read-only on 2026-12-11: 2 people in one household, 8 recipes (last one 2026-03), one week of meal plan (2025-04), **one shopping list with 0 items, never used**. The 222 foods and 21 labels are Mealie's default seed. **Nothing to take over for pantry.** Whether Mealie stays is `cook`'s decision.
- No other shopping-list app was found on the server. Whether the household uses a phone app (Bring!, Keep or similar) today is a question for the owner; an import is not planned.
- `cook` and `life` are drafts too (scope questions only). Both already agree with the boundary below.

## Main screens

The places of the menu (phone: the pill at the bottom; wide: the side menu):

1. **Liste** (the home). The quick-add field on top with suggestion chips (often bought, "running low" from the stock). Below, the open items grouped by aisle (Obst & Gemüse, Kühlregal, Brot, Trocken, Drogerie, ...), each row: tick, name, amount, a quiet second line with who added it or where it came from (`cook`: "für Lasagne"). Ticked items fall into a folded "Im Wagen" group and can be untapped. Tap on a row: a sheet (phone) or the side panel (wide) with amount, note, aisle, shop, delete.
2. **Einkaufen** (shop mode, opened from the list). The same list, sorted by the order of the chosen shop, larger rows, a counter "7 von 12", a quiet line when offline ("Offline – wird nachgeschickt"). "Fertig" ends the run: ticked items count as bought and go into the stock; the run is one entry for `life`.
3. **Vorrat** (stock). Everything the household keeps, grouped by place, each with its quantity ("3 Dosen", "500 g"), its minimum and the nearest best-before date. Below the minimum it shows "knapp" (or "leer") and offers "auf die Liste"; a few days before a best-before date it warns ("Joghurt läuft Freitag ab"). Filters: "Knapp und leer", "Läuft bald ab", by place. Using something is a quick "−1" or "aufgebraucht".
4. **Settings** (the base's frame): shops and their aisle order, aisles, places, push on/off, connections (cook, life), the AI key.

Wide (1440 px): side menu, the list in the middle, the side panel of the chosen item on the right (UI-22); the stock as an explorer table (UI-17).

Mockups: `docs/mockup-*.png` (phone 375 px and wide 1440 px, light), made by `docs/mockup/make.py` from the base look (HTML beside it).

## Data (plain SQL, PostgreSQL, one household per installation)

Every person of the installation belongs to the one household; all rows are shared. Ids are uuids made on the client too (so an item added offline keeps its id).

| Table | Columns (main) |
|---|---|
| `items` | the household's own things (thin, the names live in Produkte): id, food_id (Produkte, null when absent), product_id (the preferred pack, optional), name (cached copy, the fallback without Produkte), aisle_id, unit, place_id, min_quantity, warn_days (before best-before), open_days and open_place_id (shorter shelf life and another place once opened; the default comes from Produkte), times_bought, last_bought_at |
| `lists` | id, name (Wocheneinkauf, Baumarkt, Party), position; the first is the default |
| `stock_lots` | what is at home, one row per purchase with its own date: id, item_id, quantity, best_before (optional), opened_at (optional), frozen_at (optional), place_id, added_at, from_run_id; the item's stock is the sum of its lots, used first is the lot that runs out first |
| `aisles` | id, name, icon, default order |
| `shops` | id, name, location (optional, for "which shop am I in"); `shop_aisles` (shop_id, aisle_id, position, learned from the ticking order) |
| `places` | id, name (Kühlschrank, Vorratsschrank, Keller, Bad) |
| `list_entries` | id, list_id, item_id, amount text, note, source (hand, cook, stock, ai, tool), source_ref (e.g. the recipe), added_by, added_at, ticked_by, ticked_at, run_id, version |
| `runs` | a shopping run: id, shop_id, started_by, started_at, finished_at, count |
| `ops` | the offline queue's receipts: op id (from the client), applied_at; a repeated op is answered and not applied twice |

A tick, an add and an undo are each one small write; the newest write per field wins (a tick and an untick from two phones: the later one wins, both see the result live).

## Relation to other apps

| App | What flows | How |
|---|---|---|
| `cook` | Four batch calls, a food named by `food_id` (Produkte) or by text when there is none (agreed with the cook chief, 2026-12-13): **state**(foods[], up to ~200) → per food the quantity or have/low/out and the nearest best-before; **add**(items with food, amount, unit, source "cook", source_ref (recipe or week), label "für Linsen-Dal", needed_by optional), pantry merges the same food, amounts arrive already summed for the planned portions (meal prep); **withdraw**(source_ref) removes cook's not yet ticked items when a plan changes; **report_used**(items, source_ref) arrives as a proposal the person confirms or corrects. "da / fehlt" is a hint, never a block (the owner's words: the stock is run by people and often not booked exactly). | connect (CONTRACT-03), scopes `list.add`, `list.withdraw`, `stock.read`, `stock.use`; `[ServiceEndpoint]` services of area `Door`; a short capability file in base's docs. |
| `Produkte` (new app, folder `products`, its chief proposed this on 2026-12-13) | Owns `foods` ("Milch") and `products` (a pack with barcode, brand, size), nutrition, allergens, aliases, a default category and the price history (from receipts). pantry keeps a thin `items` with `food_id`/`product_id` and a cached name; no barcode column in pantry (scan → Produkte → pantry's item). Its category is only a hint for the aisle on first add. **Aisles, shops and their order stay in pantry** (decision 8). If pantry runs before Produkte, a one-time "mit Produkte verknüpfen" matches names (`catalog.match`). The barcode scan part goes to base (C-14). | connect, scopes `catalog.read` (quick-add suggestions, by ids, by barcode) and `catalog.add` (a newly typed name becomes a food marked "neu"). |
| `life` | life counts finished shopping runs per day (no item names). | connect, scope `runs.read`. |
| `receipts` | the bought items of a scanned receipt go into the stock (as a proposal like after a run); its prices go to Produkte. | connect, scope `stock.add`; pantry never reads images. |
| `todo` | pantry owns the shopping list; todo keeps the other lists. | none in 1.0. |
| `calendar` | later, maybe: "Einkauf Samstag". | none in 1.0. |
| JulOS | a desk widget "Einkaufsliste" (count, first five items, the add field opens the app); the owner's AI adds items through the tool door ("schreib Milch auf die Liste"). | Widget (SHELL-04), tool door (TOOL-01 to 06). |

## Base parts it uses

From `base/docs/MAP.md` (2.0.0-dev.68) and the guide's contents:

- Frame and look: `Shell` (side menu wide, pill on the phone, `pill-add`), `PageHead`, `Card`, `RowList`/`ListRow` with `RowGroup` (the aisles), `tick-button`, `AddRow`, `FilterChips`/`chips` (suggestions, filters), `Badge`/`StateChip` (da/knapp/leer), `EmptyState`, `DialogCard`/sheet, `Table` as explorer with `TablePanel` (stock on wide), `FormSegmented`, `Confirm`.
- Live: `MapLiveStream` + `LiveHub.Publish` + `WriteNotifier` (the list follows the other phone), `TableLive` for the stock table.
- Notifications and push: `Notifier`, `PushSink` ("Sam hat 3 Sachen auf die Liste gesetzt", at most one per few minutes, off by default).
- Installable PWA (`Installable`, manifest, icons, `pwa.js`, the offline line).
- Connect, both halves (cook and life ask, pantry grants), `[ServiceEndpoint]`, tool door with freed tools and undo (the AI adds items), `Widget` for the desk, the AI through the hub (later: "a sentence becomes several items").
- Installed by JulOS (`install.json`, shared PostgreSQL).

## What base or JulOS lacks (C-14 since 2026-12-13: built directly in base on its own branch, no copy in pantry)

1. **Offline writes** (the most important gap). Base's `sw.js` caches only the static shell and never a page that needs a session (SEC-08). The shop needs: the list kept on the phone, ticks and adds queued while offline, sent with their op id when the network is back, and the "Offline – wird nachgeschickt" line. Proposal for base: a small "offline list" part (a page's data as a signed, per-person snapshot in IndexedDB, a write queue with idempotent op ids, conflict rule "newest per field"). The owner wants it (decision 4); it is built in base (C-14), and pantry uses it through a base dev tag.
2. **Quick-add with suggestions**: a text field whose chips come from the server as one types (prefix search, top 6), with "Enter adds". `FormSelect.Search` is close but chooses instead of adding. Small part for base.
3. **Grouped list with a fold "done" group and live rows**: `RowGroup` + `tick-button` exist; a row moving into the "Im Wagen" group live is new glue (stays in the app, maybe a base part later).
4. **Share target** (later): the manifest has no `share_target`, so "share text to pantry" from another phone app is not possible. Small base change.
5. **Barcode scan** (after 1.0, decision 11): the browser's `BarcodeDetector` (Chrome on Android, no package) as a base part shared with Produkte; the product data comes from Produkte.

Nothing missing in JulOS beyond the store entry and the widget slot.

## Slices of building (after the owner's yes)

Each slice is small, ends checked at 375 px and wide (C-10), and goes to `dev`. Missing base parts are built in base on their own branch (C-14). The owner picks almost every feature, so the order is ours: 1.0 is slices 1 to 7.

1. **Skeleton**: app from `base/scripts/new-app.sh`, name, icon, accent, places Liste / Einkaufen / Vorrat, `install.json`, empty states.
2. **The list**: items, aisles (a seeded German default order), quick add with suggestions and "3 Milch" parsing, pasting several lines, tick/untick, "Im Wagen" fold, who added it, sheet or side panel to edit, delete with undo, several lists.
3. **Stock**: places (Küchenschrank, Keller, Kühlschrank, Gefrierschrank, Bad), lots with quantity and optional best-before, "geöffnet" (shorter shelf life, maybe another place) and "eingefroren" with its date, minimum per item; below the minimum a suggestion above the list (one tap adds it); "−1" and "aufgebraucht"; filters; explorer table on wide.
4. **Shop mode**: shops and their aisle order, the order learned from ticking, each row shows its target place so bags can be packed by place at the checkout, the run (counter, "Fertig"), then a put-away list by place ("Kühlschrank: Milch, Butter. Bad: Zahnpasta") to tick while putting things away; at "Fertig" the ticked items go into the stock with proposed amounts and dates that can be changed or skipped.
5. **Offline in the shop**: the base part (offline writes with a queue), tested with the network switched off.
6. **Live and push**: live stream for the list, push on new items (per person, can be switched off), the warning before best-before dates, a reminder by time ("Samstag 10 Uhr, 8 Sachen offen"), and on opening the app in a shop that shop is chosen (location only at that moment, with permission).
7. **Doors for other apps**: the four cook calls, `progress` for life, the tool door (the JulOS assistant adds items, with undo), the desk widget.

Then, each its own slice: storage tips per food (from Produkte), one sentence becomes several items (AI), the Produkte link (barcode scan, nutrition), receipts into the stock, prices per item and the estimated cost of the list (from Produkte), offers from leaflets (needs an outside source, asked again then), share target, a real phone app for reminders at the shop.

## Decisions

The owner's answers of 2026-12-12 (asked with the mockups):

1. **Two apps.** pantry owns the shopping list and the stock; `cook` owns recipes and the meal plan, delivers missing ingredients onto pantry's list and reads the stock. *Why:* each app stays small, and the boundary is the one both drafts already proposed.
2. **List and stock together in 1.0**, not the list first. The stock is slice 6 and comes right after the list (order above).
3. **Quantities and best-before dates** in the stock (not only da / knapp / leer): a minimum per item and a warning before something spoils. Hence the table `stock_lots`. The stock mockup shows quantities, minimums and best-before warnings (updated 2026-12-13).
4. **The list works offline in the shop**: ticks and adds are queued and sent later. Base lacks this part; it is built in base (C-14).

The owner's answers of 2026-12-13 (two forms; features of other apps in `docs/FEATURES.md`; his words where he added some):

5. **Adding:** suggestions while typing; one sentence becomes several items (AI); pasting a text, one line per item. No photo of a paper list.
6. **In the shop:** an order per shop; the order is learned from ticking; several lists; a reminder at the shop: "Beides, später echte App" — now the shop is recognised when the app is opened there, plus a reminder by time; a real reminder by location waits for a phone app.
7. **Family:** live and push; who added an item; the desk widget; the JulOS assistant adds items.
8. **Produkte:** aisles and shops stay in pantry; Produkte owns foods and products (barcode, nutrition, sub-ingredients). pantry works without Produkte.
9. **Below the minimum:** a suggestion above the list, one tap adds it; never added by itself.
10. **After shopping:** ticked items go into the stock with proposed amounts and best-before dates that can be corrected or skipped.
11. **Stock extras:** a warning before best-before (cook may propose recipes that use it up); barcode scan (through Produkte); receipts fill the stock; prices per item. His words: "Preise und Rabatte aus Katalogen? Planen wie viel wird der Einkauf kosten, vielleicht gehören die Daten aber eher in Produkte, aber pantry kann schon Schätzung daraus anzeigen."
12. **Prices:** first from the household's own receipts, offers from leaflets later (they need an outside source).
13. **Putting away** (his question: "welche Tüte beim Einkaufen direkt vorsortieren, Bad die Drogerie-Sachen"): places; the target place shown in the shop to pack bags by place; a put-away list by place after "Fertig".
14. **Storing:** opened or closed (shorter shelf life once opened, maybe another place); frozen with its date and a warning (cook may remind to thaw); storage tips per food. The general knowledge (where, freezable, days once opened) lives in Produkte; the household's own places stay in pantry.

Still open, to settle when building starts: the app's visible name ("Pantry" in the mockup), the accent colour, the default aisle order, and who plans the Produkte app.
