(() => {
  const body = document.body;
  const rail = document.querySelector('.rail-toggle');
  const menu = document.querySelector('.nav-toggle');
  const scrim = document.querySelector('.nav-scrim');
  const sidebar = document.querySelector('.sidebar');
  if (!rail || !menu || !scrim || !sidebar) return;
  body.classList.add('enhanced');
  const mobile = matchMedia('(max-width: 680px)');
  function setDesktop(open, persist = true) {
    body.classList.toggle('nav-expanded', open);
    rail.setAttribute('aria-expanded', String(open));
    rail.setAttribute('aria-label', open ? 'Collapse navigation' : 'Expand navigation');
    if (persist) { try { sessionStorage.setItem('intra-nav-open', String(open)); } catch (_) {} }
  }
  function setMobile(open, restoreFocus = false) {
    body.classList.toggle('mobile-open', open);
    menu.setAttribute('aria-expanded', String(open));
    menu.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    scrim.hidden = !open;
    sidebar.inert = mobile.matches && !open;
    if (open) sidebar.querySelector('a')?.focus();
    else if (restoreFocus) menu.focus();
  }
  let expanded = false;
  try { expanded = sessionStorage.getItem('intra-nav-open') === 'true'; } catch (_) {}
  setDesktop(expanded, false);
  setMobile(false);
  rail.addEventListener('click', () => setDesktop(!body.classList.contains('nav-expanded')));
  menu.addEventListener('click', () => setMobile(!body.classList.contains('mobile-open')));
  scrim.addEventListener('click', () => setMobile(false, true));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && body.classList.contains('mobile-open')) setMobile(false, true);
  });
  mobile.addEventListener('change', () => setMobile(false));
})();
