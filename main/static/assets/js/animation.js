/* ============================================================
   ANIMATION.JS — GSAP entry animations
   Only runs if GSAP is loaded; safe on all pages.
   ============================================================ */

(function () {
  if (typeof gsap === 'undefined') return;

  /* ── Navbar slide in ── */
  gsap.from('#navbar', {
    y: -60,
    opacity: 0,
    duration: 0.7,
    ease: 'power2.out'
  });

  /* ── Hero content (home page) ── */
  const heroContent = document.querySelector('.hero-content');
  if (heroContent) {
    gsap.from('.hero-eyebrow', { y: 20, opacity: 0, duration: 0.6, delay: 0.2 });
    gsap.from('.hero h1',      { y: 28, opacity: 0, duration: 0.7, delay: 0.35 });
    gsap.from('.hero-sub',     { y: 20, opacity: 0, duration: 0.6, delay: 0.50 });
    gsap.from('.hero-actions', { y: 18, opacity: 0, duration: 0.6, delay: 0.65 });
    gsap.from('.hero-stats',   { y: 16, opacity: 0, duration: 0.6, delay: 0.80 });
  }

  /* ── Page hero (inner pages) ── */
  const pageHero = document.querySelector('.page-hero .container');
  if (pageHero) {
    gsap.from('.page-hero .tag', { y: 16, opacity: 0, duration: 0.5, delay: 0.1 });
    gsap.from('.page-hero h1',   { y: 24, opacity: 0, duration: 0.6, delay: 0.25 });
    gsap.from('.page-hero p',    { y: 16, opacity: 0, duration: 0.5, delay: 0.40 });
  }

})();
