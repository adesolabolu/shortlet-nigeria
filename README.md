# HavenKey Shortlets — Nigerian Shortlet Apartments

A warm, editorial shortlet website for Lagos & Abuja: sand, clay terracotta and
olive, arch-shaped photography, and serif headlines.

## Pages

- **`index.html`** — Home
  - Hero with a stay search bar (area, dates, guests → filters the listings and
    carries your dates into the booking page)
  - **Featured stays** — 4 guest favourites (tap the heart to save a home)
  - **Neighbourhood cards** — Lekki / VI & Ikoyi / Mainland / Abuja, tap to filter
  - **All stays** — every apartment in a filterable grid
  - Why HavenKey (24/7 power, self check-in…), how it works, reviews, FAQ
- **`apartment-<name>.html`** — One page per apartment (9 total, generated):
  photo gallery, specs, amenities, sleeping arrangements, neighbourhood notes,
  house rules, and a booking card with a **live price calculator** (nightly rate ×
  nights, one-time cleaning fee, weekly −10% / monthly −25% automatically,
  extras like airport pickup and private chef). Booking ends in a confirmation
  with a pre-filled WhatsApp button.

## Run it

No build step. Open `index.html`, or serve the folder:

```sh
python3 -m http.server 4175
# visit http://localhost:4175
```

## Regenerating apartment pages

The 9 detail/booking pages come from the `APARTMENTS` list in
`build_apartment_pages.py`. To change a price, photo or amenity:

1. Edit the apartment in `APARTMENTS` inside `build_apartment_pages.py`
2. Run `python3 build_apartment_pages.py`
3. Update its card on `index.html` to match

## Before going live (checklist)

- [ ] Replace WhatsApp number `2348012345678` everywhere (search for it, plus
      `WA_NUMBER` in `script.js` and `build_apartment_pages.py`, then re-run the generator)
- [ ] Connect real payments (Paystack/Flutterwave) — currently demo, no money moves
- [ ] Swap stock photos for your real apartment photos (a second photo per
      apartment is built into the detail-page gallery)
- [ ] Confirm cleaning fees, caution deposits and included housekeeping per home

## Files

- `index.html` — homepage (search, featured, neighbourhoods, all listings)
- `apartment-*.html` — individual apartment detail/booking pages (generated)
- `styles.css` — warm editorial theme (sand, clay, olive)
- `script.js` — search & filters, saved homes, booking price calculator
- `build_apartment_pages.py` — regenerates apartment pages from one listings list
