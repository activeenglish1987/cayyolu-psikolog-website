/* RN Psikoloji Çayyolu – menü ve açık/kapalı durumu */
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('ana-menu');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      btn.setAttribute('aria-label', open ? 'Menüyü kapat' : 'Menüyü aç');
      nav.classList.toggle('open', open);
      document.body.classList.toggle('menu-open', open);
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a') && nav.classList.contains('open')) btn.click();
    });
  }

  // Telefon mesaisi: her gün 09:00–22:00 (İstanbul). Ofis seansları her gün 09:00–22:00.
  var els = document.querySelectorAll('[data-open-status]');
  if (!els.length) return;
  var day = 0, mins = 0;
  try {
    var parts = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Istanbul', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false }).formatToParts(new Date());
    var get = function (t) { for (var i = 0; i < parts.length; i++) if (parts[i].type === t) return parts[i].value; return ''; };
    day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(get('weekday'));
    mins = (parseInt(get('hour'), 10) % 24) * 60 + parseInt(get('minute'), 10);
  } catch (e) { return; }
  var open = mins >= 540 && mins < 1320;
  var text = open ? 'Şu an açığız · Telefonu Selda Hanım açar.' : "Ofis her gün 09:00–22:00 açık; telefon hattı şu an kapalı. WhatsApp'tan yazabilirsiniz, telefon saatinde dönüş yapılır.";
  for (var i = 0; i < els.length; i++) {
    if (!open) { els[i].innerHTML = '<span class="dot"></span><span></span>'; els[i].lastChild.textContent = 'WhatsApp’tan yazın · Sabah 09:00’dan itibaren dönüş'; continue; } // 29 Ara: gizlemek yerine aynı yerde gece metni (sayfa kaymasın)
    els[i].innerHTML = '<span class="dot"></span><span></span>';
    els[i].lastChild.textContent = text;
    if (open) els[i].classList.add('is-open');
  }
})();

/* Jivo sohbet simgesi mobilde alttaki Ara/WhatsApp çubuğunun üstünde dursun */
(function () {
  var OFFSET = 76, handled = [];
  function mobile() { return window.innerWidth < 1024; }
  function candidate(el) {
    if (handled.indexOf(el) !== -1 || el.closest('.sticky-bar')) return false;
    var cs; try { cs = getComputedStyle(el); } catch (e) { return false; }
    if (cs.position !== 'fixed') return false;
    var r = el.getBoundingClientRect();
    if (r.width < 36 || r.width > 110 || r.height < 36 || r.height > 110) return false;
    return (window.innerWidth - r.right) < 60 && (window.innerHeight - r.bottom) < 60;
  }
  function apply(el) {
    handled.push(el);
    var set = function () { if (mobile()) el.style.setProperty('bottom', OFFSET + 'px', 'important'); else el.style.removeProperty('bottom'); };
    set(); window.addEventListener('resize', set);
  }
  function scan() { var all = document.querySelectorAll('body > *, jdiv, jdiv *'); for (var i = 0; i < all.length; i++) if (candidate(all[i])) apply(all[i]); }
  var n = 0, t = setInterval(function () { scan(); if (++n > 20) clearInterval(t); }, 1000);
})();

/* Danışan yakalama: hat açıkken Ara önde; mesai dışında WhatsApp önde (üst düğmeler ve alt çubuk).
   Alt çubuk, sayfanın üstündeki büyük düğmeler ekrandayken gizli (aynı düğme iki kez görünmesin). */
(function () {
  var d = document.documentElement, open = true, day = 1, m = 720;
  try {
    var parts = new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Istanbul', weekday: 'short', hour: '2-digit', minute: '2-digit', hour12: false }).formatToParts(new Date());
    var g = function (t) { for (var i = 0; i < parts.length; i++) if (parts[i].type === t) return parts[i].value; return ''; };
    day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(g('weekday')); m = (parseInt(g('hour'), 10) % 24) * 60 + parseInt(g('minute'), 10);
    open = m >= 540 && m < 1320;
  } catch (e) {}
  d.classList.add(open ? 'hat-acik' : 'hat-kapali');
  if (!open) {
    var gun = 'yarın';
    try { if (m < 540) gun = 'bugün'; else if (false) gun = 'Pazartesi'; } catch (e) {}
    var rs = document.querySelectorAll('[data-rota]');
    for (var r = 0; r < rs.length; r++) { var sp = rs[r].querySelectorAll('li span'); if (sp.length > 1) { sp[0].textContent = 'WhatsApp’tan yazın'; sp[1].textContent = 'Selda Hanım ' + gun + ' sizi arar'; } }
  }
  var bar = document.querySelector('.sticky-bar');
  if (!open && bar) {
    var w = bar.querySelector('.sb-wa span'), c = bar.querySelector('.sb-call span');
    if (w) w.textContent = 'WhatsApp’tan Yazın';
    if (c) c.textContent = 'Ara';
  }
  if (!open) { var hw = document.querySelectorAll('.hero-btns .btn-wa span'); for (var k = 0; k < hw.length; k++) hw[k].textContent = 'WhatsApp’tan yazın, sizi arayalım'; }
  var hero = document.querySelector('.hero-btns');
  if (!bar || !hero || !('IntersectionObserver' in window)) return;
  new IntersectionObserver(function (es) {
    var x = es[0]; bar.classList.toggle('sb-gizli', x.isIntersecting && x.intersectionRatio > 0.6);
  }, { threshold: [0, 0.6, 1] }).observe(hero);
})();
