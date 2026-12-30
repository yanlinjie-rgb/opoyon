/* OPOYON — KRN product-line pages: linked parametric filter.
 *
 * Works on the static table that is already in the HTML (no API, no fetch).
 * Every column except "Part number" and "Datasheet" becomes a facet:
 *   - <= 7 distinct values or mostly text  -> checkbox list with counts
 *   - >= 8 distinct values and mostly numeric -> Min / Max range
 * Facets are linked: after a filter changes, the counts of every other facet
 * are recalculated from the rows that still match, and zero-count options
 * are disabled. Combines with the free-text search box.
 */
(function () {
  "use strict";
  var table = document.querySelector("table.data.krn");
  if (!table || !table.tBodies.length || !table.tHead || !table.tHead.rows.length) return;
  var rows = Array.prototype.slice.call(table.tBodies[0].rows);
  var heads = Array.prototype.slice.call(table.tHead.rows[0].cells);
  var search = document.getElementById("krnFilter");
  var countEl = document.getElementById("kfCount");
  var clearBtn = document.getElementById("kfClear");
  var wrap = document.getElementById("kfFacets");
  if (!wrap || !rows.length || heads.length < 3) return;

  var N = rows.length;

  function cellText(el) { return (el.textContent || "").replace(/\s+/g, " ").trim(); }
  function numOf(v) {
    v = String(v).replace(/,/g, "").trim();
    if (!v || v === "\u2014" || v === "-") return null;
    var m = v.match(/^[^0-9-]*(-?\d+(?:\.\d+)?)/);
    return m ? parseFloat(m[1]) : null;
  }
  /* strict "number + optional unit" test: keeps SOT23-5 / DFN1X1-4 as text */
  var NUMERIC_RE = /^[\u00b1\u2264\u2265<>]?\s*-?\d+(?:\.\d+)?\s*[A-Za-z\u00b5\u03bc%\u00b0\u2126\/.]*$/;
  function makeEl(tag, cls, text) {
    var d = document.createElement(tag);
    if (cls) d.className = cls;
    if (text != null) d.textContent = text;
    return d;
  }

  /* ---- 1. read every column once ---- */
  var facets = [];
  for (var c = 1; c < heads.length - 1; c++) {           // skip part number + datasheet
    if (heads[c].hasAttribute("data-nofacet")) continue; // free-text column: search only
    var vals = new Array(N), nums = new Array(N), counts = {}, nonEmpty = 0, numOk = 0;
    for (var r = 0; r < N; r++) {
      var td = rows[r].cells[c];
      var v = td ? cellText(td) : "";
      if (v === "\u2014") v = "";
      vals[r] = v;
      var n = numOf(v);
      nums[r] = n;
      if (v) {
        counts[v] = (counts[v] || 0) + 1;
        nonEmpty++;
        if (NUMERIC_RE.test(v)) numOk++;
      }
    }
    var keys = Object.keys(counts);
    if (keys.length < 2) continue;                     // single-value column: nothing to filter
    facets.push({
      name: cellText(heads[c]), vals: vals, nums: nums, keys: keys, total: counts,
      numeric: keys.length >= 8 && nonEmpty > 0 && numOk / nonEmpty >= 0.8,
      sel: {}, min: null, max: null, list: [], picked: null
    });
  }
  /* ---- 2. build the facet controls ---- */
  facets.forEach(function (f) {
    var box = makeEl("details", "kf-facet");
    var sum = makeEl("summary");
    sum.appendChild(makeEl("span", "kf-name", f.name));
    f.picked = makeEl("span", "kf-picked", "Any");
    sum.appendChild(f.picked);
    box.appendChild(sum);
    var body = makeEl("div", "kf-opts");

    if (f.numeric) {
      var range = makeEl("div", "kf-range");
      var minIn = document.createElement("input");
      var maxIn = document.createElement("input");
      minIn.type = maxIn.type = "number";
      minIn.step = maxIn.step = "any";
      minIn.placeholder = "Min";
      maxIn.placeholder = "Max";
      minIn.setAttribute("aria-label", f.name + " minimum");
      maxIn.setAttribute("aria-label", f.name + " maximum");
      minIn.addEventListener("input", function () {
        f.min = minIn.value === "" ? null : parseFloat(minIn.value);
        apply();
      });
      maxIn.addEventListener("input", function () {
        f.max = maxIn.value === "" ? null : parseFloat(maxIn.value);
        apply();
      });
      f.minIn = minIn; f.maxIn = maxIn;
      range.appendChild(minIn); range.appendChild(maxIn);
      body.appendChild(range);
    } else {
      var sorted = f.keys.slice().sort(function (a, b) {
        var la = a.toLowerCase(), lb = b.toLowerCase();
        return la < lb ? -1 : la > lb ? 1 : 0;
      });
      sorted.forEach(function (key, i) {
        var lab = makeEl("label", "kf-opt");
        var cb = document.createElement("input");
        cb.type = "checkbox";
        cb.value = key;
        cb.addEventListener("change", function () {
          if (cb.checked) f.sel[key] = true; else delete f.sel[key];
          apply();
        });
        var em = makeEl("em", "", String(f.total[key] || 0));
        lab.appendChild(cb);
        lab.appendChild(makeEl("span", "kf-val", key));
        lab.appendChild(em);
        if (i >= 8) { lab.style.display = "none"; lab.setAttribute("data-more", "1"); }
        body.appendChild(lab);
        f.list.push({ key: key, label: lab, cb: cb, em: em });
      });
      if (sorted.length > 8) {
        var more = makeEl("button", "kf-more", "Show all " + sorted.length);
        more.type = "button";
        more.addEventListener("click", function () {
          var collapsed = false;
          f.list.forEach(function (o) {
            if (o.label.getAttribute("data-more")) {
              o.label.style.display = o.label.style.display === "none" ? "" : "none";
              collapsed = o.label.style.display === "none";
            }
          });
          more.textContent = collapsed ? "Show all " + sorted.length : "Show fewer";
        });
        body.appendChild(more);
      }
    }
    box.appendChild(body);
    wrap.appendChild(box);
  });

  /* ---- 3. filtering ---- */
  function hasSel(f) { for (var k in f.sel) return true; return false; }

  function mask(skip) {
    var q = search ? search.value.trim().toLowerCase() : "";
    var out = new Array(N);
    for (var r = 0; r < N; r++) {
      var ok = !q || rows[r].textContent.toLowerCase().indexOf(q) > -1;
      if (ok) {
        for (var fi = 0; fi < facets.length; fi++) {
          if (fi === skip) continue;
          var f = facets[fi];
          if (f.numeric) {
            if (f.min !== null || f.max !== null) {
              var n = f.nums[r];
              if (n === null || (f.min !== null && n < f.min) || (f.max !== null && n > f.max)) { ok = false; break; }
            }
          } else if (hasSel(f) && !f.sel[f.vals[r]]) { ok = false; break; }
        }
      }
      out[r] = ok;
    }
    return out;
  }

  function run() {
    var show = mask(-1), shown = 0;
    for (var r = 0; r < N; r++) {
      rows[r].style.display = show[r] ? "" : "none";
      if (show[r]) shown++;
    }
    var active = !!(search && search.value.trim() !== "");
    facets.forEach(function (f, fi) {
      if (f.numeric) {
        if (f.min !== null || f.max !== null) active = true;
        if (f.min === null && f.max === null) f.picked.textContent = "Any";
        else if (f.min !== null && f.max !== null) f.picked.textContent = f.min + "\u2013" + f.max;
        else f.picked.textContent = (f.min !== null ? "\u2265 " : "\u2264 ") + (f.min !== null ? f.min : f.max);
        return;
      }
      var picked = Object.keys(f.sel);
      if (picked.length) active = true;
      f.picked.textContent = picked.length === 0 ? "Any"
        : (picked.length === 1 ? picked[0] : picked.length + " selected");
      /* counts are recalculated from the rows that pass every OTHER filter */
      var counts = {}, m = mask(fi);
      for (var i = 0; i < N; i++) if (m[i]) counts[f.vals[i]] = (counts[f.vals[i]] || 0) + 1;
      f.list.forEach(function (o) {
        var cnt = counts[o.key] || 0;
        var on = !!f.sel[o.key];
        o.em.textContent = cnt;
        o.cb.disabled = cnt === 0 && !on;
        if (cnt === 0 && !on) o.label.classList.add("is-off");
        else o.label.classList.remove("is-off");
      });
    });
    if (countEl) {
      countEl.textContent = shown === N
        ? N.toLocaleString() + " parts"
        : shown.toLocaleString() + " of " + N.toLocaleString() + " parts";
    }
    if (clearBtn) clearBtn.hidden = !active;
  }

  var raf = 0;
  function apply() {
    if (raf) return;
    raf = requestAnimationFrame(function () { raf = 0; run(); });
  }

  if (search) search.addEventListener("input", apply);
  if (clearBtn) clearBtn.addEventListener("click", function () {
    if (search) search.value = "";
    facets.forEach(function (f) {
      f.sel = {};
      if (f.numeric) { f.min = null; f.max = null; f.minIn.value = ""; f.maxIn.value = ""; }
      else f.list.forEach(function (o) { o.cb.checked = false; });
    });
    apply();
  });

  apply();
})();
