/**
 * Editorial Case Study Scrollspy & Interactive Features
 * - Smooth section tracking with active TOC indicator
 * - Video viewport playback control
 */

document.addEventListener('DOMContentLoaded', () => {
  // 1. Table of Contents Scrollspy
  const tocLinks = document.querySelectorAll('.cs-toc-link');
  const sections = document.querySelectorAll('.cs-section[id]');

  if (tocLinks.length && sections.length && window.IntersectionObserver) {
    const observerOptions = {
      root: null,
      rootMargin: '-15% 0px -70% 0px', // Trigger when section is near top of reading viewport
      threshold: 0
    };

    let activeId = null;

    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          activeId = entry.target.id;
          updateActiveLink(activeId);
        }
      });
    }, observerOptions);

    sections.forEach((section) => observer.observe(section));

    // Keep first section active at page top
    window.addEventListener('scroll', () => {
      if (window.scrollY < 200 && sections.length) {
        updateActiveLink(sections[0].id);
      }
    }, { passive: true });

    function updateActiveLink(id) {
      if (!id) return;
      const sidebar = document.querySelector('.cs-toc-sidebar');
      tocLinks.forEach((link) => {
        const href = link.getAttribute('href');
        if (href === `#${id}`) {
          link.classList.add('is-active');
          if (sidebar && window.matchMedia('(max-width: 767px)').matches) {
            const targetLeft = link.offsetLeft - sidebar.clientWidth / 2 + link.clientWidth / 2;
            sidebar.scrollTo({ left: Math.max(0, targetLeft), behavior: 'smooth' });
          }
        } else {
          link.classList.remove('is-active');
        }
      });
    }

    // Smooth click handler
    tocLinks.forEach((link) => {
      link.addEventListener('click', (e) => {
        const href = link.getAttribute('href');
        if (href && href.startsWith('#')) {
          e.preventDefault();
          const target = document.querySelector(href);
          if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            updateActiveLink(href.substring(1));
          }
        }
      });
    });
  }

  // 2. Video Viewport Playback Optimization
  const videos = document.querySelectorAll('.cs-media-card video');
  if (videos.length && window.IntersectionObserver) {
    const videoObserver = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        const video = entry.target;
        if (entry.isIntersecting) {
          video.play().catch(() => {});
        } else {
          video.pause();
        }
      });
    }, { threshold: 0.1 });

    videos.forEach((v) => videoObserver.observe(v));
  }

  // 3. Global Light / Studio Dark Theme Toggle
  const themeBtn = document.querySelector('.cs-theme-icon-btn');
  if (themeBtn) {
    const sunSvg = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="M4.93 4.93l1.41 1.41"/><path d="M17.66 17.66l1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="M6.34 17.66l-1.41 1.41"/><path d="M19.07 4.93l-1.41 1.41"/></svg>';
    const moonSvg = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>';

    function syncThemeIcon() {
      const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
      themeBtn.innerHTML = isDark ? sunSvg : moonSvg;
      themeBtn.setAttribute('aria-label', isDark ? 'Switch to Editorial Light theme' : 'Switch to Studio Dark theme');
      themeBtn.setAttribute('title', isDark ? 'Switch to Light Mode' : 'Switch to Studio Dark Mode');
    }

    syncThemeIcon();

    themeBtn.addEventListener('click', () => {
      const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
      if (isDark) {
        document.documentElement.removeAttribute('data-theme');
        localStorage.setItem('portfolio-theme', 'light');
      } else {
        document.documentElement.setAttribute('data-theme', 'dark');
        localStorage.setItem('portfolio-theme', 'dark');
      }
      syncThemeIcon();
    });
  }

  // 4. Floating Back-to-Top Button (appears after two screens of scroll)
  const backTopBtn = document.createElement('button');
  backTopBtn.type = 'button';
  backTopBtn.className = 'cs-back-to-top';
  backTopBtn.setAttribute('aria-label', 'Back to top');
  backTopBtn.setAttribute('title', 'Back to top');
  backTopBtn.innerHTML = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="12" y1="19" x2="12" y2="5"></line><polyline points="5 12 12 5 19 12"></polyline></svg>';
  document.body.appendChild(backTopBtn);

  function toggleBackToTop() {
    if (window.scrollY > window.innerHeight * 1.8) {
      backTopBtn.classList.add('is-visible');
    } else {
      backTopBtn.classList.remove('is-visible');
    }
  }

  window.addEventListener('scroll', toggleBackToTop, { passive: true });
  toggleBackToTop();

  backTopBtn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
});

