#!/usr/bin/env python3
"""Generate one detail/booking page per apartment: apartment-<slug>.html
Run: python3 build_apartment_pages.py  (from this folder)
Edit APARTMENTS below, re-run. Homepage cards in index.html are hand-written;
update them to match.
"""
import os
from urllib.parse import quote

WA_NUMBER = "2348012345678"  # <-- replace with the real WhatsApp number
HERE = os.path.dirname(os.path.abspath(__file__))
U = "https://images.unsplash.com/"
Q = "?auto=format&fit=crop&w=1400&q=80"

APARTMENTS = [
    {"slug":"lekki-palm-grove","name":"Palm Grove Residence","loc":"Lekki Phase 1, Lagos","area":"lekki","price":145000,"was":None,"clean":25000,"deposit":100000,"tag":"Guest favourite","tag_class":"","img":U+"photo-1616486338812-3dadae4b4ace"+Q,"img2":U+"photo-1484154218962-a197022b5858"+Q,"alt":"Bright living room with a grey sectional sofa and gallery wall","guests":4,"bedrooms":"2 bedrooms","beds":"2 king beds","baths":3,"size":"110 m²","desc":"A calm, light-filled 2-bedroom in the heart of Lekki Phase 1, five minutes from Landmark Beach and the Lekki-Ikoyi link bridge. Made for families, couples on work trips, and IJGB guests who want quiet luxury.","card_desc":"Light-filled 2-bed near Landmark Beach with a chef-ready kitchen.","chips":["24/7 power","Starlink WiFi","Self check-in"],"amenities":["24/7 electricity + inverter backup","Starlink Wi-Fi (300 Mbps)","Fully equipped kitchen","Washing machine & dryer","Smart lock self check-in","Netflix & 55\" smart TV","Dedicated workspace","Housekeeping every 2 days","Secure parking for 1 car","Estate gym & pool access"],"sleeping":["Bedroom 1: king bed, en-suite, blackout curtains","Bedroom 2: king bed, en-suite, work desk","Living room: 3-seater sofa & armchair"],"hood":"Walk to Admiralty Way cafés and lekki's best shawarma spots. Landmark Beach and Oniru mall are under 10 minutes. The estate is gated with 24/7 security."},
    {"slug":"vi-skyline-loft","name":"Skyline Loft","loc":"Victoria Island, Lagos","area":"island","price":120000,"was":140000,"clean":25000,"deposit":100000,"tag":"City views","tag_class":"olive","img":U+"photo-1600607687939-ce8a6c25118c"+Q,"img2":U+"photo-1595526114035-0d45ed16cfbf"+Q,"alt":"Modern loft living room with wood-panel TV wall","guests":2,"bedrooms":"1 bedroom","beds":"1 king bed","baths":2,"size":"78 m²","desc":"A sleek 1-bedroom loft high above Victoria Island with floor-to-ceiling windows staring down at the island lights. For business trips, couples and anyone who works from Lagos's commercial heart.","card_desc":"High-rise loft above VI with skyline views and a proper work desk.","chips":["Skyline views","Fast WiFi","Gym & pool"],"amenities":["24/7 electricity + inverter backup","Starlink Wi-Fi (300 Mbps)","Smart TV with Netflix","Dedicated work desk & chair","Washing machine","Fully equipped kitchenette","Rooftop pool & gym access","Smart lock self check-in","Housekeeping every 2 days","24/7 building security"],"sleeping":["Bedroom: king bed, skyline windows, blackout blinds","Living area: sofa bed for 1 extra guest"],"hood":"Steps from Victoria Island's restaurants, banks and co-working hubs. Eko Hotel and Landmark are a short drive; Ajah and the airport road are easy via Ozumba Mbadiwe."},
    {"slug":"ikoyi-garden-duplex","name":"Ikoyi Garden Duplex","loc":"Ikoyi, Lagos","area":"island","price":260000,"was":None,"clean":40000,"deposit":250000,"tag":"Staff pick","tag_class":"gold","img":U+"photo-1600585154340-be6161a56a0c"+Q,"img2":U+"photo-1578683010236-d716f9a3f461"+Q,"alt":"Modern duplex home at dusk surrounded by mature trees","guests":6,"bedrooms":"3 bedrooms","beds":"2 king + 1 queen","baths":4,"size":"210 m²","desc":"A serene 3-bedroom duplex tucked into Ikoyi's leafiest corner: private garden, evening light through the trees, and space for the whole family to spread out in peace.","card_desc":"Private-garden duplex in leafy Ikoyi: quiet, green and spacious.","chips":["Private garden","3 bedrooms","Housekeeping daily"],"amenities":["24/7 electricity + full inverter","Starlink Wi-Fi (300 Mbps)","Private garden terrace","Fully equipped kitchen + breakfast bar","Washing machine & dryer","Smart lock self check-in","Daily housekeeping included","2 secure parking spaces","Smart TVs in living room + bedrooms","Backup generator with auto-changeover"],"sleeping":["Master bedroom: king bed, en-suite, garden view","Bedroom 2: king bed, en-suite","Bedroom 3: queen bed, shares family bathroom"],"hood":"Ikoyi at its calmest: tree-lined streets, the Polo Club green nearby, and Banana Island next door. Falomo bridge puts you on VI in minutes."},
    {"slug":"yaba-creative-loft","name":"Yaba Creative Loft","loc":"Yaba, Lagos","area":"mainland","price":65000,"was":75000,"clean":15000,"deposit":50000,"tag":"Best value","tag_class":"olive","img":U+"photo-1536376072261-38c75010e6c9"+Q,"img2":U+"photo-1522708323590-d24dbb6b0267"+Q,"alt":"Industrial loft living space with brick walls and a yellow sofa","guests":3,"bedrooms":"Studio loft","beds":"Queen bed + sofa bed","baths":1,"size":"55 m²","desc":"A characterful industrial loft in Yaba: brick walls, a yellow sofa worth photographing, and the mainland's best food and coffee streets outside your door. Loved by creators, students and weekenders.","card_desc":"Brick-walled loft in Yaba with creative energy and great food nearby.","chips":["Great value","Self check-in","Fast WiFi"],"amenities":["24/7 electricity + inverter","Starlink Wi-Fi (200 Mbps)","Self check-in smart lock","Kitchenette with essentials","Work desk & reading nook","Smart TV with Netflix","Washing machine (shared floor)","Housekeeping twice a week","PS5 available on request","Bike-friendly, near Unilag gate"],"sleeping":["Main bed: queen bed in the loft sleeping nook","Living area: comfortable 2-seater sofa bed"],"hood":"Saboteur energy: Tejuosho market, Unilag, the jazz bars on Allen Avenue junction side, and mainland food spots within walking distance. Third Mainland Bridge is 5 minutes."},
    {"slug":"surulere-family-flat","name":"Surulere Family Flat","loc":"Surulere, Lagos","area":"mainland","price":85000,"was":None,"clean":20000,"deposit":75000,"tag":"","tag_class":"","img":U+"photo-1502672260266-1c1ef2d93688"+Q,"img2":U+"photo-1598928506311-c55ded91a20c"+Q,"alt":"Cosy living room with plants, sofa and a reading corner","guests":5,"bedrooms":"2 bedrooms","beds":"King + 2 singles","baths":2,"size":"95 m²","desc":"A warm, lived-in family flat in Surulere: plants by the window, a proper dining table, and room for grandma and the kids. The mainland home-from-home.","card_desc":"Warm 2-bed family flat with dining space and a reading corner.","chips":["Family sized","Self check-in","Near National Theatre"],"amenities":["24/7 electricity + inverter backup","Wi-Fi (200 Mbps)","Fully equipped kitchen","Washing machine","Smart lock self check-in","Smart TV with Netflix","Dining for 6","Housekeeping every 2 days","Secure parking for 1 car","Kids' books & board games"],"sleeping":["Bedroom 1: king bed, en-suite","Bedroom 2: two single beds (kids' room)","Living room: sofa bed for 1"],"hood":"Classic Surulere: National Theatre, the new Blue Line rail, and Surulere's legendary food streets. Victoria Island is one bridge away when you need the island."},
    {"slug":"ikeja-gra-smart-apartment","name":"Ikeja GRA Smart Apartment","loc":"Ikeja GRA, Lagos","area":"mainland","price":110000,"was":None,"clean":25000,"deposit":100000,"tag":"Near airport","tag_class":"gold","img":U+"photo-1493809842364-78817add7ffb"+Q,"img2":U+"photo-1512918728675-ed5a9ecdebfd"+Q,"alt":"Modern apartment living room with blue sofa and wall TV","guests":4,"bedrooms":"2 bedrooms","beds":"2 queen beds","baths":2,"size":"98 m²","desc":"A smart, TV-and-gadget-ready 2-bedroom in Ikeja GRA, 15 minutes from MMIA airport, minutes from Alausa offices, and quiet tree-lined streets after dark.","card_desc":"Smart 2-bed in Ikeja GRA, 15 minutes from the airport.","chips":["15 min to MMIA","Smart TV setup","Self check-in"],"amenities":["24/7 electricity + inverter backup","Starlink Wi-Fi (300 Mbps)","65\" smart TV + sound system","Fully equipped kitchen","Washing machine & dryer","Smart lock self check-in","Work desk in both bedrooms","Housekeeping every 2 days","Secure parking for 1 car","Airport pickup on request"],"sleeping":["Bedroom 1: queen bed, en-suite","Bedroom 2: queen bed, desk, shares bathroom"],"hood":"GRA calm with airport access: MMIA domestic terminal is 15 minutes door-to-terminal. Alausa secretariat, Sheraton and the Allen Avenue restaurants are all nearby."},
    {"slug":"maitama-executive-suites","name":"Maitama Executive Suites","loc":"Maitama, Abuja","area":"abuja","price":160000,"was":None,"clean":30000,"deposit":150000,"tag":"Abuja pick","tag_class":"olive","img":U+"photo-1598928506311-c55ded91a20c"+Q,"img2":U+"photo-1600121848594-d8644e57abab"+Q,"alt":"Elegant black and white living room with bookshelves","guests":4,"bedrooms":"2 bedrooms","beds":"2 king beds","baths":3,"size":"120 m²","desc":"Steady, executive calm in Maitama, Abuja's diplomatic quarter. Generous rooms, a proper study corner, and streets quiet enough to hear yourself think.","card_desc":"Executive 2-bed in Maitama's diplomatic quarter: calm and central.","chips":["Diplomatic zone","Study corner","Daily housekeeping"],"amenities":["24/7 electricity + inverter backup","Starlink Wi-Fi (300 Mbps)","Fully equipped kitchen","Washing machine & dryer","Smart lock self check-in","Study corner with desk","Smart TVs throughout","Daily housekeeping included","Secure parking for 2 cars","Close to embassies & ministries"],"sleeping":["Master bedroom: king bed, en-suite, study nook","Second bedroom: king bed, en-suite"],"hood":"Maitama's embassies, high commissions and quiet cafés. Transcorp Hilton and the CBD are 10 minutes; the airport road is a straight shot south."},
    {"slug":"wuse-luxury-loft","name":"Wuse Luxury Loft","loc":"Wuse 2, Abuja","area":"abuja","price":105000,"was":120000,"clean":20000,"deposit":100000,"tag":"","tag_class":"","img":U+"photo-1600121848594-d8644e57abab"+Q,"img2":U+"photo-1618221195710-dd6b41faaea6"+Q,"alt":"Grey luxury living room with designer furniture","guests":3,"bedrooms":"1 bedroom loft","beds":"King bed + sofa bed","baths":2,"size":"85 m²","desc":"A designer grey-and-gold loft in Wuse 2, Abuja's liveliest restaurant neighbourhood. Cook in, order in, or walk to the city's best tables.","card_desc":"Designer loft in Wuse 2, steps from Abuja's best restaurants.","chips":["Walk to restaurants","Netflix + PS5","Self check-in"],"amenities":["24/7 electricity + inverter backup","Starlink Wi-Fi (300 Mbps)","Kitchen with breakfast island","PS5 & 55\" smart TV","Washing machine","Smart lock self check-in","Housekeeping every 2 days","Secure parking for 1 car","Gym access in building","Late check-in until 11pm"],"sleeping":["Bedroom: king bed, en-suite, dressing corner","Living area: sofa bed for 1 extra guest"],"hood":"Wuse 2's restaurant row is your street: grills, sushi, shawarma and late-night spots. Jabi Lake Mall is minutes away; CBD offices are a short hop."},
    {"slug":"lekki-oceanview-penthouse","name":"Lekki Oceanview Penthouse","loc":"Oniru, Lekki, Lagos","area":"lekki","price":350000,"was":400000,"clean":50000,"deposit":300000,"tag":"Luxury","tag_class":"gold","img":U+"photo-1618221195710-dd6b41faaea6"+Q,"img2":U+"photo-1578683010236-d716f9a3f461"+Q,"alt":"Warm luxury penthouse living room with designer furniture","guests":6,"bedrooms":"3 bedrooms","beds":"2 king + queen","baths":4,"size":"180 m²","desc":"Top-floor penthouse living in Oniru: a sweeping living room, ocean-facing master suite and sunset light over the Lekki coastline. The Detty December address.","card_desc":"Top-floor penthouse with ocean-facing master suite and sunset views.","chips":["Ocean view","3 bedrooms","Rooftop access"],"amenities":["24/7 electricity + full generator","Starlink Wi-Fi (300 Mbps)","Floor-to-ceiling ocean views","Chef-grade kitchen + wine fridge","Washing machine & dryer","Smart lock self check-in","Daily housekeeping included","Rooftop terrace access","2 secure parking spaces","Late checkout on request"],"sleeping":["Ocean master: king bed, panoramic windows, spa bathroom","Bedroom 2: king bed, en-suite","Bedroom 3: queen bed, en-suite"],"hood":"Oniru's towers above Landmark Beach: sunrise over the Atlantic, sunset drinks on the terrace. Landmark mall and the beach clubs are at your feet."},
]


def naira(n):
    return "₦" + f"{int(round(n)):,}"


def thumb(url):
    return url.replace("w=1400", "w=900")


def wa_link(p, kind="enquire"):
    if kind == "enquire":
        msg = f"Hello HavenKey! I'm interested in {p['name']} in {p['loc']} ({naira(p['price'])}/night). Is it available?"
    else:
        msg = f"Hello HavenKey! I want to book {p['name']} in {p['loc']}."
    return f"https://wa.me/{WA_NUMBER}?text={quote(msg)}"


HEADER = """<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="HavenKey home">
      <span class="brand-mark" aria-hidden="true"><i data-lucide="key-round"></i></span>
      <span class="brand-name">Haven<em>Key</em><span>.</span></span>
    </a>
    <nav class="main-nav" aria-label="Main navigation">
      <a href="index.html">Home</a>
      <a href="index.html#featured">Featured stays</a>
      <a href="index.html#stays">All stays</a>
      <a href="index.html#how">How it works</a>
    </nav>
    <div class="header-actions">
      <a class="head-cta" href="__WA__" target="_blank" rel="noopener"><i data-lucide="message-circle" aria-hidden="true"></i> WhatsApp us</a>
      <a class="ig-btn" href="https://instagram.com/havenkeyshortlets" target="_blank" rel="noopener" aria-label="HavenKey on Instagram">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg>
      </a>
      <button type="button" class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="mobileNav" aria-label="Menu">
        <i data-lucide="menu" aria-hidden="true"></i>
      </button>
    </div>
  </div>
  <nav class="mobile-nav" id="mobileNav" aria-label="Mobile navigation" hidden>
    <a href="index.html">Home</a>
    <a href="index.html#featured">Featured stays</a>
    <a href="index.html#stays">All stays</a>
    <a href="index.html#how">How it works</a>
  </nav>
</header>"""

FOOTER = """
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">Haven<em>Key</em><span style="color:#d9a441">.</span></p>
      <p>Beautiful short stays in Lagos &amp; Abuja: serviced apartments with 24/7 power, fast WiFi and real housekeeping.</p>
    </div>
    <nav aria-label="Stays links">
      <h3>Stays</h3>
      <a href="index.html#featured">Featured stays</a>
      <a href="index.html#stays">All stays</a>
    </nav>
    <nav aria-label="Help links">
      <h3>Help</h3>
      <a href="index.html#how">How it works</a>
      <a href="index.html#faq-heading">FAQs</a>
      <a href="index.html#top">Contact us</a>
    </nav>
    <div>
      <h3>Talk to us</h3>
      <p>WhatsApp: <a href="https://wa.me/__WA__">+234 801 234 5678</a><br>
      Email: stay@havenkey.ng<br>
      8am-10pm, daily</p>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <p>© <span id="year"></span> HavenKey Shortlets. Demo website: replace the WhatsApp number and listing details with your real apartments before launch.</p>
  </div>
</footer>
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="en-NG">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__NAME__ - __LOC__ | HavenKey Shortlets Nigeria</title>
<meta name="description" content="__DESC__ From __PRICE__ per night. 24/7 power, fast WiFi, self check-in. Book your stay in Nigeria.">
<link rel="preload" href="fonts/outfit-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/playfair-display-normal-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="styles.css?v=2">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🔑</text></svg>">
</head>
<body>
<div class="announce" role="note">Every stay includes <b>24/7 power</b>, fast WiFi &amp; housekeeping · <b>Weekly −10% · Monthly −25%</b></div>
__HEADER__
<main>
  <div class="wrap page-head">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="index.html">Home</a><span class="crumb-sep" aria-hidden="true">/</span>
      <a href="index.html#stays">All stays</a><span class="crumb-sep" aria-hidden="true">/</span>
      <span aria-current="page">__NAME__</span>
    </nav>
  </div>

  <section class="detail-section" aria-labelledby="aptName">
    <div class="wrap detail-grid">
      <div>
        <figure class="detail-gallery">
          <img class="detail-main-img" src="__IMAGE__" alt="__ALT__" width="1400" height="1190" fetchpriority="high">
          __BADGE__
          <img class="detail-second-img" src="__IMAGE2__" alt="Second view of __NAME__" width="800" height="600" loading="lazy">
        </figure>
        <div class="detail-info">
          <p class="detail-loc"><i data-lucide="map-pin" aria-hidden="true"></i> __LOC__</p>
          <h1 id="aptName">__NAME__</h1>
          <div class="detail-price-row">
            <span class="detail-price">__PRICE__</span><span class="detail-per">per night</span>
            __WAS____SAVE__
          </div>
          <p class="detail-desc">__DESC__</p>
          <div class="spec-grid">
            <div class="spec"><i data-lucide="users" aria-hidden="true"></i><strong>__GUESTS__ guests</strong><span>Maximum occupancy</span></div>
            <div class="spec"><i data-lucide="bed-double" aria-hidden="true"></i><strong>__BEDROOMS__</strong><span>__BEDS__</span></div>
            <div class="spec"><i data-lucide="bath" aria-hidden="true"></i><strong>__BATHS__ bathrooms</strong><span>__SIZE__ apartment</span></div>
            <div class="spec"><i data-lucide="zap" aria-hidden="true"></i><strong>24/7 power</strong><span>Grid + inverter backup</span></div>
            <div class="spec"><i data-lucide="wifi" aria-hidden="true"></i><strong>Fast WiFi</strong><span>Work and stream freely</span></div>
            <div class="spec"><i data-lucide="key-round" aria-hidden="true"></i><strong>Self check-in</strong><span>Smart lock, any arrival time</span></div>
          </div>

          <div class="detail-block">
            <h2>Amenities &amp; comforts</h2>
            <ul class="amenity-grid">
__AMENITIES__
            </ul>
          </div>

          <div class="detail-block">
            <h2>Where you'll sleep</h2>
            <ul class="sleep-list">
__SLEEPING__
            </ul>
          </div>

          <div class="hood-note">
            <h3>The neighbourhood: __LOC__</h3>
            <p>__HOOD__</p>
          </div>

          <div class="detail-block">
            <h2>Good to know</h2>
            <ul class="rules">
              <li><i data-lucide="clock" aria-hidden="true"></i><span>Check-in from 2pm · Check-out by 11am (early check-in available as an extra)</span></li>
              <li><i data-lucide="id-card" aria-hidden="true"></i><span>Government ID required for the lead guest at check-in</span></li>
              <li><i data-lucide="users" aria-hidden="true"></i><span>Guest count must not exceed __GUESTS__ (no unregistered overnight visitors)</span></li>
              <li><i data-lucide="volume-x" aria-hidden="true"></i><span>Quiet hours 10pm–7am · parties and gatherings by arrangement only</span></li>
              <li><i data-lucide="cigarette-off" aria-hidden="true"></i><span>No smoking indoors · refundable caution deposit of __DEPOSIT__ held during your stay</span></li>
            </ul>
          </div>
        </div>
      </div>

      <aside class="booking-card" aria-labelledby="bookTitle">
        <div id="bookingFormWrap">
          <h2 id="bookTitle">Book your stay</h2>
          <p class="sub">__PRICE__ per night · cleaning __CLEAN__ one-time. We confirm on WhatsApp.</p>
          <form id="bookingForm" novalidate data-price="__PRICE_NUM__" data-clean="__CLEAN_NUM__" data-name="__NAME__" data-loc="__LOC__" data-capacity="__GUESTS_NUM__">
            <div class="field">
              <label for="bkName">Full name</label>
              <input type="text" id="bkName" name="name" autocomplete="name" required>
            </div>
            <div class="field">
              <label for="bkPhone">WhatsApp number</label>
              <input type="tel" id="bkPhone" name="phone" autocomplete="tel" inputmode="tel" placeholder="0803 123 4567" required>
            </div>
            <div class="field-row">
              <div class="field">
                <label for="bkIn">Check-in date</label>
                <input type="date" id="bkIn" name="checkin" required>
              </div>
              <div class="field">
                <label for="bkOut">Check-out date</label>
                <input type="date" id="bkOut" name="checkout" required>
              </div>
            </div>
            <div class="field">
              <label for="bkGuests">Guests</label>
              <select id="bkGuests" name="guests">
__GUEST_OPTIONS__
              </select>
            </div>
            <div class="field">
              <label>Extras <span class="optional">(optional)</span></label>
              <div class="extra-list">
                <label class="extra"><input type="checkbox" class="bk-extra" value="Airport pickup (Lagos/Abuja)" data-fee="20000"><span>Airport pickup with driver<small>+₦20,000</small></span></label>
                <label class="extra"><input type="checkbox" class="bk-extra" value="Private chef dinner" data-fee="75000"><span>Private chef dinner, one night<small>from ₦75,000</small></span></label>
                <label class="extra"><input type="checkbox" class="bk-extra" value="Extra mid-stay deep clean" data-fee="15000"><span>Extra mid-stay deep clean<small>+₦15,000</small></span></label>
                <label class="extra"><input type="checkbox" class="bk-extra" value="Early check-in" data-fee="10000"><span>Early check-in from 10am<small>+₦10,000</small></span></label>
              </div>
            </div>
            <div class="total-box" aria-live="polite">
              <div><span>Stay length</span><span id="bkNights">-</span></div>
              <div><span id="bkBaseLabel">Nightly rate</span><span id="bkBase">-</span></div>
              <div id="bkDiscountRow" hidden><span>Long-stay discount</span><span id="bkDiscount" class="save-note">-</span></div>
              <div><span>Cleaning fee (one-time)</span><span id="bkClean">__CLEAN__</span></div>
              <div id="bkExtrasRow" hidden><span>Extras</span><span id="bkExtras">-</span></div>
              <div class="grand"><span>Total</span><strong id="bkTotal">-</strong></div>
              <div><span>Refundable caution deposit (held)</span><span>__DEPOSIT__</span></div>
            </div>
            <p class="form-error" id="bkError" role="alert" hidden>Please check the highlighted fields: check-out must be after check-in.</p>
            <button type="submit" class="btn btn-clay btn-block">Request to book</button>
            <p class="hint" style="text-align:center;margin-top:.7rem">No payment now. We confirm availability on WhatsApp first.</p>
          </form>
        </div>

        <div class="success-view" id="bkSuccess" hidden>
          <span class="success-icon"><i data-lucide="calendar-check" aria-hidden="true"></i></span>
          <h3>Request sent, nice choice!</h3>
          <p id="bkSuccessText">We are holding your dates while we confirm.</p>
          <div class="success-recap" id="bkRecap"></div>
          <div class="success-actions">
            <a class="btn btn-wa btn-block" id="bkWaBtn" href="#" target="_blank" rel="noopener"><i data-lucide="message-circle" aria-hidden="true"></i> Confirm faster on WhatsApp</a>
            <a class="btn btn-ghost btn-block" href="index.html#stays">Browse more stays</a>
          </div>
        </div>
      </aside>
    </div>
  </section>

  <section class="section alt" aria-labelledby="relatedHeading">
    <div class="wrap">
      <div class="section-head row">
        <div>
          <p class="kicker">Keep exploring</p>
          <h2 id="relatedHeading">Other stays you may like</h2>
        </div>
        <a class="head-link" href="index.html#stays">View all stays <i data-lucide="arrow-right" aria-hidden="true"></i></a>
      </div>
      <div class="listing-grid">
__RELATED__
      </div>
    </div>
  </section>
</main>
__FOOTER__
<a class="wa-float" href="__WA_FLOAT__" target="_blank" rel="noopener" aria-label="Chat with HavenKey on WhatsApp">
  <svg width="28" height="28" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>
</a>
<div class="toast" id="toast" role="status" aria-live="polite" hidden></div>
<script src="https://unpkg.com/lucide@latest/dist/umd/lucide.min.js"></script>
<script src="script.js?v=2"></script>
</body>
</html>
"""


def card(p):
    badge = f'<span class="badge {p["tag_class"]}">{p["tag"]}</span>' if p["tag"] else ""
    was = f'<span class="was">{naira(p["was"])}</span>' if p["was"] else ""
    chips = "".join(f"<li>{c}</li>" for c in p["chips"])
    return f"""        <article class="listing-card">
          <a class="listing-media" href="apartment-{p['slug']}.html" aria-label="View {p['name']} in {p['loc']}">
            <img src="{thumb(p['img'])}" alt="{p['alt']}" width="900" height="750" loading="lazy">
            {badge}
            <span class="price-pill">{naira(p['price'])}<small> /night</small></span>
          </a>
          <div class="listing-body">
            <p class="listing-loc"><i data-lucide="map-pin" aria-hidden="true"></i> {p['loc']}</p>
            <h3><a href="apartment-{p['slug']}.html">{p['name']}</a></h3>
            <p class="listing-desc">{p['card_desc']}</p>
            <div class="spec-row"><span><i data-lucide="users" aria-hidden="true"></i>{p['guests']} guests</span><span><i data-lucide="bed-double" aria-hidden="true"></i>{p['bedrooms']}</span><span><i data-lucide="bath" aria-hidden="true"></i>{p['baths']} baths</span></div>
            <ul class="amenity-chips">{chips}</ul>
            <div class="listing-foot">{was}<span class="now">{naira(p['price'])}</span><span class="per">/ night</span></div>
            <div class="listing-actions">
              <a class="btn btn-ghost btn-small" href="apartment-{p['slug']}.html">View stay</a>
              <a class="btn btn-clay btn-small btn-grow" href="apartment-{p['slug']}.html">Book</a>
            </div>
          </div>
        </article>"""


def main():
    for i, p in enumerate(APARTMENTS):
        related = [APARTMENTS[(i + 1) % len(APARTMENTS)], APARTMENTS[(i + 3) % len(APARTMENTS)], APARTMENTS[(i + 6) % len(APARTMENTS)]]
        amenities = "\n".join(
            f'              <li><i data-lucide="check" aria-hidden="true"></i><span>{a}</span></li>' for a in p["amenities"]
        )
        sleeping = "\n".join(
            f'              <li><i data-lucide="bed-double" aria-hidden="true"></i><span>{s}</span></li>' for s in p["sleeping"]
        )
        guest_options = "".join(
            f'                <option value="{n}">{n} guest{"s" if n > 1 else ""}</option>\n' for n in range(1, p["guests"] + 1)
        )
        save = round(100 - p["price"] * 100 / p["was"]) if p["was"] else 0
        html = (
            TEMPLATE
            .replace("__HEADER__", HEADER.replace("__WA__", f"https://wa.me/{WA_NUMBER}?text=" + quote("Hello HavenKey! I want to book a shortlet stay.")))
            .replace("__NAME__", p["name"])
            .replace("__LOC__", p["loc"])
            .replace("__PRICE_NUM__", str(p["price"]))
            .replace("__PRICE__", naira(p["price"]))
            .replace("__WAS__", f'<span class="detail-was">{naira(p["was"])}</span>' if p["was"] else "")
            .replace("__SAVE__", f'<span class="save-pill">Save {save}%</span>' if p["was"] else "")
            .replace("__CLEAN_NUM__", str(p["clean"]))
            .replace("__CLEAN__", naira(p["clean"]))
            .replace("__DEPOSIT__", naira(p["deposit"]))
            .replace("__DESC__", p["desc"])
            .replace("__IMAGE2__", p["img2"])
            .replace("__IMAGE__", p["img"])
            .replace("__ALT__", p["alt"])
            .replace("__BADGE__", f'<span class="detail-badge">{p["tag"]}</span>' if p["tag"] else "")
            .replace("__GUESTS_NUM__", str(p["guests"]))
            .replace("__GUESTS__", str(p["guests"]))
            .replace("__BEDROOMS__", p["bedrooms"])
            .replace("__BEDS__", p["beds"])
            .replace("__BATHS__", str(p["baths"]))
            .replace("__SIZE__", p["size"])
            .replace("__AMENITIES__", amenities)
            .replace("__SLEEPING__", sleeping)
            .replace("__HOOD__", p["hood"])
            .replace("__GUEST_OPTIONS__", guest_options)
            .replace("__RELATED__", "\n".join(card(r) for r in related))
            .replace("__FOOTER__", FOOTER.replace("__WA__", WA_NUMBER))
            .replace("__WA_FLOAT__", wa_link(p, "enquire"))
        )
        path = os.path.join(HERE, f"apartment-{p['slug']}.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", os.path.basename(path))
    print(f"{len(APARTMENTS)} apartment pages generated.")


if __name__ == "__main__":
    main()
