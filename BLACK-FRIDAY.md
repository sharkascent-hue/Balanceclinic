# Black Friday (stored for next year)

Black Friday 2026 ran from 19 November to 3 December 2026. Everything is still in the code, switched off.

## Switch it back on

In `build.py`:

1. `BLACK_FRIDAY = True`: brings back the Black Friday bar at the top of every page, the home page banner, the
   Black Friday voucher cards on the gift vouchers page and the "Black Friday" tag in the menu.
2. `OFFERS_ON = True`: brings back the offers page (`/shop/offers`), the "Offers" link in the top menu,
   "Black Friday Offers" in the full menu, and the offers in the basket and Stripe checkout.
3. `LIVE_UNTIL`: the date the "NOW LIVE" story video on the home page removes itself. Set it to the new end date
   (midnight Irish time, written in UTC; Ireland is on UTC in winter).
4. Update prices and dates (below), run `python3 build.py`, commit and push.

## What is stored

- **Voucher deals** (`BF_DEALS`): €50 for €39, €100 for €75, €200 for €150, €500 for €350.
  These are sold on VoucherConnect (`VOUCHER_STORE`), so the same deals must be set up there too.
- **Treatment offers** (`OFFERS`, 18 offers, with flyer images in `assets/img/offers/`):
  - Laser hair removal, 10 sessions: full face €399, full back & shoulders €599,
    lower legs + any bikini + underarms €549, full legs + any bikini + underarms €699
  - Lumenis M22 IPL face × 5 €499 (was €1,060)
  - Christmas glow stack: M22 IPL + Alumier Radiant peel €155 (was €370)
  - 8 CACI booster facials €699 (+ 2 Venus face or 2 Alumier peels at 30% off, by phone)
  - Total anti-ageing programme: 10 CACI boosters + 8 Venus neck & jowls €1,250 (was €2,050)
  - Christmas prep: CACI facial + Alumier peel €185
  - Venus Legacy face × 8 €499, neck & jowls × 8 €420
  - Venus Legacy thighs × 6 €480 (was €1,320)
  - Dermapen microneedling with blue light & EMS €499 (was €960)
  - The Glassifier, Idenel liquid microneedling €149 (was €239)
  - Any 4 Alumier peels €289, any 4 advanced Alumier peels €399
  - Lymphatic drainage massage & Medicube custom facial €120 (was €180)
  - Back, neck & shoulder + Indian head massage €59
  - 15% off Alumier products through the clinic portal (https://eu.alumiermd.com?code=661300D1)
- **"NOW LIVE" story video**: `assets/video/bf-live.mp4` (home page section `live_band`).

The flyers, prices and wording will need checking before going live again: the 2026 flyers mention Christmas 2026.

# Seasonal offers: how they switch

- `OFFER_SEASON` in `build.py` picks what the offers page (`/shop/offers`) shows: `"blackfriday"`, `"christmas"` or `None` (no offers page).
- Christmas 2026 offers are in `XMAS_OFFERS` (flyers in `assets/img/offers/xmas/`).
- `VOUCHER_SPECIAL` is a dated voucher promotion (e.g. 10% off vouchers Fri 11 – Sat 12 Dec 2026). The top bar and the
  "Christmas gift ideas" box switch to it automatically between its start and end times. The discount itself is set in VoucherConnect.
