// Mobile menu
document.addEventListener("DOMContentLoaded", function () {
  const menuToggle = document.getElementById("menuToggle");
  const closeMenuBtn = document.getElementById("closeMenuBtn");
  const mobileMenu = document.getElementById("mobileMenu");

  if (menuToggle && mobileMenu) {
    menuToggle.addEventListener("click", function () {
      mobileMenu.classList.add("open");
      document.body.style.overflow = "hidden";
    });
  }

  if (closeMenuBtn && mobileMenu) {
    closeMenuBtn.addEventListener("click", function () {
      mobileMenu.classList.remove("open");
      document.body.style.overflow = "";
    });
  }

  if (mobileMenu) {
    mobileMenu.addEventListener("click", function (e) {
      if (e.target === mobileMenu) {
        mobileMenu.classList.remove("open");
        document.body.style.overflow = "";
      }
    });
  }

  // Cookie modal
  const cookieModal = document.getElementById("cookieModal");
  const acceptBtn = document.getElementById("acceptCookies");
  const declineBtn = document.getElementById("declineCookies");

  if (!localStorage.getItem("cookieConsent")) {
    setTimeout(() => cookieModal.classList.add("show"), 500);
  }

  if (acceptBtn)
    acceptBtn.addEventListener("click", () => {
      localStorage.setItem("cookieConsent", "accepted");
      cookieModal.classList.remove("show");
    });
  if (declineBtn)
    declineBtn.addEventListener("click", () => {
      localStorage.setItem("cookieConsent", "declined");
      cookieModal.classList.remove("show");
    });

  // Accessibility mode
  const htmlEl = document.documentElement;
  const controls = document.getElementById("accessibilityControls");
  const toggleTexts = document.querySelectorAll(".accessibility-toggle-text");

  function updateAccessibilityUI() {
    const isOn = htmlEl.classList.contains("accessibility-mode");
    toggleTexts.forEach(function (el) {
      el.textContent = isOn ? "Обычная версия" : "Версия для слабовидящих";
    });
    if (controls) {
      controls.style.display = isOn ? "block" : "none";
    }
  }

  function setFontSize(size) {
    var sizePx = 20;
    if (size === "small") sizePx = 18;
    else if (size === "normal") sizePx = 20;
    else if (size === "large") sizePx = 24;
    htmlEl.style.setProperty("--a11y-font-size", sizePx + "px");
    localStorage.setItem("accessibilityFontSize", size);
  }

  var stored = localStorage.getItem("accessibilityMode");
  if (stored === "on") {
    htmlEl.classList.add("accessibility-mode");
  }

  var storedSize = localStorage.getItem("accessibilityFontSize");
  if (storedSize) {
    setFontSize(storedSize);
  }

  updateAccessibilityUI();

  // Quotes slider
  document.querySelectorAll(".quotes-slider").forEach(function (slider) {
    var section = slider.closest(".quotes-section");
    var track = slider.querySelector(".quotes-track");
    var slides = slider.querySelectorAll(".quotes-slide");
    var prevBtn = section ? section.querySelector(".quotes-btn-prev") : slider.querySelector(".quotes-btn-prev");
    var nextBtn = section ? section.querySelector(".quotes-btn-next") : slider.querySelector(".quotes-btn-next");
    var dots = slider.querySelectorAll(".quotes-dot");
    if (!track || slides.length < 2) return;
    var current = 0;
    var total = slides.length;
    var auto;
    function update() {
      track.style.transform = "translateX(-" + current * 100 + "%)";
      dots.forEach(function (d, i) {
        d.classList.toggle("active", i === current);
      });
    }
    function next() {
      current = (current + 1) % total;
      update();
    }
    function prev() {
      current = (current - 1 + total) % total;
      update();
    }
    function startAuto() {
      clearInterval(auto);
      auto = setInterval(next, 6000);
    }
    if (prevBtn) prevBtn.addEventListener("click", prev);
    if (nextBtn) nextBtn.addEventListener("click", next);
    dots.forEach(function (d, i) {
      d.addEventListener("click", function () {
        current = i;
        update();
      });
    });
    slider.addEventListener("mouseenter", function () {
      clearInterval(auto);
    });
    slider.addEventListener("mouseleave", startAuto);
    startAuto();
  });

  // Mobile menu submenu toggles
  document.querySelectorAll(".nav-mobile-toggle").forEach(function (t) {
    t.addEventListener("click", function (e) {
      e.preventDefault();
      e.stopPropagation();
      var item = t.closest(".nav-mobile-item");
      if (!item) return;
      var sub = item.querySelector(".nav-mobile-sub");
      if (!sub) return;
      sub.classList.toggle("open");
      t.classList.toggle("rotated");
    });
  });

  // Count-up animation for statistics
  function animateCountUp(el) {
    var raw = (el.getAttribute("data-count") || "").trim();
    var match = raw.match(/^(\D*?)([\d][\d\s]*(?:[.,]\d+)?)$/);
    if (!match) return;
    var prefix = match[1] || "";
    var numStr = match[2];
    var decimalSep = "";
    var decimal = "";
    var m2 = numStr.match(/^[\d\s]*([.,]\d+)$/);
    var baseStr = numStr;
    if (m2) {
      decimalSep = numStr.indexOf(",") !== -1 ? "," : ".";
      decimal = m2[1].replace(",", "").replace(".", "");
      baseStr = numStr.slice(0, -m2[1].length);
    }
    var target = parseInt(baseStr.replace(/\s/g, ""), 10);
    if (isNaN(target)) return;
    var duration = 1500;
    var start = null;
    function fmt(n) {
      var s = String(n).replace(/\B(?=(\d{3})+(?!\d))/g, " ");
      return prefix + s + (decimal ? decimalSep + decimal : "");
    }
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / duration, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(Math.round(target * eased));
      if (p < 1) requestAnimationFrame(step);
      else el.textContent = fmt(target);
    }
    requestAnimationFrame(step);
  }

  var statNumbers = document.querySelectorAll(".stat-number");
  if ("IntersectionObserver" in window && statNumbers.length) {
    var statObserver = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            animateCountUp(entry.target);
            statObserver.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.3 }
    );
    statNumbers.forEach(function (el) {
      statObserver.observe(el);
    });
  } else {
    statNumbers.forEach(function (el) {
      el.textContent = el.getAttribute("data-count");
    });
  }

  document.addEventListener("click", function (e) {    var btn = e.target.closest("[data-accessibility-toggle]");
    if (btn) {
      e.preventDefault();
      htmlEl.classList.toggle("accessibility-mode");
      if (htmlEl.classList.contains("accessibility-mode")) {
        storedSize = localStorage.getItem("accessibilityFontSize");
        if (storedSize) setFontSize(storedSize);
      } else {
        htmlEl.style.removeProperty("--a11y-font-size");
        localStorage.removeItem("accessibilityFontSize");
      }
      localStorage.setItem(
        "accessibilityMode",
        htmlEl.classList.contains("accessibility-mode") ? "on" : "off"
      );
      updateAccessibilityUI();
    }

    var fontSizeBtn = e.target.closest("[data-font-size]");
    if (fontSizeBtn && htmlEl.classList.contains("accessibility-mode")) {
      e.preventDefault();
      setFontSize(fontSizeBtn.getAttribute("data-font-size"));
    }
  });
});
