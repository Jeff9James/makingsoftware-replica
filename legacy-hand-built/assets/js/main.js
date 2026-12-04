/* Making Software - local recreation, small interaction layer.
   Nothing here talks to a server: no forms are submitted, no analytics. */

(function () {
  "use strict";

  /* ---------------- table of contents: WORDS / PROGRESS ---------------- */
  var toggle = document.getElementById("tocToggle");
  var mode = "words";

  function paintToggle() {
    if (!toggle) return;
    toggle.querySelectorAll("[data-mode]").forEach(function (el) {
      var on = el.getAttribute("data-mode") === mode;
      el.classList.toggle("on", on);
      el.classList.toggle("off", !on);
    });

    document.querySelectorAll(".toc-row__val").forEach(function (el) {
      var v = el.getAttribute("data-" + mode);
      if (v) el.textContent = v;
    });
  }

  if (toggle) {
    toggle.addEventListener("click", function () {
      mode = mode === "words" ? "progress" : "words";
      paintToggle();
    });
    paintToggle();
  }

  /* ---------------- common questions ---------------- */
  /* Only the "Is this a physical book?" answer is the real copy from the live
     page. The site serves the other answers from its own content store, which
     this static copy cannot reach, so those panels say so instead of making
     up an answer in the author's voice. */
  var ANSWERS = {
    "Is this a physical book?": [
      "No, it's a digital book <em>for now</em>.",
      "Once it's fully ready, I'm going to do a print run but there's a ton of work involved in making a physical book and I want to do it properly.",
      "I want it to be like a <em>really fucking nice</em> coffee table style book. People who buy the advanced digital edition will get first dibs on pre-ordering any print editions, so if that's something you're interested in, make sure you get that one."
    ]
  };

  var items = Array.prototype.slice.call(document.querySelectorAll(".faq__item"));
  var titleEl = document.querySelector("[data-faq-title]");
  var answerEl = document.querySelector("[data-faq-answer]");
  var current = items.findIndex(function (b) {
    return b.getAttribute("aria-selected") === "true";
  });
  if (current < 0) current = 0;

  var navHtml =
    '<span class="faq__nav">' +
    '<span class="faq__arrow" role="button" tabindex="0" data-dir="-1" aria-label="Previous question">&#8593;</span>' +
    '<span class="faq__arrow" role="button" tabindex="0" data-dir="1" aria-label="Next question">&#8595;</span>' +
    "</span>";

  function render(i) {
    if (!items.length) return;
    current = (i + items.length) % items.length;

    items.forEach(function (btn, idx) {
      var on = idx === current;
      btn.setAttribute("aria-selected", on ? "true" : "false");
      var nav = btn.querySelector(".faq__nav");
      if (on && !nav) {
        btn.insertAdjacentHTML("beforeend", navHtml);
      } else if (!on && nav) {
        nav.remove();
      }
    });

    var q = items[current].getAttribute("data-q");
    if (titleEl) titleEl.textContent = q;

    if (answerEl) {
      var paras = ANSWERS[q];
      if (paras) {
        answerEl.innerHTML = paras
          .map(function (p) {
            return "<p>" + p + "</p>";
          })
          .join("");
      } else {
        answerEl.innerHTML =
          '<p class="mono" style="font-size:10px;letter-spacing:.06em;opacity:.55;text-align:left">' +
          "The live site loads this answer from its own content store; it is not in this static copy. " +
          "Only the physical book answer was captured verbatim.</p>";
      }
    }
  }

  items.forEach(function (btn, idx) {
    btn.addEventListener("click", function (e) {
      if (e.target.closest(".faq__arrow")) return;
      render(idx);
    });
    btn.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        render(idx);
      }
    });
  });

  document.addEventListener("click", function (e) {
    var arrow = e.target.closest(".faq__arrow");
    if (!arrow) return;
    e.stopPropagation();
    render(current + Number(arrow.getAttribute("data-dir")));
  });

  if (items.length) render(current);

  /* ---------------- mailing list: no network, no form ---------------- */
  document.querySelectorAll("[data-mailing]").forEach(function (link) {
    link.addEventListener("click", function (e) {
      e.preventDefault();
      var note = link.parentElement.querySelector("[data-mailing-note]");
      if (note) {
        note.hidden = false;
        setTimeout(function () {
          note.hidden = true;
        }, 4000);
      }
    });
  });
})();
