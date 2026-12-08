/* =========================================================
   墨屿 MOYU — interactions
   Theme engine · ambient canvas · filters · reading UI
   ========================================================= */
(function () {
  'use strict';

  const root = document.documentElement;
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = window.matchMedia('(pointer: fine)').matches;
  const themeMeta = document.querySelector('meta[name="theme-color"]');
  const themeColors = { tech: '#05070d', ink: '#f1eadb', pure: '#f7f6f3' };
  const themeButtons = Array.from(document.querySelectorAll('[data-set-theme]'));

  /* ---------- Theme ---------- */
  function applyTheme(name, persist) {
    if (!themeColors[name]) name = 'tech';
    root.dataset.theme = name;
    if (themeMeta) themeMeta.setAttribute('content', themeColors[name]);
    themeButtons.forEach(function (button) {
      button.setAttribute('aria-pressed', String(button.dataset.setTheme === name));
    });
    if (persist) {
      try { localStorage.setItem('moyu-theme', name); } catch (e) { /* storage may be blocked */ }
    }
    window.dispatchEvent(new CustomEvent('moyuthemechange', { detail: { theme: name } }));
  }

  themeButtons.forEach(function (button) {
    button.addEventListener('click', function () {
      applyTheme(button.dataset.setTheme, true);
      if (window.innerWidth < 760) {
        const label = button.querySelector('.theme-label');
        if (label) showToast('已切换至「' + label.textContent + '」主题');
      }
    });
  });
  applyTheme(root.dataset.theme || 'tech', false);

  /* ---------- Mobile navigation ---------- */
  const menuButton = document.querySelector('.menu-btn');
  const siteNav = document.getElementById('site-nav');

  function closeMenu() {
    document.body.classList.remove('menu-open');
    if (menuButton) {
      menuButton.setAttribute('aria-expanded', 'false');
      menuButton.setAttribute('aria-label', '打开菜单');
    }
  }

  if (menuButton) {
    menuButton.addEventListener('click', function () {
      const open = document.body.classList.toggle('menu-open');
      menuButton.setAttribute('aria-expanded', String(open));
      menuButton.setAttribute('aria-label', open ? '关闭菜单' : '打开菜单');
    });
  }
  if (siteNav) {
    siteNav.addEventListener('click', function (event) {
      if (event.target.closest('a')) closeMenu();
    });
  }
  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape') closeMenu();
  });

  /* ---------- Header / back to top ---------- */
  const header = document.querySelector('.site-header');
  const backTop = document.querySelector('.back-top');
  let scrollTicking = false;

  function updateScrollUI() {
    const y = window.scrollY;
    if (header) header.classList.toggle('is-scrolled', y > 18);
    if (backTop) backTop.classList.toggle('is-visible', y > 640);
    scrollTicking = false;
  }
  window.addEventListener('scroll', function () {
    if (!scrollTicking) {
      scrollTicking = true;
      window.requestAnimationFrame(updateScrollUI);
    }
  }, { passive: true });
  updateScrollUI();

  if (backTop) {
    backTop.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
    });
  }

  /* ---------- Toast ---------- */
  const toast = document.getElementById('toast');
  let toastTimer = null;
  function showToast(message) {
    if (!toast) return;
    toast.textContent = message;
    toast.classList.add('is-visible');
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () {
      toast.classList.remove('is-visible');
    }, 2400);
  }

  /* ---------- Ambient starfield ---------- */
  const canvas = document.getElementById('starfield');
  let canvasFrame = null;
  let particles = [];
  let starColor = '94, 234, 212';
  let currentTheme = root.dataset.theme || 'tech';

  function readAccentRGB() {
    const value = getComputedStyle(root).getPropertyValue('--accent').trim();
    const hex = value.replace('#', '');
    if (/^[0-9a-f]{6}$/i.test(hex)) {
      return parseInt(hex.slice(0, 2), 16) + ', ' + parseInt(hex.slice(2, 4), 16) + ', ' + parseInt(hex.slice(4, 6), 16);
    }
    return '94, 234, 212';
  }

  function resizeCanvas() {
    if (!canvas) return;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.floor(window.innerWidth * dpr);
    canvas.height = Math.floor(window.innerHeight * dpr);
    canvas.style.width = window.innerWidth + 'px';
    canvas.style.height = window.innerHeight + 'px';
    const ctx = canvas.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    const count = Math.min(90, Math.max(28, Math.floor(window.innerWidth * window.innerHeight / 19000)));
    particles = [];
    for (let i = 0; i < count; i += 1) {
      particles.push({
        x: Math.random() * window.innerWidth,
        y: Math.random() * window.innerHeight,
        r: Math.random() * 1.4 + 0.35,
        vx: (Math.random() - 0.5) * 0.16,
        vy: (Math.random() - 0.5) * 0.16,
        alpha: Math.random() * 0.55 + 0.18
      });
    }
  }

  function drawStars() {
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    const width = window.innerWidth;
    const height = window.innerHeight;
    ctx.clearRect(0, 0, width, height);

    for (let i = 0; i < particles.length; i += 1) {
      const p = particles[i];
      p.x += p.vx;
      p.y += p.vy;
      if (p.x < -10) p.x = width + 10;
      if (p.x > width + 10) p.x = -10;
      if (p.y < -10) p.y = height + 10;
      if (p.y > height + 10) p.y = -10;

      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(' + starColor + ', ' + p.alpha + ')';
      ctx.fill();

      for (let j = i + 1; j < particles.length; j += 1) {
        const q = particles[j];
        const dx = p.x - q.x;
        const dy = p.y - q.y;
        const dist = Math.sqrt(dx * dx + dy * dy);
        if (dist < 118) {
          ctx.beginPath();
          ctx.moveTo(p.x, p.y);
          ctx.lineTo(q.x, q.y);
          ctx.strokeStyle = 'rgba(' + starColor + ', ' + (0.055 * (1 - dist / 118)) + ')';
          ctx.lineWidth = 0.6;
          ctx.stroke();
        }
      }
    }
    canvasFrame = window.requestAnimationFrame(drawStars);
  }

  function startStars() {
    if (!canvas || reduceMotion) return;
    if (canvasFrame) window.cancelAnimationFrame(canvasFrame);
    starColor = readAccentRGB();
    drawStars();
  }
  function stopStars() {
    if (canvasFrame) window.cancelAnimationFrame(canvasFrame);
    canvasFrame = null;
    if (canvas) {
      const ctx = canvas.getContext('2d');
      ctx.clearRect(0, 0, window.innerWidth, window.innerHeight);
    }
  }

  function syncStars(theme) {
    currentTheme = theme;
    if (theme === 'tech') {
      resizeCanvas();
      startStars();
    } else {
      stopStars();
    }
  }

  window.addEventListener('resize', function () {
    if (currentTheme === 'tech') {
      resizeCanvas();
    }
  });
  document.addEventListener('visibilitychange', function () {
    if (document.hidden) {
      stopStars();
    } else if (currentTheme === 'tech') {
      startStars();
    }
  });
  window.addEventListener('moyuthemechange', function (event) {
    syncStars(event.detail.theme);
  });
  syncStars(currentTheme);

  /* ---------- Reveal on scroll ---------- */
  const revealItems = Array.from(document.querySelectorAll('.section .reveal, .about .reveal, .now .reveal, .closing .reveal'));
  if ('IntersectionObserver' in window && !reduceMotion) {
    const revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          revealObserver.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -36px 0px' });
    revealItems.forEach(function (item) { revealObserver.observe(item); });
  } else {
    revealItems.forEach(function (item) { item.classList.add('is-visible'); });
  }

  /* ---------- Pointer glow on hero stage ---------- */
  const heroStage = document.querySelector('.hero-stage');
  if (heroStage && finePointer && !reduceMotion) {
    heroStage.addEventListener('pointermove', function (event) {
      const rect = heroStage.getBoundingClientRect();
      const x = (event.clientX - rect.left) / rect.width - 0.5;
      const y = (event.clientY - rect.top) / rect.height - 0.5;
      heroStage.style.setProperty('--mx', x.toFixed(3));
      heroStage.style.setProperty('--my', y.toFixed(3));
      const halo = heroStage.querySelector('.stage-halo');
      if (halo) halo.style.transform = 'translate(' + (x * 16).toFixed(1) + 'px, ' + (y * 16).toFixed(1) + 'px)';
    });
    heroStage.addEventListener('pointerleave', function () {
      const halo = heroStage.querySelector('.stage-halo');
      if (halo) halo.style.transform = '';
    });
  }

  /* ---------- Writing filters & search ---------- */
  const postGrid = document.getElementById('post-grid');
  if (postGrid) {
    const cards = Array.from(postGrid.querySelectorAll('.post-card'));
    const filters = Array.from(document.querySelectorAll('.filter'));
    const searchInput = document.getElementById('post-search');
    const resultCount = document.getElementById('result-count');
    const emptyState = document.getElementById('empty-state');
    let activeFilter = 'all';
    let query = '';

    function updateCards() {
      let visible = 0;
      cards.forEach(function (card) {
        const tags = (card.dataset.tags || '').toLowerCase();
        const title = (card.dataset.title || '').toLowerCase();
        const matchesFilter = activeFilter === 'all' || tags.split(/\s+/).indexOf(activeFilter) > -1;
        const matchesQuery = !query || title.indexOf(query) > -1 || tags.indexOf(query) > -1;
        const show = matchesFilter && matchesQuery;
        card.classList.toggle('is-hidden', !show);
        if (show) visible += 1;
      });

      if (resultCount) {
        resultCount.textContent = query || activeFilter !== 'all'
          ? '找到 ' + visible + ' 篇文章'
          : '共 ' + cards.length + ' 篇文章';
      }
      if (emptyState) emptyState.hidden = visible !== 0;
    }

    filters.forEach(function (button) {
      button.addEventListener('click', function () {
        activeFilter = button.dataset.filter;
        filters.forEach(function (item) {
          const active = item === button;
          item.classList.toggle('is-active', active);
          item.setAttribute('aria-pressed', String(active));
        });
        updateCards();
      });
    });

    if (searchInput) {
      searchInput.addEventListener('input', function () {
        query = searchInput.value.trim().toLowerCase();
        updateCards();
      });
    }

    document.addEventListener('keydown', function (event) {
      const target = event.target;
      const typing = target && (target.tagName === 'INPUT' || target.tagName === 'TEXTAREA' || target.isContentEditable);
      if (event.key === '/' && !typing && searchInput) {
        event.preventDefault();
        searchInput.focus();
        searchInput.select();
      }
    });
  }

  /* ---------- Article: reading progress ---------- */
  const progressBar = document.querySelector('.read-progress');
  const articleMain = document.querySelector('.article-main');
  if (progressBar && articleMain) {
    let progressTicking = false;
    function updateProgress() {
      const rect = articleMain.getBoundingClientRect();
      const total = articleMain.offsetHeight - window.innerHeight + 120;
      const scrolled = Math.min(Math.max(-rect.top + 100, 0), Math.max(total, 1));
      progressBar.style.transform = 'scaleX(' + (scrolled / Math.max(total, 1)) + ')';
      progressTicking = false;
    }
    window.addEventListener('scroll', function () {
      if (!progressTicking) {
        progressTicking = true;
        window.requestAnimationFrame(updateProgress);
      }
    }, { passive: true });
    updateProgress();
  }

  /* ---------- Article: table of contents ---------- */
  const tocLinks = Array.from(document.querySelectorAll('.toc a[href^="#"]'));
  if (tocLinks.length) {
    const headings = tocLinks.map(function (link) {
      return document.getElementById(decodeURIComponent(link.getAttribute('href').slice(1)));
    }).filter(Boolean);
    const tocObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          tocLinks.forEach(function (link) {
            link.classList.toggle('is-active', link.getAttribute('href') === '#' + entry.target.id);
          });
        }
      });
    }, { rootMargin: '-90px 0px -66% 0px', threshold: 0 });
    headings.forEach(function (heading) { tocObserver.observe(heading); });
  }

  /* ---------- Code copy ---------- */
  Array.from(document.querySelectorAll('.prose pre')).forEach(function (pre) {
    const code = pre.querySelector('code');
    if (!code) return;
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'copy-code';
    button.textContent = 'COPY';
    button.setAttribute('aria-label', '复制代码');
    pre.appendChild(button);
    button.addEventListener('click', function () {
      const text = code.innerText;
      function done() {
        button.textContent = 'COPIED';
        showToast('代码已复制');
        window.setTimeout(function () { button.textContent = 'COPY'; }, 1800);
      }
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done).catch(function () { showToast('复制失败，请手动选择'); });
      } else {
        const area = document.createElement('textarea');
        area.value = text;
        area.style.position = 'fixed';
        area.style.opacity = '0';
        document.body.appendChild(area);
        area.select();
        try { document.execCommand('copy'); done(); } catch (e) { showToast('复制失败，请手动选择'); }
        area.remove();
      }
    });
  });

  /* ---------- Share ---------- */
  const shareButton = document.querySelector('[data-share]');
  if (shareButton) {
    shareButton.addEventListener('click', function () {
      const data = { title: document.title, url: window.location.href };
      if (navigator.share) {
        navigator.share(data).catch(function () { /* user dismissed */ });
      } else if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(data.url).then(function () {
          showToast('链接已复制');
        }).catch(function () { showToast('复制失败'); });
      } else {
        showToast('链接：' + data.url);
      }
    });
  }
})();
