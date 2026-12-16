(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* mobile nav */
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('.main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const isOpen = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(isOpen));
      toggle.setAttribute('aria-label', isOpen ? 'Close navigation' : 'Open navigation');
      toggle.textContent = isOpen ? '×' : '☰';
    });
    nav.querySelectorAll('a').forEach((link) => link.addEventListener('click', () => {
      nav.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
      toggle.textContent = '☰';
    }));
  }

  /* terminal: type the commands one by one, reveal each output after its command */
  const body = document.querySelector('.term-body');
  if (body && !reduce) {
    const rows = Array.from(body.children);
    const steps = [];
    rows.forEach((row) => {
      if (row.classList.contains('cmd')) {
        const t = row.querySelector('.term-type');
        steps.push({ row, type: t, text: t.textContent });
        t.textContent = '';
        row.classList.add('term-hidden');
      } else {
        steps.push({ row });
        row.classList.add('term-hidden');
      }
    });
    const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
    (async () => {
      await sleep(350);
      for (const step of steps) {
        step.row.classList.remove('term-hidden');
        if (step.type) {
          for (const ch of step.text) { step.type.textContent += ch; await sleep(38); }
          await sleep(220);
        } else {
          await sleep(260);
        }
      }
    })();
  }

  /* gentle scroll reveal */
  if (!reduce && 'IntersectionObserver' in window) {
    const targets = document.querySelectorAll(
      '.project-card, .proof-grid > div, .experience-row, .timeline-item, .leader-card, .skill-group, .more-card, .section-heading, .about-strip-inner, .outcome-box'
    );
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -30px 0px' });
    targets.forEach((el, i) => {
      el.classList.add('reveal');
      el.style.transitionDelay = `${(i % 3) * 70}ms`;
      io.observe(el);
    });
  }
})();
