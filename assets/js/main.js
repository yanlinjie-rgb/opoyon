/* ==========================================================================
   OPOYON — interaction layer
   No dependencies. Progressive enhancement only.
   ========================================================================== */
(function () {
  "use strict";

  var docEl = document.documentElement;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Sticky header ---------- */
  var header = document.querySelector(".site-header");
  var lastY = 0;

  function onScroll() {
    var y = window.pageYOffset || docEl.scrollTop;
    if (header) {
      if (y > 24) header.classList.add("is-stuck");
      else header.classList.remove("is-stuck");
    }
    lastY = y;
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobile navigation ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.querySelector(".nav");

  function closeNav() {
    document.body.classList.remove("nav-open");
    if (toggle) toggle.setAttribute("aria-expanded", "false");
    document.body.style.overflow = "";
  }

  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.style.overflow = open ? "hidden" : "";
    });
  }

  if (nav) {
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a") && window.innerWidth <= 900) closeNav();
    });
  }

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeNav();
  });

  window.addEventListener("resize", function () {
    if (window.innerWidth > 900) closeNav();
  });

  /* ---------- Scroll reveal ---------- */
  var revealItems = [].slice.call(document.querySelectorAll(".reveal"));

  if (revealItems.length) {
    if (reduceMotion || !("IntersectionObserver" in window)) {
      revealItems.forEach(function (el) { el.classList.add("is-in"); });
    } else {
      var io = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-in");
              io.unobserve(entry.target);
            }
          });
        },
        { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
      );
      revealItems.forEach(function (el) { io.observe(el); });
    }
  }

  /* ---------- Number counters ---------- */
  var counters = [].slice.call(document.querySelectorAll("[data-count]"));

  function animateCount(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    var decimals = parseInt(el.getAttribute("data-decimals") || "0", 10);
    var duration = 1500;
    var start = null;

    function frame(now) {
      if (start === null) start = now;
      var p = Math.min((now - start) / duration, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = (target * eased).toFixed(decimals);
      if (p < 1) requestAnimationFrame(frame);
      else el.textContent = target.toFixed(decimals);
    }
    requestAnimationFrame(frame);
  }

  if (counters.length) {
    if (reduceMotion || !("IntersectionObserver" in window)) {
      counters.forEach(function (el) {
        el.textContent = parseFloat(el.getAttribute("data-count")).toFixed(
          parseInt(el.getAttribute("data-decimals") || "0", 10)
        );
      });
    } else {
      var co = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (entry.isIntersecting) {
              animateCount(entry.target);
              co.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.5 }
      );
      counters.forEach(function (el) { co.observe(el); });
    }
  }

  /* ---------- Current year ---------- */
  [].slice.call(document.querySelectorAll("[data-year]")).forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  /* ---------- RFQ form: light client-side guard + feedback ---------- */
  var forms = [].slice.call(document.querySelectorAll("form[data-rfq]"));

  forms.forEach(function (form) {
    form.addEventListener("submit", function (e) {
      var invalid = null;

      [].slice.call(form.querySelectorAll("[required]")).forEach(function (field) {
        var empty = !field.value || !String(field.value).trim();
        field.style.borderColor = empty ? "#d0503c" : "";
        if (empty && !invalid) invalid = field;
      });

      var email = form.querySelector('input[type="email"]');
      if (!invalid && email && email.value && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email.value)) {
        email.style.borderColor = "#d0503c";
        invalid = email;
      }

      if (invalid) {
        e.preventDefault();
        invalid.focus();
        return;
      }

      var btn = form.querySelector('button[type="submit"]');
      if (btn) {
        btn.disabled = true;
        btn.dataset.label = btn.textContent;
        btn.textContent = "Sending…";
      }
    });

    form.addEventListener("input", function (e) {
      if (e.target.matches("input, textarea, select")) e.target.style.borderColor = "";
    });
  });

  /* ---------- Copy-to-clipboard for contact details ---------- */
  [].slice.call(document.querySelectorAll("[data-copy]")).forEach(function (el) {
    el.addEventListener("click", function (e) {
      var value = el.getAttribute("data-copy");
      if (!navigator.clipboard) return;
      e.preventDefault();
      navigator.clipboard.writeText(value).then(function () {
        var original = el.getAttribute("data-copied-label") || null;
        var label = original || el.textContent;
        el.setAttribute("data-copied-label", label);
        el.textContent = "Copied — " + value;
        setTimeout(function () {
          el.textContent = label;
        }, 1600);
      });
    });
  });

  /* ---------- Product category tabs (products page) ---------- */
  var tabButtons = [].slice.call(document.querySelectorAll("[data-tab-target]"));
  if (tabButtons.length) {
    tabButtons.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var id = btn.getAttribute("data-tab-target");
        var target = document.getElementById(id);
        if (target) target.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" });
      });
    });
  }

  /* ---------- Prefill RFQ from a product page (?mpn=) ---------- */
  var parts = document.getElementById("parts");
  if (parts) {
    var mpn = new URLSearchParams(window.location.search).get("mpn");
    if (mpn) {
      var line = mpn + " — ";
      if (!parts.value.trim()) parts.value = line;
    }
  }

  })();
