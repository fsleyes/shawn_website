/* =============================================================
   Shawn Wang — interactions
   Vanilla JS, no dependencies.
   ============================================================= */
(function () {
  "use strict";

  /* ---------- current year in footer ---------- */
  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  /* ---------- sidebar ---------- */
  var side = document.querySelector(".side");
  var projects = document.getElementById("side-projects");
  var works = document.getElementById("side-works");
  var landing = document.getElementById("landing");   // only on the home page
  var phone = window.matchMedia("(max-width: 720px)");

  if (side) {
    var years = Array.prototype.slice.call(side.querySelectorAll(".year"));

    // one year open at a time (for browsers that don't yet honour <details name>)
    years.forEach(function (year) {
      year.addEventListener("toggle", function () {
        if (year.open) years.forEach(function (o) { if (o !== year) o.open = false; });
      });
    });

    // The section you're in is black and the other grey. Unfolding a word moves you into it;
    // with both folded again, it's back to the section of the page.
    var pageGroup = works.classList.contains("is-active") ? works : projects;
    var activate = function (group) {
      projects.classList.toggle("is-active", group === projects);
      works.classList.toggle("is-active", group === works);
    };
    [projects, works].forEach(function (group) {
      group.addEventListener("toggle", function () {
        var other = group === projects ? works : projects;
        // on a phone the two sit side by side, so opening one closes the other
        if (phone.matches && group.open) other.open = false;
        activate(group.open ? group : other.open ? other : pageGroup);
      });
    });

    // on a phone, inner pages start folded so the photos come first
    if (!landing && phone.matches) { projects.open = false; works.open = false; }

    // index.html#projects, #works or #2024 arrives with that branch open
    var openFromHash = function () {
      var hash = window.location.hash.slice(1);
      if (hash === "projects") projects.open = true;
      var year = /^\d{4}$/.test(hash) ? document.getElementById("year-" + hash) : null;
      if (year) year.open = true;
      if (hash === "works" || year) works.open = true;
    };
    openFromHash();
    window.addEventListener("hashchange", openFromHash);
  }

  /* ---------- home: hovering a shoot name shows its opening photo ---------- */
  var peek = document.getElementById("peek");
  if (side && landing && window.matchMedia("(hover: hover) and (pointer: fine)").matches) {
    var wanted = null;
    var show = function (link) {
      var src = link.getAttribute("data-peek");
      wanted = src;
      var img = new Image();
      img.onload = function () {           // swap only once it has arrived: no blank flash
        if (wanted !== src) return;
        peek.src = src;
        landing.classList.add("is-peeking");
      };
      img.src = src;
    };
    var hide = function () {
      wanted = null;
      landing.classList.remove("is-peeking");
    };
    Array.prototype.forEach.call(side.querySelectorAll("[data-peek]"), function (link) {
      link.addEventListener("mouseenter", function () { show(link); });
      link.addEventListener("focus", function () {
        if (link.matches(":focus-visible")) show(link);
      });
    });
    works.addEventListener("mouseleave", hide);
    works.addEventListener("focusout", function (e) {
      if (!works.contains(e.relatedTarget)) hide();
    });
    Array.prototype.forEach.call(works.querySelectorAll("summary"), function (summary) {
      summary.addEventListener("click", hide);
    });
    window.addEventListener("pageshow", hide);   // coming back with the Back button
  }

  /* ---------- lightbox ---------- */
  // photos on shoot pages (.shot), zine photos (.plate) on project pages
  var shots = Array.prototype.slice.call(document.querySelectorAll(".shot, .plate"));
  var lightbox = document.getElementById("lightbox");
  var lbImg = document.getElementById("lb-img");
  var lbCount = document.getElementById("lb-count");
  var btnClose = document.getElementById("lb-close");
  var btnPrev = document.getElementById("lb-prev");
  var btnNext = document.getElementById("lb-next");

  if (!lightbox || shots.length === 0) return;

  // Build a list of {src, alt}, one per photo, in page order.
  var slides = shots.map(function (fig) {
    var img = fig.querySelector("img");
    return {
      src: fig.getAttribute("data-full"),
      alt: img ? img.getAttribute("alt") : ""
    };
  });

  var current = 0;
  var lastFocused = null;

  function preload(i) {
    if (i < 0 || i >= slides.length) return;
    var im = new Image();
    im.src = slides[i].src;
  }

  function render() {
    var slide = slides[current];
    lbImg.src = slide.src;
    lbImg.alt = slide.alt;
    lbCount.textContent =
      String(current + 1).padStart(2, "0") + " / " + String(slides.length).padStart(2, "0");
    // restart the entrance animation
    lbImg.style.animation = "none";
    // force reflow so the animation can replay
    void lbImg.offsetWidth;
    lbImg.style.animation = "";
    preload(current + 1);
    preload(current - 1);
  }

  function open(index) {
    current = index;
    lastFocused = document.activeElement;
    lightbox.hidden = false;
    // next frame → add class for the opacity transition
    requestAnimationFrame(function () {
      lightbox.classList.add("is-open");
    });
    document.body.style.overflow = "hidden";
    render();
    btnClose.focus();
  }

  function close() {
    lightbox.classList.remove("is-open");
    document.body.style.overflow = "";
    window.setTimeout(function () {
      lightbox.hidden = true;
      lbImg.src = "";
    }, 380);
    if (lastFocused && typeof lastFocused.focus === "function") lastFocused.focus();
  }

  function next() { current = (current + 1) % slides.length; render(); }
  function prev() { current = (current - 1 + slides.length) % slides.length; render(); }

  shots.forEach(function (fig, i) {
    fig.addEventListener("click", function (e) {
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;   // let "open in new tab" work
      e.preventDefault();   // each photo is a real link to the image, for no-JS visitors
      open(i);
    });
  });

  btnClose.addEventListener("click", close);
  btnNext.addEventListener("click", next);
  btnPrev.addEventListener("click", prev);

  // Click on the backdrop (but not the image or buttons) closes.
  lightbox.addEventListener("click", function (e) {
    if (e.target === lightbox || e.target.classList.contains("lightbox__stage")) close();
  });

  // Keyboard controls
  document.addEventListener("keydown", function (e) {
    if (lightbox.hidden) return;
    if (e.key === "Escape") close();
    else if (e.key === "ArrowRight") next();
    else if (e.key === "ArrowLeft") prev();
  });

  // Basic swipe support on touch devices
  var touchX = null;
  lightbox.addEventListener("touchstart", function (e) {
    touchX = e.changedTouches[0].clientX;
  }, { passive: true });
  lightbox.addEventListener("touchend", function (e) {
    if (touchX === null) return;
    var dx = e.changedTouches[0].clientX - touchX;
    if (Math.abs(dx) > 50) { dx < 0 ? next() : prev(); }
    touchX = null;
  }, { passive: true });
})();
