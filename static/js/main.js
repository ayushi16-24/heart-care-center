// Smooth scroll for hero CTA anchor links
document.querySelectorAll('.hero a[href^="#"]').forEach(link => {
  link.addEventListener("click", e => {
    const target = document.querySelector(link.getAttribute("href"));
    if (!target) return;
    e.preventDefault();
    target.scrollIntoView({ behavior: "smooth", block: "start" });
  });
});

// Gallery category filter
document.querySelectorAll("[data-filter]").forEach(btn => {
  btn.addEventListener("click", () => {
    document.querySelectorAll("[data-filter]").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    const f = btn.dataset.filter;
    document.querySelectorAll(".gallery-item").forEach(item => {
      item.style.display = (f === "all" || item.dataset.category === f) ? "" : "none";
    });
  });
});

// Lightbox preview with Prev / Next & keyboard navigation
const lb = document.getElementById("lightbox");
if (lb && window.bootstrap) {
  const modal = bootstrap.Modal.getOrCreateInstance(lb);
  const lbImg = document.getElementById("lightboxImg");
  const lbCaption = document.getElementById("lightboxCaption");
  const lbCounter = document.getElementById("lightboxCounter");
  const lbPrev = document.getElementById("lightboxPrev");
  const lbNext = document.getElementById("lightboxNext");
  let activeItems = [];
  let currentIndex = 0;

  const getVisibleLinks = () =>
    Array.from(document.querySelectorAll("[data-lightbox]")).filter(a => {
      const item = a.closest(".gallery-item");
      return !item || item.style.display !== "none";
    });

  const renderSlide = idx => {
    if (!activeItems.length) return;
    currentIndex = (idx + activeItems.length) % activeItems.length;
    const link = activeItems[currentIndex];
    lbImg.src = link.href;
    lbImg.alt = link.dataset.caption || "";
    lbCaption.textContent = link.dataset.caption || "";
    if (lbCounter) lbCounter.textContent = `${currentIndex + 1} / ${activeItems.length}`;
    const showNav = activeItems.length > 1;
    if (lbPrev) lbPrev.style.display = showNav ? "" : "none";
    if (lbNext) lbNext.style.display = showNav ? "" : "none";
  };

  document.querySelectorAll("[data-lightbox]").forEach(a => {
    a.addEventListener("click", e => {
      e.preventDefault();
      activeItems = getVisibleLinks();
      const idx = activeItems.indexOf(a);
      renderSlide(idx >= 0 ? idx : 0);
      modal.show();
    });
  });

  if (lbPrev) lbPrev.addEventListener("click", () => renderSlide(currentIndex - 1));
  if (lbNext) lbNext.addEventListener("click", () => renderSlide(currentIndex + 1));

  document.addEventListener("keydown", e => {
    if (!lb.classList.contains("show")) return;
    if (e.key === "ArrowLeft") renderSlide(currentIndex - 1);
    if (e.key === "ArrowRight") renderSlide(currentIndex + 1);
  });
}

// Count-up for verified numeric statistics
const counters = document.querySelectorAll("[data-count]");
if ("IntersectionObserver" in window && counters.length) {
  const io = new IntersectionObserver(entries => entries.forEach(entry => {
    if (!entry.isIntersecting) return;
    const el = entry.target;
    const target = parseInt(el.dataset.count, 10);
    const start = performance.now();
    const tick = now => {
      const p = Math.min((now - start) / 1400, 1);
      el.textContent = Math.round(target * p);
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
    io.unobserve(el);
  }), { threshold: 0.5 });
  counters.forEach(el => io.observe(el));
}

// Scroll animations
if (window.AOS) AOS.init({ duration: 800, once: true, offset: 60 });

// Doctors slider
if (window.Swiper && document.querySelector(".doctors-swiper")) {
  new Swiper(".doctors-swiper", {
    slidesPerView: 1,
    spaceBetween: 24,
    pagination: { el: ".doctors-pagination", clickable: true },
    navigation: { nextEl: ".doctors-nav-next", prevEl: ".doctors-nav-prev" },
    breakpoints: { 768: { slidesPerView: 2 }, 992: { slidesPerView: 3 } },
  });
}
