/* OPOYON — BOM upload field
   Progressive enhancement: if /api/upload is unavailable the field
   quietly falls back to the paste-a-link input that already exists. */
(function () {
  "use strict";

  var MAX_BYTES = 10 * 1024 * 1024;
  var ALLOWED = ["xls", "xlsx", "csv", "pdf", "png", "jpg", "jpeg"];

  function init() {
    var root = document.querySelector("[data-bom-upload]");
    if (!root) return;

    var input = root.querySelector("[data-bom-file]");
    var zone = root.querySelector("[data-bom-zone]");
    var status = root.querySelector("[data-bom-status]");
    var bar = root.querySelector("[data-bom-bar]");
    var fill = root.querySelector("[data-bom-fill]");
    var linkField = document.getElementById("link");
    if (!input || !zone || !linkField) return;

    function say(msg, tone) {
      if (!status) return;
      status.textContent = msg;
      status.hidden = !msg;
      status.setAttribute("data-tone", tone || "muted");
    }

    function reset() {
      if (bar) bar.hidden = true;
      if (fill) fill.style.width = "0%";
      zone.hidden = false;
    }

    function tooBig(size) {
      return size > MAX_BYTES;
    }

    function badType(name) {
      var ext = (name.split(".").pop() || "").toLowerCase();
      return ALLOWED.indexOf(ext) === -1;
    }

    function upload(file) {
      if (badType(file.name)) {
        say("That file type is not accepted — use xls, xlsx, csv, pdf or an image.", "error");
        return;
      }
      if (tooBig(file.size)) {
        say("That file is over 10 MB. Compress it, or share a link instead.", "error");
        return;
      }

      zone.hidden = true;
      if (bar) bar.hidden = false;
      say("Uploading " + file.name + "…", "muted");

      var form = new FormData();
      form.append("file", file);

      var xhr = new XMLHttpRequest();
      xhr.open("POST", "/api/upload", true);
      xhr.responseType = "json";

      xhr.upload.onprogress = function (e) {
        if (e.lengthComputable && fill) {
          fill.style.width = Math.round((e.loaded / e.total) * 100) + "%";
        }
      };

      xhr.onload = function () {
        var res = xhr.response || {};
        if (xhr.status === 200 && res.ok && res.url) {
          linkField.value = res.url;
          if (bar) bar.hidden = true;
          say("Attached: " + res.name + " — we will open it with your enquiry.", "ok");
          return;
        }
        reset();
        if (xhr.status === 503 || xhr.status === 404) {
          say("Upload is not switched on yet — paste a link below and it works exactly the same.", "muted");
        } else if (res && res.error === "too_large") {
          say("That file is over 10 MB. Compress it, or share a link instead.", "error");
        } else {
          say("Upload failed. Paste a link below, or email the file to sylvan@opoyon-tech.com.", "error");
        }
      };

      xhr.onerror = function () {
        reset();
        say("Upload failed — check your connection, or paste a link below.", "error");
      };

      xhr.send(form);
    }

    zone.addEventListener("click", function () {
      input.click();
    });

    zone.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        input.click();
      }
    });

    input.addEventListener("change", function () {
      if (input.files && input.files[0]) upload(input.files[0]);
    });

    ["dragenter", "dragover"].forEach(function (evt) {
      zone.addEventListener(evt, function (e) {
        e.preventDefault();
        zone.classList.add("is-over");
      });
    });

    ["dragleave", "drop"].forEach(function (evt) {
      zone.addEventListener(evt, function (e) {
        e.preventDefault();
        zone.classList.remove("is-over");
      });
    });

    zone.addEventListener("drop", function (e) {
      var dt = e.dataTransfer;
      if (dt && dt.files && dt.files[0]) upload(dt.files[0]);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
