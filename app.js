(() => {
  const root = document.documentElement;
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mouse = matchMedia('(hover: hover) and (pointer: fine)').matches;

  // light / dark, with a circular wipe from the button where supported
  $('#theme').addEventListener('click', (e) => {
    const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    const apply = () => {
      root.dataset.theme = dark ? 'light' : 'dark';
      try { localStorage.setItem('theme', root.dataset.theme); } catch (_) {}
    };
    if (!document.startViewTransition || still) return apply();
    const x = e.clientX || innerWidth - 40, y = e.clientY || 30;
    document.startViewTransition(apply).ready.then(() => {
      root.animate(
        { clipPath: [`circle(0 at ${x}px ${y}px)`, `circle(${Math.hypot(innerWidth, innerHeight)}px at ${x}px ${y}px)`] },
        { duration: 700, easing: 'ease-in-out', pseudoElement: '::view-transition-new(root)' }
      );
    }).catch(() => {});
  });

  // scroll progress, timeline line, portrait drift, current section in the nav
  const portrait = $('.portrait');
  const sections = $$('main section');
  const links = $$('.nav-links a');
  let queued = false;
  const onScroll = () => {
    queued = false;
    const max = root.scrollHeight - innerHeight;
    $('#progress').style.transform = `scaleX(${max > 0 ? scrollY / max : 0})`;
    if (!still && scrollY < innerHeight * 1.5) portrait.style.translate = `0 ${scrollY * -0.04}px`;
    const current = sections.filter((s) => s.getBoundingClientRect().top < innerHeight * 0.4).pop();
    links.forEach((a) => a.classList.toggle('on', !!current && a.hash === '#' + current.id));
  };
  addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  // reveal on scroll
  if (!still && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.filter((e) => e.isIntersecting).forEach((e, i) => {
        io.unobserve(e.target);
        setTimeout(() => e.target.classList.remove('hide'), i * 90);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    $$('.rv').forEach((el) => {
      if (el.getBoundingClientRect().top > innerHeight) { el.classList.add('hide'); io.observe(el); }
    });
  }

  // cover numbers count up
  if (!still) $$('[data-count]').forEach((el) => {
    const end = +el.dataset.count, places = (el.dataset.count.split('.')[1] || '').length;
    const start = performance.now();
    const step = (now) => {
      const t = Math.min(1, (now - start) / 1400);
      el.textContent = (end * (1 - Math.pow(1 - t, 3))).toFixed(places) + (el.dataset.suffix || '');
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  });

  // project boxes tilt toward the pointer, with an "Open" bubble over screenshots
  if (mouse && !still) {
    const cursor = $('#cursor');
    addEventListener('pointermove', (e) => {
      cursor.style.translate = `${e.clientX}px ${e.clientY}px`;
      const hit = e.target.closest('[data-cursor]');
      cursor.classList.toggle('on', !!hit);
      if (hit) cursor.textContent = hit.dataset.cursor;
    }, { passive: true });
    $$('.card').forEach((card) => {
      card.addEventListener('pointermove', (e) => {
        const r = card.getBoundingClientRect();
        const k = 6;
        card.style.setProperty('--ry', `${((e.clientX - r.left) / r.width - 0.5) * k}deg`);
        card.style.setProperty('--rx', `${((e.clientY - r.top) / r.height - 0.5) * -k}deg`);
      });
      card.addEventListener('pointerleave', () => {
        card.style.removeProperty('--rx');
        card.style.removeProperty('--ry');
      });
    });
  }

  // rotating headline
  const rotator = $('#rotator');
  const phrases = ['internal tools', 'developer tools', 'full-stack apps', 'AI/ML pipelines'];
  let turn = 0;
  if (!still) setInterval(() => {
    rotator.classList.add('swap');
    setTimeout(() => { rotator.textContent = phrases[++turn % phrases.length]; rotator.classList.remove('swap'); }, 300);
  }, 2600);

  // highlight the roles and projects that used a skill
  const chips = $$('.filter button');
  const tagged = $$('[data-tags]');
  chips.forEach((chip) => chip.addEventListener('click', () => {
    const skill = chip.getAttribute('aria-pressed') === 'true' ? null : chip.dataset.skill;
    chips.forEach((c) => c.setAttribute('aria-pressed', String(c.dataset.skill === skill)));
    let roles = 0, projects = 0;
    tagged.forEach((el) => {
      const hit = !skill || el.dataset.tags.split('|').includes(skill);
      el.classList.toggle('dim', !hit);
      if (skill && hit) el.classList.contains('job') ? roles++ : projects++;
    });
    const plural = (n, word) => `${n} ${word}${n === 1 ? '' : 's'}`;
    const found = [roles && plural(roles, 'role'), projects && plural(projects, 'project')].filter(Boolean).join(' and ');
    $('#matches').textContent = skill ? `${skill}: ${found} highlighted below.` : '';
  }));

  // copy email
  $('#copy').addEventListener('click', async (e) => {
    const button = e.currentTarget;
    try {
      await navigator.clipboard.writeText('riddhip0103@gmail.com');
      button.textContent = 'Copied';
    } catch (_) {
      getSelection().selectAllChildren($('.email'));
      button.textContent = 'Selected, press copy';
    }
    setTimeout(() => { button.textContent = 'Copy email'; }, 2000);
  });

  // contact form: FormSubmit forwards the message by email; if it cannot be reached, offer a ready-made draft
  $('#form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const form = e.currentTarget, status = $('#status'), button = form.querySelector('button');
    const data = Object.fromEntries(new FormData(form));
    if (data._honey) return;
    button.disabled = true;
    status.textContent = 'Sending…';
    try {
      const res = await fetch('https://formsubmit.co/ajax/riddhip0103@gmail.com', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ ...data, _subject: `Portfolio message from ${data.first_name} ${data.last_name}` }),
      });
      const reply = await res.json();
      if (!res.ok || String(reply.success) !== 'true') throw new Error('not sent');
      status.textContent = 'Sent. Thank you, I will write back soon.';
      form.reset();
    } catch (_) {
      const body = `${data.message}\n\n${data.first_name} ${data.last_name}\n${data.email}`;
      const draft = document.createElement('a');
      draft.href = `mailto:riddhip0103@gmail.com?subject=${encodeURIComponent('Hello from your portfolio')}&body=${encodeURIComponent(body)}`;
      draft.textContent = 'open it in your email app';
      status.replaceChildren('Your message was not sent from here. You can ', draft, ' or write to riddhip0103@gmail.com.');
    }
    button.disabled = false;
  });

  // resume viewer and download
  const resume = $('#resume');
  $$('.resume-open').forEach((b) => b.addEventListener('click', () => resume.showModal()));
  $('#resume-close').addEventListener('click', () => resume.close());
  resume.addEventListener('click', (e) => { if (e.target === resume) resume.close(); });

  // A PDF holding one full-page picture, for hosts that do not serve the PDF file itself
  const pdfFromJpeg = (jpeg, w, h) => {
    const enc = new TextEncoder(), parts = [], offsets = [];
    let length = 0;
    const put = (x) => { const bytes = typeof x === 'string' ? enc.encode(x) : x; parts.push(bytes); length += bytes.length; };
    const obj = (n, ...body) => { offsets[n] = length; put(`${n} 0 obj\n`); body.forEach(put); put('\nendobj\n'); };
    const pw = 612, ph = Math.round((612 * h / w) * 100) / 100;
    const draw = `q ${pw} 0 0 ${ph} 0 0 cm /Im0 Do Q`;
    put('%PDF-1.4\n');
    obj(1, '<< /Type /Catalog /Pages 2 0 R >>');
    obj(2, '<< /Type /Pages /Kids [3 0 R] /Count 1 >>');
    obj(3, `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${pw} ${ph}] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>`);
    obj(4, `<< /Type /XObject /Subtype /Image /Width ${w} /Height ${h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${jpeg.length} >>\nstream\n`, jpeg, '\nendstream');
    obj(5, `<< /Length ${draw.length} >>\nstream\n${draw}\nendstream`);
    const xref = length;
    put('xref\n0 6\n0000000000 65535 f \n');
    for (let n = 1; n <= 5; n++) put(`${String(offsets[n]).padStart(10, '0')} 00000 n \n`);
    put(`trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF\n`);
    return new Blob(parts, { type: 'application/pdf' });
  };

  // Inside claude.ai a page cannot start a download itself, so ask the host to save the file
  if (window.claude?.use) {
    $('#download').addEventListener('click', async (e) => {
      e.preventDefault();
      const status = $('#resume-status');
      status.textContent = 'Preparing…';
      try {
        const downloads = await window.claude.use('downloads');
        if (!downloads) throw new Error('unavailable');
        const picture = resume.querySelector('img');
        await picture.decode();
        const jpeg = new Uint8Array(await (await fetch(picture.src)).arrayBuffer());
        await downloads.save({ filename: 'Riddhi_Patel_Resume.pdf', data: pdfFromJpeg(jpeg, picture.naturalWidth, picture.naturalHeight) });
        status.textContent = '';
      } catch (err) {
        status.textContent = err?.code === 'declined' ? '' : 'Download is not available here. Email riddhip0103@gmail.com for a copy.';
      }
    });
  }
})();
