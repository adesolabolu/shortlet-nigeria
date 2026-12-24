/* HavenKey Shortlets: search, filters, saved homes, booking calculator (demo) */
(function () {
  "use strict";

  var WA_NUMBER = "2348012345678"; /* <-- replace with the real WhatsApp number */

  function naira(n) {
    return "₦" + String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
  }
  function isoDate(d) {
    var p = function (x) { return String(x).padStart(2, "0"); };
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate());
  }
  function parseDate(v) {
    if (!v) return null;
    var parts = v.split("-").map(Number);
    if (parts.length !== 3 || parts.some(isNaN)) return null;
    return new Date(parts[0], parts[1] - 1, parts[2]);
  }
  function fmtDate(v) {
    var d = parseDate(v);
    if (!d) return v || "-";
    try {
      return d.toLocaleDateString("en-NG", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
    } catch (e) { return v; }
  }
  function nightsBetween(aV, bV) {
    var a = parseDate(aV), b = parseDate(bV);
    if (!a || !b) return 0;
    return Math.round((b - a) / 86400000);
  }

  function refreshIcons() { if (window.lucide) window.lucide.createIcons(); }
  refreshIcons();

  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* Mobile nav */
  var menuBtn = document.getElementById("menuBtn");
  var mobileNav = document.getElementById("mobileNav");
  if (menuBtn && mobileNav) {
    menuBtn.addEventListener("click", function () {
      var open = mobileNav.hidden;
      mobileNav.hidden = !open;
      menuBtn.setAttribute("aria-expanded", String(open));
    });
    mobileNav.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        mobileNav.hidden = true;
        menuBtn.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* Toast */
  var toastEl = document.getElementById("toast");
  var toastTimer = null;
  function showToast(message) {
    if (!toastEl) return;
    toastEl.textContent = message;
    toastEl.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.hidden = true; }, 4200);
  }

  /* ---------- Saved homes (hearts) ---------- */
  var SAVED_KEY = "havenkey-saved-v1";
  var saved = [];
  try { saved = JSON.parse(localStorage.getItem(SAVED_KEY) || "[]"); } catch (e) { saved = []; }
  if (!Array.isArray(saved)) saved = [];

  function paintSaved() {
    document.querySelectorAll(".save-btn").forEach(function (btn) {
      var isSaved = saved.indexOf(btn.dataset.slug) !== -1;
      btn.classList.toggle("is-saved", isSaved);
      btn.setAttribute("aria-pressed", String(isSaved));
    });
  }
  document.querySelectorAll(".save-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var slug = btn.dataset.slug;
      var idx = saved.indexOf(slug);
      if (idx === -1) {
        saved.push(slug);
        showToast(btn.dataset.name + " saved to your shortlist.");
      } else {
        saved.splice(idx, 1);
        showToast(btn.dataset.name + " removed from your shortlist.");
      }
      try { localStorage.setItem(SAVED_KEY, JSON.stringify(saved)); } catch (e) {}
      paintSaved();
    });
  });
  paintSaved();

  /* ---------- Stays filter + search (homepage) ---------- */
  var chips = document.querySelectorAll(".chip[data-filter]");
  var stayCards = document.querySelectorAll("#staysGrid .listing-card");
  var staysEmpty = document.getElementById("staysEmpty");
  var filterState = { area: "all", guests: 1 };

  function applyStaysFilter() {
    chips.forEach(function (c) {
      var active = c.dataset.filter === filterState.area;
      c.classList.toggle("is-active", active);
      c.setAttribute("aria-pressed", String(active));
    });
    var visible = 0;
    stayCards.forEach(function (card) {
      var areaOk = filterState.area === "all" || card.dataset.area === filterState.area;
      var capOk = parseInt(card.dataset.capacity || "1", 10) >= filterState.guests;
      var show = areaOk && capOk;
      card.hidden = !show;
      if (show) visible++;
    });
    if (staysEmpty) staysEmpty.hidden = visible !== 0;
    return visible;
  }

  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      filterState.area = chip.dataset.filter;
      applyStaysFilter();
    });
  });

  var searchLoc = document.getElementById("searchLoc");
  var searchIn = document.getElementById("searchIn");
  var searchOut = document.getElementById("searchOut");
  var searchGuests = document.getElementById("searchGuests");
  var searchNote = document.getElementById("searchNote");

  if (searchIn && searchOut) {
    var today = new Date();
    var tomorrow = new Date(today);
    tomorrow.setDate(today.getDate() + 1);
    searchIn.min = isoDate(today);
    searchOut.min = isoDate(today);
    if (!searchIn.value) searchIn.value = isoDate(today);
    if (!searchOut.value) searchOut.value = isoDate(tomorrow);

    function updateSearchNote() {
      if (!searchNote) return;
      var n = nightsBetween(searchIn.value, searchOut.value);
      if (searchIn.value && searchOut.value && n <= 0) {
        searchNote.textContent = "Check-out must be after check-in. Pick a later date.";
      } else if (n >= 28) {
        searchNote.textContent = n + " nights: the 25% monthly saving will apply on your booking quote.";
      } else if (n >= 7) {
        searchNote.textContent = n + " nights: the 10% weekly saving will apply on your booking quote.";
      } else if (n > 0) {
        searchNote.textContent = n + (n === 1 ? " night" : " nights") + " selected. Weekly stays save 10%, monthly stays save 25%.";
      } else {
        searchNote.textContent = "Weekly stays save 10%, monthly stays save 25%, applied automatically in your booking quote.";
      }
    }
    searchIn.addEventListener("change", updateSearchNote);
    searchOut.addEventListener("change", updateSearchNote);
    updateSearchNote();

    var searchBtn = document.getElementById("searchBtn");
    if (searchBtn) {
      searchBtn.addEventListener("click", function () {
        var n = nightsBetween(searchIn.value, searchOut.value);
        if (!searchIn.value || !searchOut.value || n <= 0) {
          showToast("Please pick a check-out date after your check-in date.");
          updateSearchNote();
          return;
        }
        filterState.area = searchLoc ? searchLoc.value : "all";
        filterState.guests = searchGuests ? parseInt(searchGuests.value, 10) : 1;
        try {
          sessionStorage.setItem("havenkey-search", JSON.stringify({
            area: filterState.area,
            checkin: searchIn.value,
            checkout: searchOut.value,
            guests: filterState.guests
          }));
        } catch (e) {}
        var count = applyStaysFilter();
        var areaLabels = { all: "Lagos & Abuja", lekki: "Lekki", island: "VI & Ikoyi", mainland: "the Mainland", abuja: "Abuja" };
        showToast(count + (count === 1 ? " stay" : " stays") + " in " + (areaLabels[filterState.area] || "Nigeria") + " for " + n + (n === 1 ? " night" : " nights") + ". Tap a home to book.");
        var stays = document.getElementById("stays");
        if (stays) stays.scrollIntoView({ behavior: "smooth" });
      });
    }
  }

  /* ---------- Apartment photo gallery (detail pages) ---------- */
  var stayGallery = document.getElementById("stayGallery");
  if (stayGallery) {
    var mainImg = document.getElementById("galleryMainImg");
    var secondImg = document.getElementById("gallerySecondImg");
    var secondBtn = document.getElementById("gallerySecondBtn");
    var captionEl = document.getElementById("galleryCaption");
    var countEl = document.getElementById("galleryCount");
    var prevBtn = document.getElementById("galleryPrev");
    var nextBtn = document.getElementById("galleryNext");
    var expandBtn = document.getElementById("galleryExpand");
    var openAllBtn = document.getElementById("galleryOpenAll");
    var thumbBtns = Array.prototype.slice.call(stayGallery.querySelectorAll(".gallery-thumb"));

    var photos = thumbBtns.map(function (btn) {
      var img = btn.querySelector("img");
      return {
        src: btn.dataset.src,
        thumb: img ? img.src : btn.dataset.src,
        alt: btn.dataset.alt || "",
        label: btn.dataset.label || ""
      };
    });

    var currentIdx = 0;

    var lb = document.getElementById("galleryLightbox");
    var lbImg = document.getElementById("lbImg");
    var lbCaption = document.getElementById("lbCaption");
    var lbCount = document.getElementById("lbCount");
    var lbClose = document.getElementById("lbClose");
    var lbPrev = document.getElementById("lbPrev");
    var lbNext = document.getElementById("lbNext");
    var lbStrip = document.getElementById("lbStrip");
    var lbStripBtns = [];

    if (lbStrip && photos.length) {
      photos.forEach(function (ph, i) {
        var b = document.createElement("button");
        b.type = "button";
        b.setAttribute("aria-label", "Photo " + (i + 1) + ": " + ph.label);
        var im = document.createElement("img");
        im.src = ph.thumb;
        im.alt = ph.alt;
        im.referrerPolicy = "no-referrer";
        b.appendChild(im);
        b.addEventListener("click", function () { setPhoto(i); });
        lbStrip.appendChild(b);
        lbStripBtns.push(b);
      });
    }

    function setPhoto(index) {
      if (!photos.length) return;
      currentIdx = (index + photos.length) % photos.length;
      var ph = photos[currentIdx];
      var nextPh = photos[(currentIdx + 1) % photos.length];

      if (mainImg) {
        mainImg.src = ph.src;
        mainImg.alt = ph.alt;
      }
      if (secondImg && nextPh) {
        secondImg.src = nextPh.thumb;
        secondImg.alt = nextPh.alt;
      }
      if (secondBtn && nextPh) {
        secondBtn.setAttribute("aria-label", "View next photo: " + nextPh.label);
      }
      if (captionEl) captionEl.textContent = ph.label;
      if (countEl) countEl.textContent = (currentIdx + 1) + " / " + photos.length;

      thumbBtns.forEach(function (btn, i) {
        var active = i === currentIdx;
        btn.classList.toggle("is-active", active);
        btn.setAttribute("aria-pressed", String(active));
      });

      if (lbImg) {
        lbImg.src = ph.src;
        lbImg.alt = ph.alt;
      }
      if (lbCaption) lbCaption.textContent = ph.label;
      if (lbCount) lbCount.textContent = (currentIdx + 1) + " / " + photos.length;
      lbStripBtns.forEach(function (btn, i) {
        var active = i === currentIdx;
        btn.classList.toggle("is-active", active);
        if (active && lb && !lb.hidden) {
          btn.scrollIntoView({ behavior: "smooth", block: "nearest", inline: "center" });
        }
      });
    }

    function openLightbox(index) {
      if (!lb) return;
      if (typeof index === "number") setPhoto(index);
      lb.hidden = false;
      document.body.style.overflow = "hidden";
      if (lbClose) lbClose.focus();
    }

    function closeLightbox() {
      if (!lb || lb.hidden) return;
      lb.hidden = true;
      document.body.style.overflow = "";
    }

    thumbBtns.forEach(function (btn, i) {
      btn.addEventListener("click", function () { setPhoto(i); });
    });
    if (prevBtn) prevBtn.addEventListener("click", function (e) { e.stopPropagation(); setPhoto(currentIdx - 1); });
    if (nextBtn) nextBtn.addEventListener("click", function (e) { e.stopPropagation(); setPhoto(currentIdx + 1); });
    if (secondBtn) secondBtn.addEventListener("click", function () { setPhoto(currentIdx + 1); });
    if (mainImg) mainImg.addEventListener("click", function () { openLightbox(currentIdx); });
    if (expandBtn) expandBtn.addEventListener("click", function (e) { e.stopPropagation(); openLightbox(currentIdx); });
    if (openAllBtn) openAllBtn.addEventListener("click", function () { openLightbox(currentIdx); });
    if (lbClose) lbClose.addEventListener("click", closeLightbox);
    if (lbPrev) lbPrev.addEventListener("click", function () { setPhoto(currentIdx - 1); });
    if (lbNext) lbNext.addEventListener("click", function () { setPhoto(currentIdx + 1); });
    if (lb) {
      lb.addEventListener("click", function (e) {
        if (e.target === lb || e.target.classList.contains("lightbox-body") || e.target.classList.contains("lightbox-stage")) {
          closeLightbox();
        }
      });
    }

    document.addEventListener("keydown", function (e) {
      if (!lb || lb.hidden) return;
      if (e.key === "Escape") closeLightbox();
      else if (e.key === "ArrowLeft") setPhoto(currentIdx - 1);
      else if (e.key === "ArrowRight") setPhoto(currentIdx + 1);
    });

    /* Touch swipe on main stage and lightbox */
    function bindSwipe(el) {
      if (!el) return;
      var startX = 0;
      el.addEventListener("touchstart", function (e) {
        if (e.touches.length === 1) startX = e.touches[0].clientX;
      }, { passive: true });
      el.addEventListener("touchend", function (e) {
        if (!e.changedTouches.length) return;
        var dx = e.changedTouches[0].clientX - startX;
        if (Math.abs(dx) > 42) setPhoto(currentIdx + (dx < 0 ? 1 : -1));
      }, { passive: true });
    }
    bindSwipe(mainImg);
    bindSwipe(lbImg);

    setPhoto(0);
  }

  /* ---------- Apartment booking (detail pages) ---------- */
  var bookingForm = document.getElementById("bookingForm");
  if (bookingForm) {
    var price = parseFloat(bookingForm.dataset.price);
    var cleanFee = parseFloat(bookingForm.dataset.clean || "0");
    var aptName = bookingForm.dataset.name;
    var aptLoc = bookingForm.dataset.loc;
    var capacity = parseInt(bookingForm.dataset.capacity || "1", 10);
    var bkIn = document.getElementById("bkIn");
    var bkOut = document.getElementById("bkOut");
    var bkGuests = document.getElementById("bkGuests");

    var today2 = new Date();
    bkIn.min = isoDate(today2);
    bkOut.min = isoDate(today2);
    if (!bkIn.value) bkIn.value = isoDate(today2);
    var tmr2 = new Date(today2);
    tmr2.setDate(today2.getDate() + 1);
    if (!bkOut.value) bkOut.value = isoDate(tmr2);

    try {
      var sel = JSON.parse(sessionStorage.getItem("havenkey-search") || "null");
      if (sel) {
        if (sel.checkin) bkIn.value = sel.checkin;
        if (sel.checkout) bkOut.value = sel.checkout;
        if (sel.guests && bkGuests && sel.guests <= capacity) bkGuests.value = String(sel.guests);
      }
    } catch (e) {}

    function calc() {
      var n = nightsBetween(bkIn.value, bkOut.value);
      var nights = n > 0 ? n : 0;
      var base = nights * price;
      var rate = nights >= 28 ? 0.25 : nights >= 7 ? 0.10 : 0;
      var discount = Math.round(base * rate);
      var total = nights > 0 ? base - discount + cleanFee : 0;
      return { nights: nights, base: base, discount: discount, rate: rate, total: total };
    }

    function renderCalc() {
      var c = calc();
      var raw = nightsBetween(bkIn.value, bkOut.value);
      document.getElementById("bkNights").textContent =
        bkIn.value && bkOut.value && raw <= 0 ? "Check-out must be after check-in" :
        c.nights === 0 ? "-" : c.nights + (c.nights === 1 ? " night" : " nights");
      document.getElementById("bkBaseLabel").textContent = c.nights ? naira(price) + " × " + c.nights + (c.nights === 1 ? " night" : " nights") : "Nightly rate";
      document.getElementById("bkBase").textContent = c.base ? naira(c.base) : "-";
      var dr = document.getElementById("bkDiscountRow");
      dr.hidden = c.discount === 0;
      if (c.discount > 0) {
        document.getElementById("bkDiscount").textContent = "−" + naira(c.discount) + " (" + Math.round(c.rate * 100) + "% off)";
      }
      document.getElementById("bkTotal").textContent = c.nights ? naira(c.total) : "-";
    }

    bkIn.addEventListener("change", renderCalc);
    bkOut.addEventListener("change", renderCalc);
    renderCalc();

    function markInvalid(el, bad) {
      if (!el) return false;
      if (bad) el.setAttribute("aria-invalid", "true"); else el.removeAttribute("aria-invalid");
      return !bad;
    }

    bookingForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var c = calc();
      var phoneDigits = document.getElementById("bkPhone").value.replace(/[^\d]/g, "");
      var guests = bkGuests ? parseInt(bkGuests.value, 10) : 1;
      var ok = true;
      ok = markInvalid(document.getElementById("bkName"), !document.getElementById("bkName").value.trim()) && ok;
      ok = markInvalid(document.getElementById("bkPhone"), phoneDigits.length < 10 || phoneDigits.length > 14) && ok;
      ok = markInvalid(bkIn, !bkIn.value) && ok;
      ok = markInvalid(bkOut, c.nights <= 0) && ok;
      ok = markInvalid(bkGuests, !guests || guests > capacity) && ok;

      var err = document.getElementById("bkError");
      if (!ok) {
        err.hidden = false;
        var firstBad = bookingForm.querySelector('[aria-invalid="true"]');
        if (firstBad) firstBad.focus();
        return;
      }
      err.hidden = true;

      var ref = "HK-" + Math.floor(1000 + Math.random() * 9000);
      var name = document.getElementById("bkName").value.trim();
      var phone = document.getElementById("bkPhone").value.trim();

      document.getElementById("bkSuccessText").textContent =
        "Thanks " + name.split(" ")[0] + ", reference " + ref + ". We are holding " + aptName + " while we confirm your dates on WhatsApp (" + phone + ").";

      var rows = [
        ["Stay", aptName + " - " + aptLoc],
        ["Check-in", fmtDate(bkIn.value)],
        ["Check-out", fmtDate(bkOut.value)],
        ["Nights", c.nights + (c.nights === 1 ? " night" : " nights")],
        ["Guests", guests],
        ["Nightly total", naira(c.base)]
      ];
      if (c.discount > 0) rows.push(["Long-stay discount", "−" + naira(c.discount)]);
      rows.push(["Cleaning fee", naira(cleanFee)]);
      rows.push(["Total", naira(c.total)]);

      var recap = document.getElementById("bkRecap");
      recap.innerHTML = "";
      rows.forEach(function (row) {
        var div = document.createElement("div");
        var k = document.createElement("span"); k.textContent = row[0];
        var v = document.createElement("span"); v.textContent = row[1];
        div.append(k, v);
        recap.appendChild(div);
      });

      var msg =
        "Hello HavenKey! I want to book " + aptName + " (" + aptLoc + ").\n" +
        "Reference: " + ref + "\n" +
        "Check-in: " + fmtDate(bkIn.value) + "\nCheck-out: " + fmtDate(bkOut.value) + " (" + c.nights + (c.nights === 1 ? " night" : " nights") + ")\n" +
        "Guests: " + guests + "\n" +
        "Total: " + naira(c.total) + " (incl. " + naira(cleanFee) + " cleaning" + (c.discount ? ", after " + naira(c.discount) + " long-stay discount" : "") + ")\n" +
        "Name: " + name + "\nPhone: " + phone;
      document.getElementById("bkWaBtn").href = "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(msg);

      document.getElementById("bookingFormWrap").hidden = true;
      document.getElementById("bkSuccess").hidden = false;
      refreshIcons();
      document.getElementById("bkSuccess").scrollIntoView({ behavior: "smooth", block: "center" });
    });
  }

  refreshIcons();
})();
