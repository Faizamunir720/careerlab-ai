/**
 * CAREERLAB — reusable scroll-reveal system
 * IntersectionObserver + CSS .is-visible (one-shot).
 * Markup: data-reveal  |  data-reveal-delay="150"
 */
(function () {
  "use strict";

  var REDUCE = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function revealAll() {
    document.querySelectorAll("[data-reveal]").forEach(function (el) {
      el.classList.add("is-visible");
    });
  }

  function initReveal() {
    var nodes = document.querySelectorAll("[data-reveal]");
    if (!nodes.length) return;

    if (REDUCE || !("IntersectionObserver" in window)) {
      revealAll();
      return;
    }

    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          var el = entry.target;
          var delay = parseInt(el.getAttribute("data-reveal-delay") || "0", 10);
          if (delay > 0) {
            window.setTimeout(function () {
              el.classList.add("is-visible");
            }, delay);
          } else {
            el.classList.add("is-visible");
          }
          io.unobserve(el);
        });
      },
      { threshold: 0.15, rootMargin: "-10% 0px" }
    );

    nodes.forEach(function (el) {
      io.observe(el);
    });
  }

  function initNavScroll() {
    var nav = document.getElementById("clNav");
    if (!nav) return;
    var onScroll = function () {
      if (window.scrollY > 80) nav.classList.add("is-scrolled");
      else nav.classList.remove("is-scrolled");
    };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  function init() {
    initReveal();
    initNavScroll();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
