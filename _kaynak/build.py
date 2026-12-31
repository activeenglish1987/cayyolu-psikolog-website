# -*- coding: utf-8 -*-
"""RN Psikoloji Çayyolu – statik site üretici.
Kullanım: python3 _kaynak/build.py
Girdi: _kaynak/icerik.json (extract.py ile WordPress'ten çıkarılır)
Çıktı: depo kökünde her sayfa için /adres/index.html, sitemap.xml, robots.txt, 404.html
"""
import html, json, os, re, shutil
from html.parser import HTMLParser
from urllib.parse import quote
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from landing import LANDINGS, BOOST, EXTRA
from semt_notlari import SEMT_NOTLARI, UZMAN, SEMT_NOT_TARIHI
from merkez_notlari import MERKEZ_NOTLARI, MERKEZ_NOT_TARIHI
MERKEZ_ERKEN = {'/kaygi-sorunlari/'}
from sss import SSS_SAYFA
from uzman_sss import UZMAN_SSS, UZMAN_SORULARI, UZMAN_SATIRI, UZMAN_SSS_TARIHI
LANDINGS.append(SSS_SAYFA)
from seminer import SEMINER
LANDINGS.append(SEMINER)
for _c in LANDINGS:
    if _c['path'] in SEMT_NOTLARI: _c['mod'] = SEMT_NOT_TARIHI
    if _c['path'] in MERKEZ_NOTLARI: _c['mod'] = MERKEZ_NOT_TARIHI
from makaleler import MAKALELER
from ekler import EKLER, ACIKLAMA
for _c in LANDINGS:
    if _c['path'] in EKLER:
        _c['body'] += EKLER[_c['path']]['html']; _c['mod'] = EKLER[_c['path']]['tarih']
        _c['faqs'] = _c['faqs'] + [tuple(x) for x in EKLER[_c['path']].get('sss', [])]

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_kaynak')
SITE = 'https://www.cayyolupsikolog.com.tr'
BRAND = 'RN Psikoloji Çayyolu'
PHONE = '0552 418 79 73'
PHONE_RAW = '+905524187973'
WA_NUM = '905524187973'
EMAIL = 'rojinazik@gmail.com'
ADDR = 'Konutkent, Dumlupınar Blv. No:399 Kat:28 Daire:121, 06810 Çankaya / Ankara'
ADDR_SHORT = 'Dumlupınar Blv. No:399 Kat:28 D:121, Konutkent – Yaşamkent'
GEO = (39.8874, 32.6783)
DIR_URL = 'https://www.google.com/maps/dir/?api=1&destination=%s,%s' % GEO
MAP_URL = 'https://www.google.com/maps?cid=13751506915416171389'  # 28 Ara: Google işletme profili (RN Psikoloji Çayyolu)
CAY_CID = MAP_URL
RN_IG = 'https://www.instagram.com/rnpsikoloji/'
RN_LI = 'https://www.linkedin.com/company/rn-psikoloji'
ROJIN_SAMEAS = ['https://www.wikidata.org/wiki/Q141626009', 'https://www.psikologrojinnazik.com/rojin-nazik-biyografi/', 'https://www.instagram.com/psikologrojinnazik/', 'https://www.tiktok.com/@psikologrojinnazik', 'https://www.youtube.com/@psikologrojinnazik', 'https://www.facebook.com/psikologrojinnzk', 'https://www.threads.com/@psikologrojinnazik', 'https://tr.linkedin.com/in/rojin-nazik-a96137209', 'https://psychologytimes.com.tr/yazar/rojinazik/', 'https://www.kitapyurdu.com/yazar/rojin-nazik/239101.html', 'https://www.dr.com.tr/yazar/rojin-nazik/s=10109762', 'https://www.bkmkitap.com/rojin-nazik', 'https://1000kitap.com/yazar/rojin-nazik', 'https://www.goodreads.com/author/show/27881064.Rojin_Nazik', 'https://www.doktortakvimi.com/profil/rojin-nazik-2', 'https://www.doktorsitesi.com/psk-rojin-nazik/psikoloji-aile-danismani-psikolog/ankara']
IG_ROJIN = 'https://www.instagram.com/psikologrojinnazik/'
IG_ELIF = 'https://www.instagram.com/psikolog_eliferdogan/'
GTM = 'GTM-KMR7XRJQ'
ASSET_V = '13'

def wa(msg):
    return 'https://wa.me/%s?text=%s' % (WA_NUM, quote(msg))

def esc(s):
    return html.escape(s or '', quote=True)

# ---------------------------------------------------------------- görseller
OPT_DIR = os.path.join(ROOT, 'assets', 'img', 'opt')

def opt(src_rel, width=1000, name=None, quality=78):
    """Görselin küçültülmüş WebP kopyasını üretir; site içinde bu kopya kullanılır.
    Orijinal dosya eski WordPress adresinde kalır."""
    try:
        from PIL import Image
    except ImportError:
        return '/' + src_rel.lstrip('/')
    src = os.path.join(ROOT, src_rel.lstrip('/'))
    if not os.path.exists(src):
        return '/' + src_rel.lstrip('/')
    base = name or re.sub(r'[^a-z0-9]+', '-', os.path.splitext(os.path.basename(src))[0].lower()).strip('-')
    out_name = '%s-%d.webp' % (base, width)
    dest = os.path.join(OPT_DIR, out_name)
    if not os.path.exists(dest):
        os.makedirs(OPT_DIR, exist_ok=True)
        im = Image.open(src)
        im = im.convert('RGBA') if im.mode in ('P', 'LA') else im
        if im.mode == 'RGBA':
            bg = Image.new('RGB', im.size, (255, 255, 255)); bg.paste(im, mask=im.split()[-1]); im = bg
        elif im.mode != 'RGB':
            im = im.convert('RGB')
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        im.save(dest, 'WEBP', quality=quality, method=6)
    return '/assets/img/opt/' + out_name

def size_of(url):
    try:
        from PIL import Image
        p = os.path.join(ROOT, url.lstrip('/'))
        with Image.open(p) as im:
            return im.width, im.height
    except Exception:
        return None

def kucuk_surum(url, w):
    """/assets/img/opt/x-900.webp için w genişliğinde bir kopya (x-900-w480.webp) üretir; yoksa None."""
    if not url.startswith('/assets/img/opt/') or not url.endswith('.webp'):
        return None
    src = os.path.join(ROOT, url.lstrip('/'))
    wh = size_of(url)
    if not wh or wh[0] <= w:
        return None
    out = url[:-5] + '-w%d.webp' % w
    dest = os.path.join(ROOT, out.lstrip('/'))
    if not os.path.exists(dest):
        from PIL import Image
        with Image.open(src) as im:
            im.convert('RGB').resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(dest, 'WEBP', quality=74, method=6)
    return out

def img(url, alt, cls='', eager=False, sizes=None, kucuk=None):
    wh = size_of(url)
    dim = ' width="%d" height="%d"' % wh if wh else ''
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    c = ' class="%s"' % cls if cls else ''
    ss = ''
    k = kucuk_surum(url, kucuk) if kucuk and wh else None
    if k:
        ss = ' srcset="%s %dw, %s %dw" sizes="%s"' % (k, kucuk, url, wh[0], sizes or '100vw')
    return '<img src="%s"%s alt="%s"%s%s%s>' % (url, ss, esc(alt), dim, load, c)

# ---------------------------------------------------------------- içerik temizleme
ALLOWED = {'h2', 'h3', 'h4', 'p', 'ul', 'ol', 'li', 'strong', 'b', 'em', 'i', 'a', 'img', 'figure',
           'figcaption', 'blockquote', 'br', 'table', 'thead', 'tbody', 'tr', 'td', 'th'}
RENAME = {'h1': 'h2', 'h5': 'h4', 'h6': 'h4', 'b': 'strong', 'i': 'em'}
DROP_WITH_CONTENT = {'script', 'style', 'svg', 'noscript', 'iframe', 'form', 'button', 'select', 'textarea'}
VOID = {'img', 'br'}

class Clean(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []; self.skip = 0; self.stack = []
    def handle_starttag(self, tag, attrs):
        if tag in DROP_WITH_CONTENT:
            self.skip += 1; return
        if self.skip: return
        tag = RENAME.get(tag, tag)
        if tag not in ALLOWED: return
        a = dict(attrs)
        if tag == 'img':
            src = (a.get('src') or '').replace(SITE, '')
            src = re.sub(r'-\d+x\d+(?=\.\w+$)', '', src)
            if not src or not os.path.exists(os.path.join(ROOT, src.lstrip('/'))):
                return
            self.out.append(img(src, a.get('alt') or '', 'content-img')); return
        if tag == 'a':
            href = (a.get('href') or '').replace(SITE, '') or '#'
            if href.startswith('/') and not href.endswith('/') and '.' not in href.split('/')[-1] and '#' not in href:
                href += '/'
            ext = href.startswith('http') and 'active-languages.com' not in href  # Active English bağlantıları normal açılır (bağlantı görevi kuralı)
            self.out.append('<a href="%s"%s>' % (esc(href), ' target="_blank" rel="noopener"' if ext else ''))
        elif tag in VOID:
            self.out.append('<%s>' % tag); return
        else:
            self.out.append('<%s>' % tag)
        self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in DROP_WITH_CONTENT:
            self.skip = max(0, self.skip - 1); return
        if self.skip: return
        tag = RENAME.get(tag, tag)
        if tag not in ALLOWED or tag in VOID: return
        if tag in self.stack:
            while self.stack:
                t = self.stack.pop(); self.out.append('</%s>' % t)
                if t == tag: break
    def handle_data(self, data):
        if self.skip: return
        self.out.append(esc(data).replace('&#x27;', "'"))

# WordPress içeriğindeki artık var olmayan dış bağlantılar → güncel adresleri (canlı taramada 404 çıkanlar)
OLU_LINK = {
    'https://www.psikologrojinnazik.com/ankara-en-iyi-piskolog/': 'https://www.psikologrojinnazik.com/bireysel-danismanlik/',
}

def clean_html(raw):
    raw = re.sub(r'<!--.*?-->', '', raw or '', flags=re.S)
    for eski, yeni in OLU_LINK.items():
        raw = raw.replace(eski, yeni)
    p = Clean(); p.feed(raw); p.close()
    while p.stack: p.out.append('</%s>' % p.stack.pop())
    h = ''.join(p.out)
    h = re.sub(r'[ \t\r\f\v]+', ' ', h)
    h = re.sub(r'\n\s*\n+', '\n', h)
    # boş etiketleri temizle
    for _ in range(3):
        h = re.sub(r'<(p|h2|h3|h4|li|strong|em|figure|a[^>]*)>\s*(?:<br>\s*)*</(p|h2|h3|h4|li|strong|em|figure|a)>', '', h)
    # başıboş metin satırlarını paragrafa al
    lines = []
    for line in h.split('\n'):
        s = line.strip()
        if not s: continue
        if re.match(r'^<(p|h2|h3|h4|ul|ol|li|/ul|/ol|figure|blockquote|table|img|/p|/li)', s) or s.startswith('</'):
            lines.append(s)
        else:
            lines.append('<p>%s</p>' % s)
    h = '\n'.join(lines)
    h = re.sub(r'<p>\s*(Previous|Next|Randevu Al)\s*</p>', '', h)
    # başlık içindeki kalın etiketleri kaldır, madde işaretli satırları alt alta al
    h = re.sub(r'<(h[234])>\s*<strong>(.*?)</strong>\s*</\1>', r'<\1>\2</\1>', h)
    h = re.sub(r'(?<!<p>)<strong>\s*•\s*', '<br><strong>• ', h)
    return h

def plain(raw, n=None):
    t = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style|svg).*?</\1>', ' ', raw or '', flags=re.S))
    t = html.unescape(re.sub(r'\s+', ' ', t)).strip()
    if n and len(t) > n:
        t = t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    return t

# ---------------------------------------------------------------- ortak parçalar
SERVICES = [
    ('/bireysel-danismanlik/', 'Bireysel Danışmanlık', 'Kaygı, stres, özgüven ve yaşam geçişlerinde bire bir destek.', 'Yetişkin'),
    ('/cift-iliski-terapisi/', 'Çift ve İlişki Terapisi', 'İletişim, güven ve yakınlık konularında çift görüşmeleri.', 'Çiftler'),
    ('/cocuk-ergen-danismanligi/', 'Çocuk ve Ergen Danışmanlığı', 'Okul, duygu düzenleme ve gelişim süreçlerinde destek; oyun terapisi.', 'Çocuk · Ergen'),
    ('/cayyolu-aile-terapisi/', 'Aile Terapisi', 'Aile içi iletişim, sınırlar ve kuşak çatışmaları.', 'Aile'),
    ('/evlilik-oncesi-danismanlik/', 'Evlilik Öncesi Danışmanlık', 'Evliliğe hazırlık, beklentiler ve ortak hedefler.', 'Çiftler'),
    ('/bosanma-sonrasi-danismanlik/', 'Boşanma Sonrası Danışmanlık', 'Ayrılık ve boşanma sürecinde duygusal destek.', 'Yetişkin'),
    ('/kaygi-sorunlari/', 'Kaygı Sorunları', 'Yoğun kaygı, panik ve sosyal kaygıda psikolojik destek.', 'Yetişkin'),
    ('/yetiskinler-icin/', 'Yetişkinler İçin', 'Yetişkinlere yönelik bireysel görüşme alanları.', 'Yetişkin'),
    ('/online-terapi/', 'Online Terapi', 'Ankara dışından ya da ofise gelemediğiniz dönemlerde online görüşme.', 'Online'),
]
EXPERTS = [
    {'path': '/psikolog-rojin-nazik/', 'name': 'Psikolog Rojin Nazik', 'role': 'Kurucu Psikolog',
     'areas': 'Yetişkin · Bireysel · Çift ve aile', 'img': 'wp-content/uploads/2024/05/Psikolog_Rojin_Nazik.jpg',
     'ig': IG_ROJIN, 'ig_handle': '@psikologrojinnazik'},
    {'path': '/psikolog-elif-erdogan/', 'name': 'Psikolog Elif Erdoğan', 'role': 'Psikolog',
     'areas': 'Yetişkin · Ergen · Çift · Oyun terapisi', 'img': 'assets/img/team-elif-erdogan.webp',
     'ig': IG_ELIF, 'ig_handle': '@psikolog_eliferdogan'},
]
AREAS = [
    ('Çayyolu', '/'),
    ('Ümitköy', '/umitkoy-psikolog/'),
    ('Yaşamkent', '/yasamkent-psikolog/'),
    ('Konutkent', '/konutkent-psikolog/'),
    ('İncek', '/incek-psikolog/'),
    ('Beysukent', '/beysukent-psikolog/'),
    ('Alacaatlı', '/alacaatli-psikolog/'),
    ('Bilkent', '/bilkent-psikolog/'),
    ('Eryaman', '/eryaman-psikolog/'),
    ('Koru', '/koru-psikolog/'),
    ('Mutlukent', '/mutlukent-psikolog/'),
    ('Dodurga', '/dodurga-psikolog/'),
    ('Angora Evleri', '/angora-evleri-psikolog/'),
    ('Bağlıca', '/baglica-psikolog/'),
]
SEMT_KISA = {
    '/umitkoy-psikolog/': "Ümitköy'e birkaç dakika mesafede; çalışan aileler için akşam ve hafta sonu randevusu.",
    '/yasamkent-psikolog/': "Yaşamkent'e en yakın ofisimiz; ücretsiz otopark, yüz yüze ve online görüşme.",
    '/konutkent-psikolog/': "Ofisimiz Konutkent'te, Dumlupınar Bulvarı üzerinde.",
    '/incek-psikolog/': "İncek'teki aileler için çocuk, ergen ve ebeveyn görüşmeleri.",
    '/beysukent-psikolog/': "Beysukent'ten gelen yetişkinler, gençler ve üniversite öğrencileri için.",
    '/alacaatli-psikolog/': "Alacaatlı'daki aileler için çocuk, çift ve aile görüşmeleri.",
    '/bilkent-psikolog/': "Bilkent ve Beytepe'deki öğrenciler, akademisyenler ve çalışanlar için yüz yüze ve online görüşme.",
    '/eryaman-psikolog/': "Eryaman ve Etimesgut'tan gelenler için ücretsiz otoparklı ofis ve online seçenek.",
    '/koru-psikolog/': "Koru'daki aileler, gençler ve yetişkinler için yüz yüze ve online görüşme.",
    '/mutlukent-psikolog/': "Mutlukent'te yaşam geçişlerindeki yetişkinler ve çiftler için.",
    '/dodurga-psikolog/': "Dodurga'da yeni düzen kuran genç aileler ve çocuklar için.",
    '/angora-evleri-psikolog/': "Angora Evleri ve Beysukent tarafında gizliliğe özen gösterilen görüşmeler.",
}
# Ana sayfa (kural E) değişmesin: 28 Ara akşam eklenen sayfalar ana sayfa çiplerine girmez
_ANA_HARIC = {'/baglica-psikolog/', '/cayyolu-ergen-terapisti/'}

FOCUS = [
    ('/cayyolu-cocuk-psikologu/', 'Çocuk ve Ergen Psikoloğu'),
    ('/cayyolu-cift-terapisi/', 'Çift Terapisi'),
    ('/cayyolu-aile-terapisi/', 'Aile Terapisi'),
    ('/cayyolu-ergen-terapisti/', 'Ergen Terapisti'),
    ('/cayyolu-psikolojik-danismanlik-merkezi/', 'Psikolojik Danışmanlık Merkezi'),
    ('/cayyolu-psikolog-fiyatlari/', 'Psikolog Fiyatları'),
    ('/cayyolu-terapist/', 'Terapist'),
]

ICON = {
 'phone': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'wa': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M.06 24l1.69-6.16A11.87 11.87 0 0 1 .16 11.9C.16 5.33 5.5 0 12.06 0c3.18 0 6.16 1.24 8.41 3.49a11.82 11.82 0 0 1 3.48 8.41c0 6.56-5.34 11.9-11.9 11.9a11.9 11.9 0 0 1-5.69-1.45L.06 24zm6.6-3.8c1.67.99 3.27 1.59 5.39 1.59 5.45 0 9.89-4.43 9.89-9.88C21.94 6.45 17.53 2.02 12.06 2 6.61 2 2.18 6.43 2.17 11.88c0 2.23.65 3.9 1.75 5.64l-1 3.64 3.74-.97zm11.39-5.47c-.08-.12-.27-.2-.57-.35-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51l-.57-.01c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.23 1.36.2 1.87.12.57-.08 1.76-.72 2.01-1.41.25-.69.25-1.29.17-1.41z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.1-7-11.5A7 7 0 0 1 19 9.5C19 14.9 12 21 12 21z" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="9.5" r="2.6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
 'clock': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 7v5l3 2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 'car': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 16V11l2-5h10l2 5v5M5 16h14M5 16v2M19 16v2M7.5 13.5h.01M16.5 13.5h.01" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'ig': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5.2" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4.1" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}

def btn_call(label=None, cls='btn btn-call'):
    label = label or 'Hemen Ara · %s' % PHONE
    return '<a class="%s" href="tel:%s">%s<span>%s</span></a>' % (cls, PHONE_RAW, ICON['phone'], label)

def btn_wa(msg='Merhaba, randevu bilgisi almak istiyorum.', label="WhatsApp'tan Bilgi Al", cls='btn btn-wa'):
    return '<a class="%s" href="%s" target="_blank" rel="noopener">%s<span>%s</span></a>' % (cls, wa(msg), ICON['wa'], label)

# Başlangıçta dolu gelir (yeri ayrılı kalsın, sayfa kaymasın); site.js saate göre metni değiştirir
OPEN_STATUS = '<div class="open-status" data-open-status><span class="dot"></span><span>Telefonu Selda Hanım açar · Her gün 09:00–22:00</span></div>'
ROTA = ('<ol class="rota" data-rota aria-label="Aradığınızda ne olur?"><li><b>1</b><span>Selda Hanım açar</span></li>'
        '<li><b>2</b><span>Konunuzu kısaca dinler</span></li><li><b>3</b><span>Yaşamkent ofisinde gün ve saati birlikte belirleriz</span></li></ol>')
OPEN_ROTA = OPEN_STATUS + ROTA

# 28 Ara (dönüşüm girişleri): ilk ekranda bölge + pratik bilgi satırı (ana sayfa hariç; tel düğmesinin altında)
SEMT_SATIR = ('<p class="semt-satir" style="margin:10px 0 0;font-size:13.5px;line-height:1.55;color:#5b6470">'
              'Çayyolu · Ümitköy · Yaşamkent · Bilkent · Eryaman · İncek<br>Ücretsiz otopark · Her gün 09:00–22:00 · Yüz yüze veya online</p>')
# Çocuk/ergen sayfalarında yaş seçici: JS kapalıyken üç bilgi satırı görünür; seçim yalnız kullanıcı WhatsApp'a basarsa mesaja eklenir
SEMT_HARIC = {'/gizlilik/', '/kvkk/', '/galeri/', '/konferanslar/', '/onerilenler/', '/kitaplarimiz/', '/basinda-biz/', '/danisanlar-icin-el-kitabi/',
              '/kisilik-kavrami/', '/kisilik-oruntuleri-ve-dinamik-yaklasim/', '/kaygili-kacingan-ve-fobik-kisilikler/', '/kisilik-orgutlenmesi-duzeyi-bozuklugun-siddeti/'}
YAS_SAYFALARI = {'/cayyolu-cocuk-psikologu/', '/cayyolu-ergen-terapisti/', '/oyun-terapisi-ankara/', '/konutkent-cocuk-psikologu/',
                 '/umitkoy-cocuk-psikologu/', '/yasamkent-cocuk-psikologu/', '/cocuk-ergen-danismanligi/'}
def yas_secici():
    m = 'Merhaba, çocuğum için randevu bilgisi almak istiyorum.'
    sat = [('3–6', '3–6 yaş: Oyun terapisi ve ebeveyn görüşmesiyle başlanır.'),
           ('7–11', '7–11 yaş: Oyun ve konuşma temelli çocuk görüşmeleri, ebeveyn görüşmeleriyle birlikte.'),
           ('12–17', '12–17 yaş: Ergen görüşmeleri; ilk adımda kısa bir ebeveyn ön görüşmesi.')]
    o = ''.join('<label style="display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0 14px;border:1px solid #cfd6dd;border-radius:999px;background:#fff;cursor:pointer;font-weight:600"><input type="radio" name="yas" value="%s" style="width:18px;height:18px">%s</label>' % (v, v) for v, _ in sat)
    b = ''.join('<li data-yas-b="%s" style="margin:4px 0">%s</li>' % (v, t) for v, t in sat)
    return ('<div class="yas-secici" data-yas style="margin:14px 0 0;padding:14px 16px;border:1px solid #e3e7eb;border-radius:14px;background:#f7f9fa">'
            '<p style="margin:0 0 8px;font-weight:700">Çocuğunuz kaç yaşında?</p>'
            '<div role="radiogroup" aria-label="Çocuğunuzun yaşı" style="display:flex;flex-wrap:wrap;gap:8px">%s</div>'
            '<ul style="margin:10px 0 8px;padding-left:18px;font-size:14.5px;color:#34404a">%s</ul>'
            '<a class="btn btn-wa" data-yas-wa href="%s" target="_blank" rel="noopener">%s<span>WhatsApp’tan bilgi alın</span></a>'
            '<script>(function(){var r=document.currentScript.parentNode,a=r.querySelector("[data-yas-wa]"),B="%s",L=r.querySelectorAll("[data-yas-b]");'
            'r.addEventListener("change",function(e){if(!e.target||e.target.name!=="yas")return;var v=e.target.value;'
            'for(var i=0;i<L.length;i++)L[i].style.display=L[i].getAttribute("data-yas-b")===v?"":"none";'
            'a.href="https://wa.me/%s?text="+encodeURIComponent(B+" Çocuğum "+v+" yaşında.");});})();</script></div>') % (o, b, wa(m), ICON['wa'], m, WA_NUM)
SON_CTA = {'/cayyolu-psikolog-fiyatlari/': ('Güncel ücreti telefonda öğrenin', 'Merhaba, görüşme ücretleri hakkında bilgi almak istiyorum.'),
           '/cayyolu-cift-terapisi/': ('Eşiniz gelmek istemese de tek başınıza başlayabilirsiniz', 'Merhaba, çift terapisi hakkında bilgi almak istiyorum.'),
           '/cayyolu-aile-terapisi/': ('Aile içi iletişim için ilk adımı birlikte atalım', 'Merhaba, aile terapisi hakkında bilgi almak istiyorum.')}

def inline_cta(msg='Merhaba, randevu bilgisi almak istiyorum.', title='Randevu için hemen ulaşın'):
    return '<aside class="inline-cta"><p><strong>%s</strong>Telefon her gün 09:00–22:00 · Yaşamkent ofisi · Ücretsiz otopark</p><div class="btn-row">%s%s</div></aside>' % (
        esc(title), btn_call(), btn_wa(msg))

def with_mid_cta(body, expert=None):
    """Uzun yazılarda metnin ortasına randevu kutusu ekler."""
    idx = [m.start() for m in re.finditer(r'<h2>', body)]
    if len(idx) < 3:
        return body
    msg = ('Merhaba, %s ile görüşme için randevu bilgisi almak istiyorum.' % expert['name']) if expert else 'Merhaba, randevu bilgisi almak istiyorum.'
    k = idx[len(idx) // 2]
    return body[:k] + inline_cta(msg) + body[k:]

def head(title, desc, path, extra_ld='', og_img='/assets/img/opt/og-1200.webp', noindex=False, preload=''):
    canon = SITE + path
    robots = 'noindex, follow' if noindex else 'index, follow, max-image-preview:large'
    return '''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/outfit-latin-357083.woff2" crossorigin><link rel="preload" as="font" type="font/woff2" href="/assets/fonts/nunito-sans-latin-2a8836.woff2" crossorigin><link rel="preload" as="font" type="font/woff2" href="/assets/fonts/outfit-latin-ext-35e12d.woff2" crossorigin><link rel="preload" as="font" type="font/woff2" href="/assets/fonts/nunito-sans-latin-ext-a9a069.woff2" crossorigin>
<script>/* GTM ertelenir: ziyaretçinin ilk dokunuşu/tuşu ya da sayfa yüklendikten 4 sn sonra yüklenir. Dönüşümler gtag (AW) ile anında sayılır. */
(function(w,d,i){w.dataLayer=w.dataLayer||[];var y=0;function f(){if(y)return;y=1;w.dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});var j=d.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;d.head.appendChild(j);}['pointerdown','keydown','touchstart','wheel'].forEach(function(e){w.addEventListener(e,f,{once:true,passive:true})});w.addEventListener('load',function(){setTimeout(f,4000)});})(window,document,'%(gtm)s');</script>
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="%(robots)s">
<link rel="canonical" href="%(canon)s">
<meta property="og:locale" content="tr_TR">
<meta property="og:type" content="website">
<meta property="og:site_name" content="%(brand)s">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canon)s">
<meta property="og:image" content="%(site)s%(og)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#14264A">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
%(preload)s<style>%(css)s</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-11469933181"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','AW-11469933181',{url_passthrough:true});</script>
<script src="/assets/js/ads-conversion.js?v=8" defer></script>
<script src="/assets/js/site.js?v=%(v)s" defer></script>
<script>window.PUSULA_CFG={site:'cayyolu',foto:'/assets/img/opt/psikolog-rojin-nazik-720.webp',heroSecici:'.pu-yer'};</script>
<script src="/assets/js/pusula.js?v=13" defer></script>
%(ld)s
</head>''' % {'gtm': GTM, 'title': esc(title), 'desc': esc(desc), 'robots': robots, 'canon': canon, 'brand': esc(BRAND),
              'site': SITE, 'og': og_img, 'v': ASSET_V, 'ld': extra_ld, 'css': site_css(), 'preload': preload}

_CSS = None
def site_css():
    """assets/css/site.css küçültülüp her sayfaya gömülür (PageSpeed: oluşturmayı engelleyen istek kalmasın).
    Düzenlenecek yer yine assets/css/site.css; build.py her çalıştığında sayfalara yeniden gömülür."""
    global _CSS
    if _CSS is None:
        # Fontlar kendi sunucumuzdan (Google Fonts'a bağlantı yok; yalnız latin + latin-ext, font-display: swap)
        css = open(os.path.join(ROOT, 'assets', 'fonts', 'fonts.css'), encoding='utf-8').read() + '\n' + open(os.path.join(ROOT, 'assets', 'css', 'site.css'), encoding='utf-8').read()
        css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
        css = re.sub(r'\s+', ' ', css)
        css = re.sub(r'\s*([{};,>])\s*', r'\1', css)
        _CSS = css.replace(';}', '}').strip()
    return _CSS

def nav_html(current):
    svc_links = ''.join('<a href="%s">%s</a>' % (p, esc('Çayyolu ' + t)) for p, t in FOCUS[:3]) + ''.join('<a href="%s">%s</a>' % (p, esc(t)) for p, t, _, _ in SERVICES)
    exp_links = ''.join('<a href="%s">%s</a>' % (e['path'], esc(e['name'])) for e in EXPERTS)
    def cur(p): return ' aria-current="page"' if current == p else ''
    return '''<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=%(gtm)s" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<a class="skip" href="#icerik">İçeriğe geç</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="logo" href="/" aria-label="%(brand)s ana sayfa">
      <span class="logo-mark" aria-hidden="true">RN</span>
      <span class="logo-text"><b>RN Psikoloji</b><small>Çayyolu Şubesi</small></span>
    </a>
    <nav class="main-nav" aria-label="Ana menü" id="ana-menu">
      <div class="nav-group"><a href="/uzmanlarimiz/"%(c_u)s>Uzmanlarımız</a><div class="nav-drop">%(exp)s</div></div>
      <div class="nav-group"><a href="/#hizmetler">Hizmetler</a><div class="nav-drop">%(svc)s</div></div>
      <a href="/basinda-biz/"%(c_b)s>Basında Biz</a>
      <a href="/blog/"%(c_bl)s>Blog</a>
      <a href="/iletisim/"%(c_i)s>İletişim</a>
    </nav>
    <div class="header-cta">
      <a class="header-phone" href="tel:%(raw)s" aria-label="Ara: %(phone)s">%(ic)s<span>%(phone)s</span></a>
      <a class="header-phone header-wa" href="%(hwa)s" target="_blank" rel="noopener" aria-label="WhatsApp'tan yazın">%(waic)s<span>WhatsApp'tan yazın</span></a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="ana-menu" aria-label="Menüyü aç"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<main id="icerik">''' % {'gtm': GTM, 'brand': esc(BRAND), 'exp': exp_links, 'svc': svc_links, 'hwa': wa('Merhaba, randevu bilgisi almak istiyorum.'), 'waic': ICON['wa'], 'raw': PHONE_RAW,
                         'phone': PHONE, 'ic': ICON['phone'], 'c_u': cur('/uzmanlarimiz/'), 'c_b': cur('/basinda-biz/'),
                         'c_bl': cur('/blog/'), 'c_i': cur('/iletisim/')}

def footer_html():
    svc = ''.join('<li><a href="%s">%s</a></li>' % (p, esc(t)) for p, t, _, _ in SERVICES[:7])
    exp = ''.join('<li><a href="%s">%s</a></li>' % (e['path'], esc(e['name'])) for e in EXPERTS)
    return '''</main>
<section class="cta-band">
  <div class="wrap cta-band-inner">
    <div class="imza"><img class="imza-foto" src="/assets/img/rojin-imza.webp" width="96" height="96" alt="Psikolog Rojin Nazik" loading="lazy" decoding="async"><div><p class="eyebrow light">İlk adım</p><h2>Randevu ve bilgi için bize ulaşın.</h2><p>Kurucumuz Psikolog Rojin Nazik ve ekibi · Yaşamkent ofisi · Ücretsiz otopark · Hafta sonu ve akşam dahil her gün 09:00–22:00</p><p class="imza-not">Telefonu Selda Hanım açar. Aramanız sizi randevuya bağlamaz.</p></div></div>
    <div class="imza-cta"><div class="btn-row">%(call)s%(wa)s</div><a class="imza-vcf" href="/rn-psikoloji-cayyolu.vcf" download>Numarayı rehberinize kaydedin</a></div>
  </div>
</section>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div class="footer-brand">
      <a class="logo logo-light" href="/"><span class="logo-mark" aria-hidden="true">RN</span><span class="logo-text"><b>RN Psikoloji</b><small>Çayyolu Şubesi</small></span></a>
      <p>Çayyolu, Ümitköy, Konutkent, Yaşamkent ve İncek'e yakın ofisimizde yüz yüze psikolojik danışmanlık.</p>
      <p class="footer-note">RN Psikoloji Çayyolu şubesinde çalışan uzmanlar klinik tanı veya tedavi hizmeti vermez; günlük yaşamda karşılaşılan zorluklar karşısında psikolojik destek ve danışmanlık hizmeti sunar. Tanı gerektiren durumlarda psikiyatriste yönlendirme yapılır.</p>
    </div>
    <div><h3>Uzmanlarımız</h3><ul>%(exp)s</ul><h3 class="mt">Bölgeler</h3><ul>%(areas)s</ul><h3 class="mt">Kurumsal</h3><ul><li><a href="/hakkimizda/">Hakkımızda</a></li><li><a href="/basinda-biz/">Basında Biz</a></li><li><a href="/kitaplarimiz/">Kitaplarımız</a></li><li><a href="/konferanslar/">Konferanslar</a></li><li><a href="/galeri/">Galeri</a></li><li><a href="/randevu-sik-sorulan-sorular/">Sık sorulan sorular</a></li><li><a href="/blog/">Blog</a></li></ul></div>
    <div><h3>Hizmetler</h3><ul>%(svc)s</ul><h3 class="mt">Çayyolu'nda</h3><ul>%(focus)s</ul><h3 class="mt">Ebeveynler için</h3><ul><li><a href="/cocugum-arkadas-edinemiyor/">Çocuğum arkadaş edinemiyor</a></li><li><a href="/ergen-cocuk-odasindan-cikmiyor/">Ergen odasından çıkmıyor</a></li><li><a href="/ogretmen-psikologa-gotur-dedi/">Öğretmen &quot;psikoloğa götür&quot; dedi</a></li><li><a href="/ortak-yazili-sinav-kaygisi/">Ortak yazılı sınav kaygısı</a></li><li><a href="/ergen-psikologa-gitmek-istemiyor/">Ergen psikoloğa gitmek istemiyor</a></li><li><a href="/cocugum-tirnak-yiyor/">Çocuğum tırnak yiyor</a></li></ul></div>
    <div><h3>İletişim</h3>
      <p class="footer-line">%(pin)s<span>%(addr)s</span></p>
      <p class="footer-line">%(phone_ic)s<a href="tel:%(raw)s">%(phone)s</a></p>
      <p class="footer-line">%(clock)s<span>Pazartesi – Pazar · 09:00 – 22:00</span></p>
      <p class="footer-line">%(ig)s<span>Psikolog Rojin Nazik: <a href="https://www.instagram.com/psikologrojinnazik/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.youtube.com/@psikologrojinnazik" target="_blank" rel="noopener">YouTube</a> · <a href="https://www.tiktok.com/@psikologrojinnazik" target="_blank" rel="noopener">TikTok</a></span></p>
      <p class="footer-line"><a href="https://www.instagram.com/rnpsikoloji/" target="_blank" rel="noopener">RN Psikoloji Instagram</a> · <a href="https://www.linkedin.com/company/rn-psikoloji" target="_blank" rel="noopener">LinkedIn</a></p>
      <p class="footer-line"><a href="mailto:%(email)s">%(email)s</a></p>
      <a class="text-link light" href="%(dir)s" target="_blank" rel="noopener">Yol tarifi al %(arrow)s</a>
    </div>
  </div>
  <p class="wrap" style="margin:0 auto 10px;font-size:13px;opacity:.8">Kendinizin ya da bir başkasının güvenliği için acil bir durum varsa 112'yi arayın.</p>
  <div class="wrap footer-bottom"><span>© 2026 %(brand)s · <a href="/kvkk/">KVKK</a> · <a href="/gizlilik/">Gizlilik</a></span><span><a href="https://www.psikologrojinnazik.com/" target="_blank" rel="noopener">psikologrojinnazik.com</a> · <a href="https://psikologeliferdogan.com/" target="_blank" rel="noopener">Psikolog Elif Erdoğan</a> · <a href="https://www.psikologunubul.com.tr/" target="_blank" rel="noopener">Psikoloğunu Bul</a></span></div>
</footer>
<div class="sticky-bar" role="navigation" aria-label="Hızlı iletişim">%(call2)s%(wa2)s</div>
</body>
</html>''' % {'call': btn_call(), 'wa': btn_wa(), 'svc': svc, 'exp': exp, 'pin': ICON['pin'], 'addr': esc(ADDR),
              'phone_ic': ICON['phone'], 'raw': PHONE_RAW, 'phone': PHONE, 'clock': ICON['clock'], 'ig': ICON['ig'],
              'igu': IG_ROJIN, 'email': EMAIL, 'dir': DIR_URL, 'arrow': ICON['arrow'], 'brand': esc(BRAND),
              'call2': btn_call('Hemen Ara', 'sb-call'), 'wa2': btn_wa(label='WhatsApp', cls='sb-wa'),
              'areas': ''.join('<li><a href="%s">%s Psikolog</a></li>' % (p, esc(a)) for a, p in AREAS),
              'focus': ''.join('<li><a href="%s">Çayyolu %s</a></li>' % (p, esc(t)) for p, t in FOCUS)}

def office_card(compact=False):
    return '''<div class="office-card">
  <div class="office-info">
    <p class="eyebrow">Ofisimiz</p>
    <h2 class="office-title">Yaşamkent / Çayyolu</h2>
    <p class="office-line">%(pin)s<span>%(addr)s</span></p>
    <p class="office-line">%(clock)s<span><b>Pazartesi – Pazar</b> · 09:00 – 22:00, randevulu görüşme</span></p>
    <p class="office-line">%(car)s<span>Ücretsiz otopark mevcut</span></p>
    <p class="office-near">Çayyolu, Ümitköy, Konutkent, İncek ve Alacaatlı'ya yakın.</p>
    <div class="btn-row">
      <a class="btn btn-line" href="%(dir)s" target="_blank" rel="noopener">%(pin)s<span>Yol Tarifi</span></a>
      %(wa)s
    </div>
  </div>
</div>''' % {'pin': ICON['pin'], 'addr': esc(ADDR), 'clock': ICON['clock'], 'car': ICON['car'], 'dir': DIR_URL,
             'wa': btn_wa('Merhaba, Yaşamkent ofisiniz için randevu bilgisi almak istiyorum.', 'Randevu Bilgisi Al')}

def expert_cards(exclude=None):
    out = []
    for e in EXPERTS:
        if e['path'] == exclude: continue
        feat = ' expert-card--feature' if e['path'] == '/psikolog-rojin-nazik/' and not exclude else ''
        photo = opt(e['img'], 720, name=re.sub(r'[^a-z]+', '-', e['path'].strip('/')))
        ig = ('<a class="expert-ig" href="%s" target="_blank" rel="noopener">%s<span>%s</span></a>' % (e['ig'], ICON['ig'], e['ig_handle'])) if e['ig'] else ''
        out.append('''<article class="expert-card%(feat)s">
  <a class="expert-photo" href="%(path)s">%(img)s</a>
  <div class="expert-body">
    <p class="expert-role">%(role)s</p>
    <h3><a href="%(path)s">%(name)s</a></h3>
    <p class="expert-areas">%(areas)s</p>
    <div class="expert-actions"><a class="btn btn-line btn-sm" href="%(path)s" aria-label="%(name)s profilini incele">Profili İncele</a>%(wa)s</div>
    %(ig)s
  </div>
</article>''' % {'feat': feat, 'path': e['path'], 'img': img(photo, e['name']), 'role': esc(e['role']), 'name': esc(e['name']),
                 'areas': esc(e['areas']), 'ig': ig,
                 'wa': btn_wa('Merhaba, %s ile görüşme için randevu bilgisi almak istiyorum.' % e['name'], 'Randevu', 'btn btn-wa btn-sm')})
    return '<div class="expert-grid">%s</div>' % ''.join(out)

def service_cards():
    return '<div class="svc-grid">' + ''.join('''<a class="svc-card" href="%s"><span class="svc-tag">%s</span><h3>%s</h3><p>%s</p><span class="svc-more">Detaylı bilgi %s</span></a>''' % (
        p, esc(tag), esc(t), esc(d), ICON['arrow']) for p, t, d, tag in SERVICES) + '</div>'

FAQS = [
    ('İlk görüşme nasıl ilerliyor?', 'Telefon veya WhatsApp üzerinden ulaşırsınız; uygun uzman, gün ve saat birlikte belirlenir. Yaklaşık 50 dakika süren ilk görüşmede başvuru nedeniniz, beklentileriniz ve yaşam öykünüz dinlenir; ardından size uygun görüşme planı oluşturulur.'),
    ('Ofisiniz nerede?', 'Ofisimiz Yaşamkent\'te, Konutkent Dumlupınar Bulvarı No:399 Kat:28 Daire:121 adresindedir. Çayyolu, Ümitköy, Konutkent, İncek ve Alacaatlı\'ya yakındır; ücretsiz otopark vardır.'),
    ('Hangi gün ve saatlerde görüşme yapılıyor?', 'Görüşmeler Pazartesi – Pazar 09:00 – 22:00 saatleri arasında randevu ile yapılır.'),
    ('Hangi uzmanla görüşeceğime nasıl karar verebilirim?', 'Başvuru nedeninizi kısaca paylaşmanız yeterli; çocuk, ergen, yetişkin veya çift görüşmesi olmasına göre size uygun uzman önerilir. Belirli bir uzmanla görüşmek isterseniz bunu telefonda söylemeniz yeterli. İki uzmanımız da yüz yüze ve online görüşme yapar; ücret görüşme türüne ve uzmana göre değişebilir, telefonda net olarak söylenir. Profilleri <a href="/uzmanlarimiz/">Uzmanlarımız</a> sayfasında inceleyebilirsiniz.'),
    ('Seanslar ne kadar sürer?', 'Bireysel görüşmeler genellikle 45–50 dakika, çift ve aile görüşmeleri 60–90 dakika, çocuk görüşmeleri yaşa göre yaklaşık 45 dakika sürer. İlk görüşme yaklaşık 50 dakikadır.'),
    ('Ücret bilgisine nasıl ulaşabilirim?', 'Güncel ücret bilgisini WhatsApp\'tan yazarak ya da <a href="tel:%s">%s</a> numarasını arayarak öğrenebilirsiniz.' % (PHONE_RAW, PHONE)),
    ('Randevumu nasıl değiştirebilirim?', 'Randevu değişikliği için WhatsApp\'tan yazabilir ya da <a href="tel:%s">%s</a> numarasını arayabilirsiniz.' % (PHONE_RAW, PHONE)),
]

def faq_html(faqs=FAQS):
    # Uzman onaylı sorularda cevabın altına "Uzman kontrolü" satırı (uzman_sss.py)
    return '<div class="faq">' + ''.join('<details><summary>%s</summary><div class="faq-a"><p>%s</p>%s</div></details>' % (esc(q), a, UZMAN_SATIRI if q in UZMAN_SORULARI else '') for q, a in faqs) + '</div>'

def faq_ld(faqs=FAQS):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': plain(a)}} for q, a in faqs]}

def business_ld():
    return {'@type': 'MedicalBusiness', '@id': SITE + '/#isletme', 'name': 'RN Psikoloji Çayyolu Şubesi', 'alternateName': BRAND, 'url': SITE + '/', 'parentOrganization': {'@type': 'MedicalBusiness', '@id': 'https://www.psikologrojinnazik.com/#rn-psikoloji', 'name': 'RN Psikoloji Danışmanlık Merkezi', 'url': 'https://www.psikologrojinnazik.com/'}, 'telephone': PHONE_RAW,
            'email': EMAIL, 'image': SITE + '/assets/img/opt/og-1200.webp', 'priceRange': '₺₺',
            'address': {'@type': 'PostalAddress', 'streetAddress': 'Konutkent, Dumlupınar Blv. No:399 Kat:28 Daire:121',
                        'addressLocality': 'Çankaya', 'addressRegion': 'Ankara', 'postalCode': '06810', 'addressCountry': 'TR'},
            'geo': {'@type': 'GeoCoordinates', 'latitude': GEO[0], 'longitude': GEO[1]},
            'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'], 'opens': '09:00', 'closes': '22:00'}],
            'areaServed': ['Çayyolu', 'Ümitköy', 'Yaşamkent', 'Konutkent', 'İncek', 'Beysukent', 'Alacaatlı', 'Bilkent', 'Eryaman', 'Ankara'],
            'sameAs': [CAY_CID, RN_IG, RN_LI, IG_ROJIN], 'hasMap': CAY_CID,
            'founder': {'@type': 'Person', '@id': 'https://www.psikologrojinnazik.com/#rojin-nazik', 'name': 'Rojin Nazik', 'jobTitle': 'Psikolog ve Aile Danışmanı', 'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'İstanbul Arel Üniversitesi', 'department': 'Psikoloji'}, {'@type': 'CollegeOrUniversity', 'name': 'İstanbul Üniversitesi'}], 'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'name': 'Psikoloji lisans', 'credentialCategory': 'degree', 'recognizedBy': {'@type': 'CollegeOrUniversity', 'name': 'İstanbul Arel Üniversitesi'}}, {'@type': 'EducationalOccupationalCredential', 'name': 'Aile Danışmanlığı eğitimi', 'credentialCategory': 'certificate', 'recognizedBy': {'@type': 'CollegeOrUniversity', 'name': 'İstanbul Üniversitesi'}}],
                        'url': SITE + '/psikolog-rojin-nazik/', 'sameAs': ROJIN_SAMEAS},
            'employee': [{'@type': 'Person', '@id': 'https://psikologeliferdogan.com/#elif-erdogan', 'name': 'Elif Erdoğan', 'jobTitle': 'Psikolog', 'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Başkent Üniversitesi', 'department': 'Psikoloji'}, 'url': SITE + '/psikolog-elif-erdogan/',
                          'sameAs': ['https://psikologeliferdogan.com/', IG_ELIF]}]}

def ld(*objs):
    return '<script type="application/ld+json">%s</script>' % json.dumps({'@context': 'https://schema.org', '@graph': list(objs)}, ensure_ascii=False)

def breadcrumb(items):
    lis = ''.join(('<li><a href="%s">%s</a></li>' % (p, esc(t))) if p else ('<li aria-current="page">%s</li>' % esc(t)) for t, p in items)
    data = {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t, **({'item': SITE + p} if p else {})} for i, (t, p) in enumerate(items)]}
    return '<nav class="crumbs" aria-label="Sayfa yolu"><ol>%s</ol></nav>' % lis, data

# Kurucu Psikolog Rojin Nazik'in klinik gözlemleri (2026-10-07, Rojin Nazik'in kendi notlarından; Rojin sitesindeki
# alıntılarla aynı anlamda, farklı cümlelerle aktarılır ki iki site birbirinin kopyası görünmesin)
GOZLEM = {
 '/cayyolu-cift-terapisi/': ('Çift görüşmelerinde sık karşılaşılan durum', "Kurucumuz Psikolog Rojin Nazik'e göre çiftler çoğunlukla “konuşamıyoruz” ya da “hep aynı kavgayı ediyoruz” diyerek başvuruyor. Seanslarda ise asıl meselenin konuşamamak değil, bugünkü küçük bir tartışmanın geçmişte birikmiş kırgınlıklara bağlanması olduğu görülüyor: Tepkinin altında çoğu zaman uzun süredir duyulmadığını hissetmek yatıyor."),
 '/cayyolu-cocuk-psikologu/': ('Ebeveynlerin sık kaçırdığı işaret', "Psikolog Rojin Nazik, ebeveynlerin çoğunlukla çocuğun davranışına odaklandığını, davranışın neyi anlatmaya çalıştığının ise geri planda kaldığını gözlemliyor. “Söz dinlemiyor” ya da “çok öfkeli” diye başlayan görüşmelerde belirleyici soru, davranışın ne zaman arttığı ve çocuğun o dönemde neler yaşadığı oluyor; çocuk bazen söyleyemediğini davranışıyla anlatıyor."),
 '/kaygi-sorunlari/': ('Kaygıda değişim nereden başlıyor?', "Psikolog Rojin Nazik'in gözlemine göre önemli değişimlerden biri, kişinin kaygıyla savaşmayı bırakıp kendi düşünce, beden ve davranış döngüsünü tanımaya başlamasıyla geliyor. Kaçınılan durumların ve güvende hissetmek için geliştirilen küçük alışkanlıkların kaygıyı nasıl sürdürdüğünü fark etmek bu sürecin önemli bir parçası; her danışanın döngüsü farklı olduğu için çalışma o kişiye özgü yapıyı anlamakla başlıyor."),
 '/bosanma-sonrasi-danismanlik/': ('Boşanma sürecinde en zor dönem', "Psikolog Rojin Nazik, boşanan kişilerin yalnızca eşlerinden değil, birlikte hayal ettikleri gelecekten de ayrıldığını vurguluyor. Karar verilmiş olsa bile “doğru mu yaptım?” sorgulaması sık başlıyor; bu yüzden en zor dönem çoğu zaman karar öncesi değil, kararın ardından gelen belirsizlik ve hayatı yeniden düzenleme süreci oluyor."),
 '/ilk-terapi-seansi-rehberi/': ('İlk görüşmeden önce en sık çekince', "Psikolog Rojin Nazik'e göre ilk kez gelenlerin en sık kaygısı “Ne anlatacağım, nereden başlayacağım?” sorusu. Kimi her şeyi sırayla ve düzgün anlatması gerektiğini düşünüyor, kimi yargılanmaktan çekiniyor; görüşme ilerledikçe bunun bir sınav ya da performans olmadığını fark edenler çok daha rahat konuşabiliyor."),
}

def gozlem_html(path):
    h, t = GOZLEM[path]
    return ('<aside class="gozlem" style="margin:26px 0;padding:18px 20px;border-radius:16px;background:#F3F6FB;border-left:4px solid #14264A">'
            '<p style="margin:0 0 8px;font-weight:700">Uzman gözlemi · %s</p><p style="margin:0;line-height:1.7">%s</p>'
            '<p style="margin:10px 0 0;font-size:14px;opacity:.8"><a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a> · RN Psikoloji kurucusu, Psikolog ve Aile Danışmanı</p></aside>') % (esc(h), esc(t))

def semt_notlari_html(path):
    out = []
    for who, h, t in SEMT_NOTLARI[path]:
        name, url, role = UZMAN[who]
        out.append('<aside class="gozlem uzman-notu" style="margin:22px 0;padding:18px 20px;border-radius:16px;background:#F3F6FB;border-left:4px solid #14264A">'
                   '<p style="margin:0 0 8px;font-weight:700">%s\'in notu · %s</p><blockquote style="margin:0;line-height:1.7;font-style:italic">“%s”</blockquote>'
                   '<p style="margin:10px 0 0;font-size:14px;opacity:.85"><a href="%s">%s</a> · %s</p></aside>' % (esc(name), esc(h), esc(t), url, esc(name), esc(role)))
    return '<div class="uzman-notlari">%s</div>' % ''.join(out)

def merkez_notu_html(path):
    h, t = MERKEZ_NOTLARI[path]
    return ('<aside class="gozlem merkez-notu" style="margin:24px 0;padding:18px 20px;border-radius:16px;background:#F3F6FB;border-left:4px solid #14264A">'
            '<p style="margin:0 0 4px;font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#566179">RN Psikoloji Çayyolu · uzman gözlemi</p>'
            '<h2 style="margin:0 0 10px;font-size:20px;line-height:1.35">%s</h2>'
            '<blockquote style="margin:0;line-height:1.7;font-style:italic">“%s”</blockquote>'
            '<p style="margin:10px 0 0;font-size:14px;opacity:.85"><a href="/uzmanlarimiz/">RN Psikoloji Çayyolu uzman ekibi</a> · Yaşamkent ofisi</p></aside>') % (esc(h), esc(t))

def wa_konu_mesaji(path):
    """Sayfa yolundan konu çıkarır; WhatsApp'ta kişi ne için yazdığını yeniden anlatmak zorunda kalmasın."""
    p = path
    if 'bosanma' in p: k = "boşanma sonrası danışmanlık için"
    elif 'evlilik-oncesi' in p: k = "evlilik öncesi danışmanlık için"
    elif any(x in p for x in ('cift', 'evlilik', 'iliski', 'aldatil', 'kiskanc')): k = "çift terapisi için"
    elif 'ergen' in p and 'cocuk' not in p: k = "ergen çocuğum için"
    elif any(x in p for x in ('cocuk', 'oyun-terapisi', 'okul', 'bebek')): k = "çocuğum için"
    elif 'aile' in p or 'ebeveyn' in p: k = "aile görüşmesi için"
    elif 'online' in p or 'yurt-disi' in p: k = "online görüşme için"
    elif any(x in p for x in ('kaygi', 'panik', 'anksiyete', 'fobi')): k = "kaygı konusunda görüşme için"
    elif 'yetiskin' in p or 'bireysel' in p: k = "bireysel görüşme için"
    else: return "Merhaba, Çayyolu'ndaki ofisiniz için randevu bilgisi almak istiyorum."
    if k == "online görüşme için":
        return "Merhaba, online görüşme için bilgi almak istiyorum."
    return "Merhaba, Çayyolu'nda %s randevu bilgisi almak istiyorum." % k

def write(path, content):
    if path in NOINDEX_SAYFA:
        content = content.replace('content="index, follow, max-image-preview:large"', 'content="noindex, follow"')
    if path in MERKEZ_NOTLARI and 'merkez-notu' not in content:
        a = content.find('<article')
        if a >= 0:
            h2s = [i for i in range(a, len(content)) if content.startswith('<h2', i)][:2]
            if path in MERKEZ_ERKEN and h2s: yer = h2s[0]  # sayfa genel bilgiyle başlıyorsa gözlem en başa
            elif len(h2s) == 2: yer = h2s[1]
            else:
                yer = content.find('<h2>Sık sorulan sorular</h2>', a)
                if yer < 0: yer = content.find('</article>', a)
            if yer >= 0: content = content[:yer] + merkez_notu_html(path) + content[yer:]
    if path in SEMT_NOTLARI and 'uzman-notu' not in content:
        a = content.find('<article')
        h2s = [i for i in range(a, len(content)) if content.startswith('<h2', i)][:2] if a >= 0 else []
        if len(h2s) == 2:
            content = content[:h2s[1]] + semt_notlari_html(path) + content[h2s[1]:]
    if path in GOZLEM and 'class="gozlem"' not in content:
        for anchor in ('<h2>Sık sorulan sorular</h2>', '</article>'):
            if anchor in content:
                content = content.replace(anchor, gozlem_html(path) + anchor, 1); break
    # Fiyat sayfası: ilk ekranda ücreti telefona yönlendiren net çağrı (rakam yok) (2026-12-28)
    if path == '/cayyolu-psikolog-fiyatlari/' and 'class="ucret-tel"' not in content:
        _i = content.find('<div class="btn-row hero-btns">')
        if _i >= 0:
            content = (content[:_i] + '<p class="ucret-tel" style="margin:4px 0 10px;font-size:16px"><strong>Güncel ücreti telefonda öğrenin.</strong> Görüşme türüne göre bilgiyi birkaç dakikada verelim.</p>'
                       + content[_i:].replace('<span>Hemen Ara · 0552 418 79 73</span>', '<span>Güncel ücreti sorun · 0552 418 79 73</span>', 1))
    # Kaygı sayfası: telefonda konuşmak zor gelen için yazılı seçenek (2026-12-29)
    if path == '/kaygi-sorunlari/' and 'data-kaygi-wa' not in content:
        _i = content.find('<div class="btn-row hero-btns">')
        if _i >= 0:
            _j = content.find('</div>', _i) + 6
            content = content[:_j] + '<p data-kaygi-wa style="margin:8px 0 0;font-size:14.5px;color:#5b6470">Telefonda konuşmak zor geliyorsa WhatsApp’tan yazabilirsiniz; Selda Hanım size yazılı olarak da dönebilir.</p>' + content[_j:]
    # WhatsApp hazır mesajı sayfa konusuna göre (genel mesaj yerine; numara ve olay aynı) — ana sayfa (kural E) hariç (2026-12-28)
    if path != '/':
        _genel = quote('Merhaba, randevu bilgisi almak istiyorum.')
        if _genel in content:
            content = content.replace(_genel, quote(wa_konu_mesaji(path)))
    dest = os.path.join(ROOT, path.strip('/'), 'index.html') if path != '/' else os.path.join(ROOT, 'index.html')
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w', encoding='utf-8').write(content)

# ---------------------------------------------------------------- sayfa şablonları
def side_card(expert=None):
    if expert:
        ig = '<a class="text-link" href="%s" target="_blank" rel="noopener">%s %s</a>' % (expert['ig'], ICON['ig'], expert['ig_handle']) if expert['ig'] else ''
        who = '<p class="side-who">%s ile görüşmek için</p>' % esc(expert['name'])
        msg = 'Merhaba, %s ile görüşme için randevu bilgisi almak istiyorum.' % expert['name']
    else:
        ig = ''; who = '<p class="side-who">Randevu ve bilgi için</p><p class="side-trust">Kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>: 2014’ten beri psikolog · 3 kitap · CNN Türk, Milliyet ve Sabah\'ta uzman konuk</p>'; msg = 'Merhaba, randevu bilgisi almak istiyorum.'
    return '''<aside class="side-card">
  %(who)s
  <a class="side-phone" href="tel:%(raw)s">%(phone)s</a>
  %(open)s
  <div class="btn-col">%(call)s%(wa)s</div>
  <p class="office-line small">%(pin)s<span>Yaşamkent ofisi · Pazartesi – Pazar 09:00 – 22:00</span></p>
  <a class="text-link" href="%(dir)s" target="_blank" rel="noopener">Yol tarifi al %(arrow)s</a>
  %(ig)s
</aside>''' % {'who': who, 'raw': PHONE_RAW, 'phone': PHONE, 'open': OPEN_STATUS, 'call': btn_call('Hemen Ara'), 'wa': btn_wa(msg),
               'pin': ICON['pin'], 'dir': DIR_URL, 'arrow': ICON['arrow'], 'ig': ig}

def article_page(rec, body_html, crumbs, kicker='', expert=None, lead='', hero_img=None, extra_after='', extra_ld=None, desc=None, title_tag=None):
    title = rec['title']
    if expert and expert.get('ig') == IG_ROJIN: extra_after = IG_BANT + extra_after  # 13 Ara: Rojin Nazik sayfasında Instagram bandı
    bc_html, bc_ld = breadcrumb(crumbs)
    lds = [business_ld(), bc_ld]
    if rec.get('type') == 'post':
        lds.append({'@type': 'BlogPosting', 'headline': title, 'datePublished': rec['date'], 'dateModified': rec.get('modified') or rec['date'],
                    'author': {'@type': 'Organization', 'name': BRAND}, 'mainEntityOfPage': SITE + rec['path']})
    if extra_ld: lds.extend(extra_ld)
    d = ACIKLAMA.get(rec.get('path')) or desc or rec.get('seo_desc') or plain(body_html, 155)
    tt = title_tag or rec.get('seo_title') or (title if len(title) > 42 else '%s | %s' % (title, BRAND))
    hero_fig = ('<figure class="article-hero-img">%s</figure>' % img(hero_img, title, eager=True)) if hero_img else ''
    # Sorumlu uzman (E-E-A-T): içerik RN Psikoloji kurucusu Psikolog Rojin Nazik'in sorumluluğunda yayımlanır
    resp = 'Sorumlu uzman: <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>, RN Psikoloji kurucusu'
    if rec.get('type') == 'post':
        meta = '<p class="article-meta">%s · %s</p>' % (resp, fmt_date(rec.get('modified') or rec['date']))
    elif rec.get('landing'):
        meta = '<p class="article-meta">%s · Son güncelleme: %s</p>' % (resp, fmt_date(rec.get('modified') or rec['date']))
    else:
        meta = ''
    if rec.get('type') == 'post' or rec.get('landing'):
        lds.append({'@type': 'WebPage', '@id': SITE + rec['path'] + '#sayfa', 'url': SITE + rec['path'], 'inLanguage': 'tr-TR',
                    'dateModified': rec.get('modified') or rec['date'],
                    'accountablePerson': {'@type': 'Person', '@id': 'https://www.psikologrojinnazik.com/#rojin-nazik', 'name': 'Rojin Nazik', 'jobTitle': 'Psikolog ve Aile Danışmanı',
                                          'url': SITE + '/psikolog-rojin-nazik/', 'sameAs': ROJIN_SAMEAS}})
    return head(tt, d, rec['path'], ld(*lds)) + nav_html(rec['path']) + '''
<section class="page-hero">
  <div class="wrap">
    %(bc)s
    %(kicker)s
    <h1>%(title)s</h1>
    %(lead)s
    %(meta)s
    <div class="btn-row hero-btns">%(call)s%(wa)s</div>
    %(open)s
  </div>
</section>
<div class="wrap article-layout">
  <article class="prose">%(fig)s%(body)s</article>
  %(side)s
</div>
<div class="wrap"><div class="pu-yer"></div></div>
%(after)s
''' % {'bc': bc_html, 'kicker': ('<p class="eyebrow">%s</p>' % esc(kicker)) if kicker else '', 'title': esc(title),
       'lead': ('<p class="page-lead">%s</p>' % lead) if lead else '', 'meta': meta, 'call': btn_call(),
       'wa': btn_wa(('Merhaba, %s ile görüşme için randevu bilgisi almak istiyorum.' % expert['name']) if expert else 'Merhaba, randevu bilgisi almak istiyorum.'),
       'open': OPEN_ROTA + ('' if rec.get('type') == 'post' or rec.get('path') in SEMT_HARIC else SEMT_SATIR) + (yas_secici() if rec.get('path') in YAS_SAYFALARI else ''), 'fig': hero_fig, 'body': body_html + (inline_cta(SON_CTA[rec['path']][1], SON_CTA[rec['path']][0]) if rec.get('path') in SON_CTA else ''), 'side': side_card(expert), 'after': extra_after} + footer_html()

TR_MONTHS = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
def fmt_date(d):
    try:
        y, m, dd = d.split('-'); return '%d %s %s' % (int(dd), TR_MONTHS[int(m) - 1], y)
    except Exception:
        return d

def related_block(title, cards_html):
    return '<section class="section section-alt"><div class="wrap"><div class="section-head"><h2>%s</h2></div>%s</div></section>' % (esc(title), cards_html)

NOINDEX_SAYFA = {'/kisilik-kavrami/', '/kisilik-oruntuleri-ve-dinamik-yaklasim/', '/kaygili-kacingan-ve-fobik-kisilikler/', '/danisanlar-icin-el-kitabi/'}  # 28 Ara GSC: 3 ayda <10 gösterim → noindex,follow + site haritası dışı
KISILIK = ['/kisilik-kavrami/', '/kisilik-oruntuleri-ve-dinamik-yaklasim/', '/kisilik-orgutlenmesi-duzeyi-bozuklugun-siddeti/', '/kaygili-kacingan-ve-fobik-kisilikler/']
DURAK = set('ve ile bir bu için da de mi mı mu mü ne nasıl nedir neden ki çok daha en gibi olan olarak veya ya her kadar sonra önce sizin size siz çocuğunuz çocuk çocuğun psikolog destek zaman almalı'.split())

def benzer_yazilar(posts, n=3):
    """Her yazı için konuca en yakın n yazı (başlık + özet + metin kelimeleri). Az bağlantı alan
    yazılar hafifçe öne alınır; böylece eski yazılar da "Diğer yazılar" kutularında yer bulur."""
    import math, collections
    def kel(r):
        t = (r['title'] + ' ') * 4 + plain(r['html'], 4000)
        t = html.unescape(t).lower().replace('ı', 'i')
        return collections.Counter(k[:6] for k in re.findall(r'[a-zçğıöşü]{3,}', t) if k not in DURAK)
    K = {r['path']: kel(r) for r in posts}
    df = collections.Counter(k for c in K.values() for k in c)
    N = len(posts)
    def vek(c):
        v = {k: x * math.log(N / df[k]) for k, x in c.items() if df[k] < N * 0.5}
        u = math.sqrt(sum(x * x for x in v.values())) or 1
        return {k: x / u for k, x in v.items()}
    V = {p: vek(c) for p, c in K.items()}
    gelen = collections.Counter()
    sonuc = {}
    for r in posts:
        p = r['path']
        puan = sorted(((sum(x * V[q['path']].get(k, 0) for k, x in V[p].items()) * (1.3 if gelen[q['path']] < 2 else 1.0), q['date'], q)
                       for q in posts if q['path'] != p), key=lambda x: (x[0], x[1]), reverse=True)
        sonuc[p] = [q for _, _, q in puan[:n]]
        for q in sonuc[p]:
            gelen[q['path']] += 1
    return sonuc

def blog_card(rec):
    th = rec.get('thumb') or ''
    if th and os.path.exists(os.path.join(ROOT, th.lstrip('/'))):
        pic = img(opt(th, 640), rec['title'])
    else:
        pic = '<div class="blog-ph" aria-hidden="true"><span>RN</span></div>'
    return '<a class="blog-card" href="%s"><div class="blog-pic">%s</div><div class="blog-body"><p class="blog-date">%s</p><h3>%s</h3><p>%s</p></div></a>' % (
        rec['path'], pic, fmt_date(rec['date']), esc(rec['title']), esc(plain(rec['html'], 120)))

# ---------------------------------------------------------------- özel içerikler
ELIF_BODY = '''
<h2>Psikolog Elif Erdoğan</h2>
<p>Psikolog Elif Erdoğan, RN Psikoloji Çayyolu şubesinde yetişkin, ergen ve çiftlerle yüz yüze görüşmeler yürütür; <a href="https://www.psikologrojinnazik.com/kizilay-psikolog/" target="_blank" rel="noopener">Kızılay ofisinde</a> ve online da görüşme yapar; çocuklarla oyun terapisi yaklaşımıyla çalışır.</p>
<p>Lisans eğitimini Başkent Üniversitesi Psikoloji Bölümü'nde yüksek şeref derecesiyle tamamlamıştır. Bilişsel ve Davranışçı Terapiler alanındaki eğitimlerini DATEM bünyesinde sürdürmüştür. MMPI başta olmak üzere yetişkin ve çocuk değerlendirme araçlarının uygulayıcısıdır.</p>
<h3>Çalışma alanları</h3>
<ul>
<li>Yetişkinlerde kaygı, stres, duygu düzenleme ve tekrarlayan düşünce örüntüleri</li>
<li>Ergenlerde okul, sınav kaygısı, özgüven ve aile içi iletişim</li>
<li>Çift ve ilişki danışmanlığı</li>
<li>Çocuklarla oyun terapisi</li>
<li>Psikolojik test ve değerlendirme</li>
</ul>
<h3>Çalışma yaklaşımı</h3>
<p>Görüşmelerde bilimsel temelli, yapılandırılmış bir süreç izlenir. İlk görüşmede başvuru nedeni ve beklentiler ele alınır; ardından ihtiyaca göre çalışma hedefleri ve uygun yöntemler birlikte belirlenir.</p>
<p>Psikolog Elif Erdoğan'ın kişisel web sitesi: <a href="https://psikologeliferdogan.com/" target="_blank" rel="noopener">psikologeliferdogan.com</a></p>
'''

def section_head(eyebrow, title, lead=''):
    return '<div class="section-head"><p class="eyebrow">%s</p><h2>%s</h2>%s</div>' % (esc(eyebrow), title, ('<p>%s</p>' % lead) if lead else '')

# ---------------------------------------------------------------- ana sayfa
# Ana sayfa rehberi (14 Ekim 2026): WordPress'ten kalan genel "psikolog seçmenin önemi" metni (~670 kelime, sahte madde işaretleri)
# yerine bu merkeze özgü, kısa ve gerçek listeli bölüm. Bilgiler sitenin diğer sayfalarıyla aynı; yeni iddia yok.
HOME_REHBER = """<h2>Çayyolu'nda psikolog seçerken</h2>
<p>Çayyolu psikolog arayışında en çok işe yarayan soru şu: Konum, uzmanlık alanı ve görüşme düzeni size uyuyor mu? RN Psikoloji Çayyolu için bu bilgileri tek yerde topladık.</p>
<h3>Hangi konuda hangi uzman?</h3>
<ul>
<li><a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>: yetişkinlerle bireysel görüşmeler, <a href="/cayyolu-cift-terapisi/">çift ve evlilik</a> görüşmeleri, aile danışmanlığı.</li>
<li><a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a>: <a href="/cayyolu-cocuk-psikologu/">çocuk ve ergen</a> görüşmeleri, oyun terapisi, psikolojik test ve bilişsel davranışçı terapi.</li>
<li>Hangisinin size uygun olduğunu telefonda Selda Hanım ile birlikte belirlersiniz.</li>
</ul>
<h3>Ofis nerede, nasıl gelinir?</h3>
<ul>
<li>Adres: Konutkent, Dumlupınar Bulvarı No:399 Kat:28 Daire:121, Çankaya.</li>
<li>Çayyolu, <a href="/umitkoy-psikolog/">Ümitköy</a>, <a href="/yasamkent-psikolog/">Yaşamkent</a>, <a href="/incek-psikolog/">İncek</a> ve <a href="/beysukent-psikolog/">Beysukent</a>'e kısa bir sürüş mesafesinde; ücretsiz otopark var.</li>
</ul>
<h3>Görüşme saatleri ve online seçenek</h3>
<ul>
<li>Görüşmeler Pazartesi–Pazar 09:00–22:00 arasında, randevuyla yapılır.</li>
<li>Telefon her gün 09:00–22:00 arası açıktır.</li>
<li>Ofise gelemediğiniz dönemlerde <a href="/online-terapi/">online görüşme</a> yapılabilir.</li>
</ul>
<h3>İlk görüşmede ne olur, ücret nasıl öğrenilir?</h3>
<ul>
<li>İlk görüşme yaklaşık 50 dakika süren bir tanışma ve değerlendirme görüşmesidir: ne yaşadığınız konuşulur, nasıl ilerleneceği birlikte planlanır.</li>
<li>Seans ücretini Selda Hanım telefonda söyler; <a href="/cayyolu-psikolog-fiyatlari/">ücreti belirleyen etkenleri</a> de okuyabilirsiniz.</li>
<li>Psikologlar tanı koymaz ve ilaç yazmaz; gerektiğinde psikiyatri uzmanına yönlendirme yapılır. Acil bir durumda 112'yi arayın.</li>
</ul>"""

REVIEWS = []

def reviews_html(n=5):
    return '<div class="review-grid">%s</div>' % ''.join('<figure class="review"><blockquote>%s</blockquote><figcaption>%s</figcaption></figure>' % (esc(t), esc(n_)) for t, n_ in REVIEWS[:n])

def home_page(recs, posts):
    home = next(r for r in recs if r['path'] == '/')
    body = clean_html(home['html'])
    # WordPress ana sayfasındaki "Çayyolu'nda psikolog seçimi" rehber metni korunur
    i = body.find("<h2>Çayyolu'nda Psikolog Seçmenin Önemi")
    guide = body[i:] if i >= 0 else ''
    guide = re.sub(r'<p>\s*<a href="tel:[^"]*">\s*</a>\s*</p>', '', guide)
    parts = re.split(r'(?=<h2>)', guide)
    parts = [p for p in parts if p.strip()]
    guide_open = ''.join(parts[:1]); guide_more = ''.join(parts[1:])
    j = body.find('<h2>Danışan Yorumları')
    reviews = []
    if j >= 0:
        seg = body[j:body.find('<h2>', j + 5)]
        ps = [plain(x) for x in re.findall(r'<p>(.*?)</p>', seg, re.S)]
        ps = [x for x in ps if x and x not in ('Previous', 'Next')]
        for k in range(0, len(ps) - 1, 2):
            if len(ps[k]) > 60 and len(ps[k + 1]) < 40:
                reviews.append((ps[k], ps[k + 1]))
    # 3 Ara: isimli danışan yorumları sitede yayımlanmaz (sağlık tanıtım mevzuatı riski, 'en iyi'/'doktor' ifadeleri); yorumlar Google profilinde okunur
    reviews = []
    REVIEWS[:] = reviews
    hero_img = opt('assets/img/rojin-nazik-acilis-2.jpg', 840, 'hero-rojin-studyo')
    office1 = opt('wp-content/uploads/2024/05/seans-odasi-1.jpg', 900, 'seans-odasi')
    office2 = opt('wp-content/uploads/2024/05/prev01.webp', 900, 'bekleme-alani')
    press = [('wp-content/uploads/2024/05/cnn-1.png', 'CNN Türk'), ('wp-content/uploads/2024/05/milliyet-1.png', 'Milliyet'),
             ('wp-content/uploads/2024/05/sabah-1.png', 'Sabah'), ('wp-content/uploads/2024/05/posta-1.png', 'Posta'),
             ('wp-content/uploads/2024/05/haberler.com_.png', 'Haberler.com'), ('wp-content/uploads/2024/05/acunn-1.png', 'Acunn')]
    press_html = ''.join('<figure class="press-item">%s<figcaption>%s</figcaption></figure>' % (img(opt(p, 560), 'Psikolog Rojin Nazik – ' + n), esc(n)) for p, n in press)
    books = [('wp-content/uploads/2024/05/bir-hayatla-evlenmek.webp', 'Bir Hayatla Evlenmek'), ('wp-content/uploads/2024/05/bir-odanin-otesi-500x500-1.webp', 'Bir Odanın Ötesi'), ('wp-content/uploads/2024/05/dengeyi-yakalamak.webp', 'Dengeyi Yakalamak')]
    books_html = ''.join('<figure class="book">%s<figcaption>%s</figcaption></figure>' % (img(opt(p, 420), n + ' – Rojin Nazik'), esc(n)) for p, n in books)
    reviews_html = ('<p style="grid-column:1/-1;margin:0">Danışanlarımızın değerlendirmelerini <a href="https://www.google.com/maps?cid=13751506915416171389" target="_blank" rel="noopener">Google profilimizde</a> okuyabilirsiniz.</p>')
    # Ana sayfada semt bağlantıları açıklamalı kart (28 Ekim): sitenin en güçlü sayfasından semt sayfalarına bağlamlı bağlantı
    areas_html = '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;width:100%%;margin-bottom:14px">%s</div>' % ''.join(
        '<a href="%s" style="display:block;padding:14px 16px;border:1px solid #E3E8F0;border-radius:14px;background:#fff;text-decoration:none;color:inherit">'
        '<b style="display:block;margin-bottom:4px">%s %s psikolog</b><span style="font-size:14.5px;color:#5b6475">%s</span></a>' % (p, ICON['pin'], esc(a), esc(SEMT_KISA.get(p, '')))
        for a, p in AREAS if p != '/' and p not in _ANA_HARIC) + \
        ''.join('<a class="area-chip" href="%s">%s Çayyolu %s</a>' % (p, ICON['arrow'], esc(t)) for p, t in FOCUS if p not in _ANA_HARIC)
    latest = ''.join(blog_card(p) for p in posts[:3])
    # WordPress döneminde yıllarca 1. sırada duran başlık korunur (2026-10-05)
    title = 'Çayyolu Psikolog | Ankara Çayyolu Psikolog – RN Psikoloji'
    desc = "Çayyolu psikolog arıyorsanız: RN Psikoloji Çayyolu'nda çocuk, ergen, yetişkin, çift ve aile danışmanlığı. Ümitköy, Yaşamkent, Konutkent ve İncek'e yakın. Randevu: 0552 418 79 73."
    k700 = kucuk_surum(hero_img, 700)
    on_yukle = ('<link rel="preload" as="image" href="%s" imagesrcset="%s 700w, %s 837w" imagesizes="(max-width: 900px) calc(100vw - 32px), 560px" fetchpriority="high">\n' % (hero_img, k700, hero_img)) if k700 else ''
    return head(title, desc, '/', ld(business_ld(), {'@type': 'WebSite', 'name': BRAND, 'url': SITE + '/'}, faq_ld()), preload=on_yukle) + nav_html('/') + '''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">RN Psikoloji · Çayyolu Şubesi</p>
      <h1>Çayyolu Psikolog</h1>
      <p class="hero-lead">Yaşamkent'teki ofisimizde, Çayyolu, Ümitköy, Konutkent ve İncek'e yakın yüz yüze psikolojik danışmanlık. Çocuk, ergen, yetişkin, çift ve aile.</p>
      <div class="btn-row hero-btns">%(call)s%(wa)s</div>
      %(open)s
      <ul class="hero-facts">
        <li>Kurucu: <b>Psikolog Rojin Nazik</b> · CNN Türk, Milliyet, Sabah'ta uzman konuk</li>
        <li><a href="https://www.instagram.com/psikologrojinnazik/?utm_source=cayyolupsikolog&amp;utm_medium=hero" target="_blank" rel="noopener" data-cta-area="instagram_hero" style="color:inherit;font-weight:700">Instagram'da 259 bin kişilik topluluk · @psikologrojinnazik ↗</a></li>
        <li>Pazartesi – Pazar · 09:00 – 22:00</li>
        <li>Ücretsiz otopark</li>
      </ul>
    </div>
    <div class="hero-media">
      <div class="hero-photo">%(hero_img)s</div>
      <a class="hero-badge" href="/psikolog-rojin-nazik/"><span class="hb-k">Kurucu Psikolog</span><b>Rojin Nazik</b><span class="hb-s">2014’ten beri psikolog · 3 kitap · CNN Türk, Milliyet, Sabah · AB Psikologlar Derneği Genel Başkanı</span></a>
    </div>
  </div>
</section>
%(trust)s
%(igband)s
<section class="section section-tight">
  <div class="wrap office-grid">
    %(office)s
    <div class="office-photos">%(o1)s%(o2)s</div>
  </div>
</section>

<section class="section" id="uzmanlar">
  <div class="wrap">
    %(h_exp)s
    %(experts)s
  </div>
</section>

<div class="wrap"><div class="pu-yer"></div></div>
<section class="section section-alt" id="hizmetler">
  <div class="wrap">
    %(h_svc)s
    %(services)s
    <p class="center-note">Hangi hizmetin size uygun olduğundan emin değil misiniz? <a href="%(wa_help)s" target="_blank" rel="noopener">WhatsApp'tan kısaca yazın</a>, size uygun uzmanı birlikte belirleyelim.</p>
  </div>
</section>

%(sov)s
<section class="section section-dark">
  <div class="wrap">
    <div class="section-head light"><p class="eyebrow light">Basında Rojin Nazik</p><h2>Ekranda, gazetelerde ve kitaplarda</h2><p>Psikolog Rojin Nazik; TV programları, gazete röportajları ve yayınlanmış üç kitabıyla psikolojiyi anlaşılır kılmak için çalışıyor.</p></div>
    <div class="press-grid">%(press)s</div>
    <div class="books-row">%(books)s<div class="books-cta"><a class="btn btn-light" href="/basinda-biz/">Basında Biz</a><a class="text-link light" href="/kitaplarimiz/">Kitaplarımız %(arrow)s</a></div></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    %(h_rev)s
    <div class="review-grid">%(reviews)s</div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap steps-wrap">
    %(h_steps)s
    <ol class="steps">
      <li><h3>Ulaşın</h3><p>Telefon veya WhatsApp üzerinden kısaca başvuru nedeninizi paylaşın.</p></li>
      <li><h3>Uzman ve saat belirlenir</h3><p>Size uygun uzman, gün ve saat birlikte netleştirilir.</p></li>
      <li><h3>İlk görüşme</h3><p>İhtiyacınız dinlenir, size uygun görüşme planı oluşturulur.</p></li>
    </ol>
  </div>
</section>

<section class="section">
  <div class="wrap">
    %(h_area)s
    <div class="area-chips">%(areas)s</div>
  </div>
</section>

<section class="section section-alt" id="sss">
  <div class="wrap narrow">
    %(h_faq)s
    %(faq)s
  </div>
</section>

<section class="section">
  <div class="wrap narrow prose home-guide">
    <p class="eyebrow">Rehber</p>
    %(guide_open)s
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    %(h_blog)s
    <div class="blog-grid">%(latest)s</div>
    <p class="center-note"><a class="text-link" href="/blog/">Tüm yazılar %(arrow)s</a></p>
  </div>
</section>
''' % {'call': btn_call(), 'wa': btn_wa(), 'open': OPEN_STATUS, 'hero_img': img(hero_img, 'Psikolog Rojin Nazik, RN Psikoloji Çayyolu', eager=True, kucuk=700, sizes='(max-width: 900px) calc(100vw - 32px), 560px'),
       'trust': TRUST, 'igband': IG_BANT, 'office': office_card(), 'o1': img(office1, 'RN Psikoloji Çayyolu seans odası', kucuk=560, sizes='(max-width: 900px) calc(50vw - 24px), 420px'), 'o2': img(office2, 'RN Psikoloji Çayyolu bekleme alanı', kucuk=560, sizes='(max-width: 900px) calc(50vw - 24px), 420px'),
       'h_exp': section_head('Uzmanlarımız', 'Size uygun uzmanla görüşün', 'Çocuk, ergen, yetişkin ve çift görüşmelerinde deneyimli psikologlarımız.'),
       'experts': expert_cards(), 'h_svc': section_head('Hizmetler', 'Hangi konuda destek almak istersiniz?'), 'services': service_cards(),
       'wa_help': wa('Merhaba, hangi hizmetin bana uygun olduğunu öğrenmek istiyorum.'),
       'press': press_html, 'sov': __import__('basin_sov').bant('cayyolu'), 'books': books_html, 'arrow': ICON['arrow'],
       'h_rev': section_head('Danışan yorumları', 'Google profilimizdeki değerlendirmeler'), 'reviews': reviews_html,
       'h_steps': section_head('Görüşme süreci', 'İlk adım nasıl işler?'),
       'h_area': section_head('Bölgeler', 'Çayyolu ve çevresinde psikolog', 'Yaşamkent ofisimize yakın semtlerden danışanlarımız için hazırladığımız rehberler.'), 'areas': areas_html,
       'h_faq': section_head('Randevu öncesi', 'Sık sorulan sorular'), 'faq': faq_html(),
       'guide_open': HOME_REHBER,
       'h_blog': section_head('Blog', 'Son yazılar'), 'latest': latest} + footer_html()

# 13 Ara: Instagram sosyal kanıt bandı (psikologrojinnazik.com ile aynı 6 statik görsel; embed betiği yok, ölçü: utm + data-cta-area)
_IG_GORSEL = [('ig-duygusal-zeka-kapak', 'Duygusal zekâsı yüksek insanların 7 işareti'), ('ig-duygusal-zeka-1', 'Duygusunu adıyla söyler'), ('ig-duygusal-zeka-4', 'Sınır koyar, duvar örmez'), ('ig-duygusal-zeka-son', 'Etrafınızda böyle biri var mı?'), ('ig-randevu-kapak', 'Randevu nasıl alınır?'), ('ig-randevu-nerede', 'Nerede görüşüyoruz? Kızılay, Yaşamkent, Online')]
_IG_U = 'https://www.instagram.com/psikologrojinnazik/?utm_source=cayyolupsikolog&amp;utm_medium=bant'
IG_BANT = ('<style>.cy-ig{padding:28px 0;background:var(--mist);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}'
    '.cy-ig-in{display:grid;grid-template-columns:minmax(240px,1fr) minmax(0,2fr);gap:24px;align-items:center}'
    '.cy-ig-k{margin:0 0 6px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:var(--amber-ink)}'
    '.cy-ig-t{margin:0;font-size:20px;line-height:1.35;color:var(--navy);font-weight:700}'
    '.cy-ig-a{display:inline-block;margin-top:12px;padding:10px 16px;border-radius:999px;border:1px solid var(--line);background:#fff;color:var(--navy);font-weight:700;font-size:14.5px;text-decoration:none}'
    '.cy-ig-g{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px}'
    '.cy-ig-g a{display:block;border-radius:12px;overflow:hidden;aspect-ratio:4/5;background:var(--mist-2);box-shadow:var(--sh-sm)}'
    '.cy-ig-g img{width:100%;height:100%;object-fit:cover;display:block}'
    '@media(max-width:900px){.cy-ig-in{grid-template-columns:minmax(0,1fr)}.cy-ig-g{grid-template-columns:repeat(3,minmax(0,1fr))}}</style>'
    '<section class="cy-ig" data-cta-area="instagram_band" aria-label="Instagram"><div class="wrap cy-ig-in"><div>'
    '<p class="cy-ig-k">Kurucumuz Instagram\'da</p>'
    '<p class="cy-ig-t">Instagram\'da 259 bin kişilik topluluk · @psikologrojinnazik</p>'
    '<p class="cy-ig-k" style="margin-top:8px">CNN Türk İşin Uzmanı</p>'
    '<a class="cy-ig-a" href="' + _IG_U + '" target="_blank" rel="noopener">Instagram\'da takip edin ↗</a></div>'
    '<div class="cy-ig-g">' + ''.join('<a href="%s" target="_blank" rel="noopener" aria-label="Instagram gönderisi: %s"><img src="/assets/instagram/%s.webp" alt="%s" width="360" height="450" loading="lazy" decoding="async"></a>' % (_IG_U, a, n, a) for n, a in _IG_GORSEL) + '</div></div></section>')

TRUST = '''<section class="trust-strip" aria-label="Neden RN Psikoloji"><ul>
<li><b>2014’ten beri</b>danışmanlık deneyimi</li>
<li><b>3 kitap</b>Psikolog Rojin Nazik</li>
<li><b>CNN Türk · Beyaz TV</b>TV programları ve röportajlar</li>
<li><b>Pzt – Paz</b>09:00 – 22:00 · ücretsiz otopark</li>
</ul></section>'''

# ---------------------------------------------------------------- kardeş sitelere konu bağlantıları
# Ağırlık Rojin Nazik sitesinde: Çayyolu'dan Elif Erdoğan'ın kişisel sitesine bağlantı verilmez (28 Ekim, kullanıcı kararı)
RN = 'https://www.psikologrojinnazik.com'
EL = 'https://psikologeliferdogan.com'
SISTER = {
 '/cayyolu-cocuk-psikologu/': [(RN + '/ayrilma-kaygisi/', 'Çocuklarda ayrılma kaygısı'), (RN + '/sosyal-kaygi/', 'Sosyal kaygı'), (RN + '/cocuk-ergen-danismanligi/', 'Çocuk ve ergen danışmanlığı'), (RN + '/ankara-cocuk-psikologu/', 'Ankara çocuk psikoloğu')],
 '/cayyolu-cift-terapisi/': [(RN + '/cift-iliski-terapisi/', 'Ankara çift terapisi – Psikolog Rojin Nazik'), (RN + '/esim-cift-terapisine-gelmek-istemiyor/', 'Eşim çift terapisine gelmek istemiyor')],
 '/cayyolu-aile-terapisi/': [(RN + '/ankara-aile-terapisti/', 'Ankara aile terapisti'), (RN + '/internet-bagimliligi/', 'Ekran ve internet bağımlılığı')],
 '/cayyolu-psikolojik-danismanlik-merkezi/': [(RN + '/', 'Psikolog Rojin Nazik'), (RN + '/kizilay-psikolog/', 'Kızılay psikolog'), (RN + '/kavaklidere-psikolog/', 'Kavaklıdere psikolog'), (RN + '/dikmen-psikolog/', 'Dikmen psikolog'), (RN + '/ankara-cankaya-psikolog/', 'Çankaya psikolog'), (RN + '/kecioren-psikolog/', 'Keçiören psikolog'), (RN + '/oran-psikolog/', 'Oran psikolog')],
 '/cayyolu-psikolog-fiyatlari/': [(RN + '/ankara-psikolog-fiyatlari/', 'Ankara psikolog fiyatları 2026')],
 '/cocuklarda-kaygi-ebeveyn-rehberi/': [(RN + '/ayrilma-kaygisi/', 'Ayrılma kaygısı'), (RN + '/sosyal-kaygi/', 'Sosyal kaygı')],
 '/yurt-disi-online-ebeveyn-danismanligi/': [(RN + '/yurt-disi-online-turk-psikolog/', 'Yurt dışında Türk psikolog – Türkçe online terapi')],
 '/online-terapi/': [(RN + '/yurt-disi-online-turk-psikolog/', 'Yurt dışından Türkçe online terapi'), (RN + '/online-terapi/', 'Online terapi – Psikolog Rojin Nazik')],
 '/cocuklarda-uyku-sorunlari/': [(RN + '/ayrilma-kaygisi/', 'Ayrılma kaygısı'), (RN + '/okul-reddi/', 'Okul reddi'), (RN + '/uyku-bozukluklari/', 'Uyku bozuklukları')],
 '/cocuklarda-yas-ve-kayip/': [(RN + '/yas-terapisi/', 'Yas terapisi – Psikolog Rojin Nazik')],
 '/evlilikte-iletisim-sorunlari/': [(RN + '/evlilik-ve-aile-danismanligi/', 'Evlilik ve aile danışmanlığı'), (RN + '/cift-iliski-terapisi/', 'Ankara çift terapisi')],
 '/yalnizlik-hissi-ve-sosyal-geri-cekilme/': [(RN + '/sosyal-kaygi/', 'Sosyal kaygı'), (RN + '/depresyon-nedir/', 'Depresyon')],
 '/is-stresi-ve-tukenmislik/': [(RN + '/is-yerinde-tukenmislik-sendromu/', 'İş yerinde tükenmişlik sendromu'), (RN + '/ofke-kontrolu/', 'Öfke kontrolü')],
 '/travma-sonrasi-stres-belirtileri/': [(RN + '/travma-sonrasi-stres-bozuklugu/', 'Travma sonrası stres bozukluğu'), (RN + '/yas-terapisi/', 'Yas terapisi')],
 '/ilk-terapi-seansi-rehberi/': [(RN + '/psikolog-tavsiyesi/', 'Psikolog seçme rehberi'), (RN + '/psikolog-tani-koyabilir-mi/', 'Psikolog tanı koyabilir mi?')],
 '/kaygi-sorunlari/': [(RN + '/anksiyete-bozukluklari/', 'Anksiyete bozuklukları'), (RN + '/panik-atak/', 'Panik atak')],
 '/cocuk-ergen-danismanligi/': [(RN + '/sinav-kaygisi/', 'Sınav kaygısı'), (RN + '/ankara-ergen-psikologu/', 'Ankara ergen psikoloğu')],
 '/umitkoy-psikolog/': [(RN + '/', 'Ankara psikolog – Psikolog Rojin Nazik')],
 '/yasamkent-psikolog/': [(RN + '/', 'Ankara psikolog – Psikolog Rojin Nazik'), (RN + '/kizilay-psikolog/', 'Kızılay psikolog')],
 '/beysukent-psikolog/': [(RN + '/sinav-kaygisi/', 'Sınav kaygısı'), (RN + '/sosyal-kaygi/', 'Sosyal kaygı')],
 '/incek-psikolog/': [(RN + '/ayrilma-kaygisi/', 'Çocuklarda ayrılma kaygısı')],
}
RETITLE = {
 '/bireysel-danismanlik/': {'seo_title': 'Çayyolu Bireysel Terapi ve Danışmanlık | RN Psikoloji', 'modified': '2026-10-28',
   'seo_desc': "Çayyolu ve Yaşamkent'te yetişkinler için bireysel terapi: kaygı, stres, özgüven, ilişki sorunları ve yaşam geçişlerinde birebir psikolojik destek."},
 '/ankara-psikolog-cayyolu-kizilay-umitkoy-yasamkent-incek-ve-cevresinde-guvenilir-psikolojik-destek/': {
   'title': "Batı Ankara'da Psikolojik Destek: Çayyolu, Ümitköy, Yaşamkent ve İncek",
   'seo_title': "Batı Ankara'da Psikolojik Destek | Çayyolu, Ümitköy, Yaşamkent, İncek",
   'seo_desc': "Çayyolu, Ümitköy, Yaşamkent, Konutkent ve İncek'te yaşayanlar için RN Psikoloji Yaşamkent ofisinde yüz yüze psikolojik danışmanlık. Randevu: 0552 418 79 73."},
 # 'Çayyolu psikolog' kelimesi yalnız ana sayfada: aşağıdaki yazılar başlıkta onunla yarışmasın (2026-10-12)
 '/cayyolu-psikolog-cocuk-ergen-aile-ve-bireysel-terapi-hizmetleri/': {
   'title': "Çayyolu'da Çocuk, Ergen, Aile ve Bireysel Terapi",
   'seo_title': "Çayyolu'da Çocuk, Ergen, Aile ve Bireysel Terapi | RN Psikoloji"},
 '/cayyolu-psikolog-depresyon-panik-atak-sosyal-fobi-sinav-kaygisi-ve-travma-terapisi/': {
   'title': "Çayyolu'da Depresyon, Panik Atak, Kaygı ve Travma Terapisi",
   'seo_title': "Çayyolu'da Depresyon, Panik Atak, Kaygı ve Travma Terapisi"},
 # Başlıkta 'en iyi' ve eskimiş yıl vardı
 '/cayyolu-psikolog-tavsiyesi-2025-en-iyi-ozel-ve-kadin-terapist-arayanlara-rehber/': {
   'title': "Çayyolu'da Psikolog Seçme Rehberi",
   'seo_title': "Çayyolu'da Psikolog Seçme Rehberi | RN Psikoloji"},
}

# Başlıklar 70 karakteri aşıyordu (Google kesiyor); EMDR geçen başlıklar düzeltildi: ekipte EMDR yok (2026-10-21)
RETITLE['/ankara-psikolog-cayyolu-kizilay-umitkoy-yasamkent-incek-ve-cevresinde-guvenilir-psikolojik-destek/']['seo_title'] = "Batı Ankara'da Psikolojik Destek | Çayyolu ve Çevresi"
for _yol, _bas in {
    '/danisanlar-icin-el-kitabi/': {'seo_desc': 'Psikolog ile psikiyatrist arasındaki fark, terapi sürecinde sizi neler bekler ve RN Psikoloji Çayyolu hizmetleri: danışanlar için kısa rehber.', 'modified': '2026-10-26'},
    '/ankara-bati-yakasi-psikolog-hizmeti-yasamkent-umitkoy-alacaatli-konutkent-incek-ve-bilkent/': {'seo_title': "Ankara Batı Yakası Psikolog | RN Psikoloji Çayyolu", 'modified': '2026-10-26'},
    '/ankarada-psikologa-nasil-karar-verilir-emdrdan-oyun-terapisine-en-dogru-tercihi-yapin/': {
        'title': "Ankara'da Psikoloğa Nasıl Karar Verilir? Terapi Türleri Rehberi",
        'seo_title': "Ankara'da Psikoloğa Nasıl Karar Verilir? | RN Psikoloji",
        'seo_desc': "Terapiye başlamak istiyor ama nereden başlayacağınızı bilmiyor musunuz? İhtiyacınızı netleştirmek, terapi türlerini tanımak ve uzman seçerken bakılacaklar.",
        'excerpt': "Terapiye başlamak istiyor ama nereden başlayacağınızı bilmiyor musunuz? İhtiyacınızı netleştirmek ve uzman seçerken bakılacaklar."},
    '/ankarada-size-uygun-psikologu-secin-guvenilir-kadin-terapist-genc-ve-deneyimli-uzmanlar/': {'seo_title': "Size Uygun Psikolog: Kadın Terapist Seçeneği | RN Psikoloji"},
    '/cayyolu-bireysel-terapi-hizmetleri-ozguven-ofke-travma-bosanma-ve-yas-sureclerinde-uzman-destegi/': {'seo_title': "Çayyolu Bireysel Terapi: Öfke, Travma, Boşanma, Yas | RN Psikoloji"},
    '/cayyolu-ozel-terapi-alanlari-iliski-stres-dikkat-eksikligi-tik-uyku-ve-annelik-kaygisi-uzerine-psikolojik-destek/': {'seo_title': "Çayyolu Özel Terapi Alanları: Stres, Uyku, Annelik Kaygısı"},
    '/cayyolu-psikolojik-danismanlik-umitkoy-yasamkent-konutkent-ve-incekte-terapi-arayanlara-rehber/': {'seo_title': "Çayyolu Psikolojik Danışmanlık Rehberi | RN Psikoloji"},
    '/cayyolu-terapi-hizmetleri-emdr-bdt-sema-terapi-mindfulness-ve-daha-fazlasi/': {
        'title': "Çayyolu Terapi Hizmetleri: BDT, Şema Terapi ve Daha Fazlası",
        'seo_title': "Çayyolu Terapi Hizmetleri ve Yaklaşımlar | RN Psikoloji",
        'seo_desc': "RN Psikoloji Çayyolu'da bireysel, çift, çocuk ve ergen terapisinde kullanılan yaklaşımlar: bilişsel davranışçı terapi, şema terapi, oyun terapisi ve daha fazlası."},
    '/cayyolu-ve-cevresinde-uzman-terapi-hizmetleri-cocuk-terapisi-cift-terapisi-oyun-terapisi-ve-daha-fazlasi/': {'seo_title': "Çayyolu Uzman Terapi: Çocuk, Çift ve Oyun Terapisi | RN Psikoloji"},
}.items():
    RETITLE.setdefault(_yol, {}).update({**_bas, 'modified': '2026-10-21'})

# 28 Aralık: 10 eski sayfanın title ve H1'i (HIZLI ZİRVE, Aşama 3)
for _yol, _bas in {'/cift-iliski-terapisi/': {'seo_title': 'İlişki Terapisi ve Çift Danışmanlığı | RN Psikoloji Çayyolu', 'title': "Çayyolu'nda Çift ve İlişki Terapisi"}, '/bosanma-sonrasi-danismanlik/': {'seo_title': 'Boşanma Sonrası Danışmanlık | RN Psikoloji Çayyolu'}, '/cocuk-ergen-danismanligi/': {'seo_title': 'Çocuk ve Ergen Danışmanlığı | RN Psikoloji Çayyolu'}, '/evlilik-oncesi-danismanlik/': {'seo_title': 'Evlilik Öncesi Danışmanlık | RN Psikoloji Çayyolu'}, '/kaygi-sorunlari/': {'seo_title': 'Kaygı Sorunları ve Kaygı Bozukluğu | RN Psikoloji Çayyolu', 'title': 'Kaygı Sorunları ve Kaygı Bozukluğu'}, '/yetiskinler-icin/': {'seo_title': 'Yetişkin Terapisi | RN Psikoloji Çayyolu', 'title': 'Yetişkinler İçin Bireysel Terapi'}, '/online-terapi/': {'seo_title': 'Online Terapi ve Online Psikolog | RN Psikoloji', 'title': 'Online Terapi ve Online Psikolog'}, '/kisilik-orgutlenmesi-duzeyi-bozuklugun-siddeti/': {'seo_title': 'Kişilik Örgütlenmesi Düzeyi | Bozukluğun Şiddeti'}, '/konferanslar/': {'seo_title': 'Konferanslar ve Seminerler | RN Psikoloji Çayyolu', 'title': 'Konferanslar ve Seminerler'}, '/onerilenler/': {'seo_title': 'Film ve Kitap Önerileri | RN Psikoloji Çayyolu', 'title': 'Film ve Kitap Önerileri'}}.items():
    RETITLE.setdefault(_yol, {}).update({**_bas, 'modified': '2026-12-28'})

# Ekipte EMDR eğitimi/uygulaması yok: eski WordPress içeriğindeki "EMDR uygulanır/uzmanı" ifadeleri yayından çıkarılır (2026-10-21)
SEMT_SAYFA = [('Ümitköy', '/umitkoy-psikolog/'), ('Yaşamkent', '/yasamkent-psikolog/'), ('Konutkent', '/konutkent-psikolog/'),
              ('İncek', '/incek-psikolog/'), ('Beysukent', '/beysukent-psikolog/'), ('Alacaatlı', '/alacaatli-psikolog/'),
              ('Bilkent', '/bilkent-psikolog/'), ('Eryaman', '/eryaman-psikolog/')]

def semt_bagla(h, path):
    """Yazı ve eski sayfa metninde bir semt adı geçtiği yerde o semtin sayfasına bağlanır: sayfa başına
    en çok 2 bağlantı, aynı metin parçasında tek bağlantı (art arda bağlantı listesi oluşmasın),
    başlık, kalın yazı ve mevcut bağlantıların içi hariç. Semtler sayfaya göre sırayla dağıtılır ki
    her semt sayfası bağlantı alsın."""
    import zlib
    parcalar = re.split(r'(<[^>]+>)', h)
    icinde = 0
    eklenen = 0
    k = zlib.crc32(path.encode()) % len(SEMT_SAYFA)
    sira = SEMT_SAYFA[k:] + SEMT_SAYFA[:k]
    bekleyen = [(ad, url) for ad, url in sira if url != path and ('href="%s"' % url) not in h]
    for i, x in enumerate(parcalar):
        if x.startswith('<'):
            if re.match(r'<(a|h[1-6]|b|strong)[\s>]', x):
                icinde += 1
            elif re.match(r'</(a|h[1-6]|b|strong)>', x):
                icinde = max(0, icinde - 1)
            continue
        if icinde or eklenen >= 2:
            continue
        for ad, url in bekleyen:
            m = re.search(r'(?<![\wçğıöşüÇĞİÖŞÜ])%s(?:\s+psikolog)?(?![\wçğıöşüÇĞİÖŞÜ])' % re.escape(ad), x)
            if m:
                parcalar[i] = x[:m.start()] + '<a href="%s">%s</a>' % (url, m.group(0)) + x[m.end():]
                bekleyen.remove((ad, url))
                eklenen += 1
                break
    return ''.join(parcalar)

def emdr_temizle(h, duz=False):
    if not h or not re.search(r'(?i)emdr', h): return h
    if not duz:
        # EMDR başlıklı bölüm: başlıktan bir sonraki başlığa kadar
        h = re.sub(r'(?is)<h([1-6])[^>]*>(?:(?!</h\1>).)*?emdr.*?</h\1>.*?(?=<h[1-6][\s>]|\Z)', '', h)
    for kalip, yeni in [(r'EMDR\s+uzmanı,\s*', ''), (r'\s*ya da EMDR uzmanı', ''), (r'EMDR,\s*', ''), (r',\s*EMDR(?=\s*(?:,|ve\b|gibi|<|\n|$))', ''),
                        (r'\s+ve\s+EMDR(?=\s*(?:gibi|<|\.|,|\n|$))', ''), (r'EMDR\s+ve\s+', '')]:
        h = re.sub('(?i)' + kalip, yeni, h)
    if duz:
        return ' '.join(c for c in re.split(r'(?<=[.?!…])\s+', h) if not re.search(r'(?i)emdr', c))
    # WordPress içeriği başlıkları emojili paragraf olarak yazmış ("💥 EMDR Terapisi Kimlere Uygulanır?"): böyle bir
    # paragraf EMDR içeriyorsa, ardından gelen paragraflar bir sonraki emojili paragrafa kadar o bölümdür ve birlikte çıkar
    parcalar = re.split(r'(?is)(<p[^>]*>.*?</p>)', h)
    out, sil = [], False
    for parca in parcalar:
        m = re.match(r'(?is)<p[^>]*>(.*?)</p>$', parca)
        if m:
            ilk = re.sub(r'<[^>]+>', '', re.split(r'(?i)<br\s*/?>', m.group(1))[0]).strip()
            if ilk and not re.match(r'[\w"“‘(]', ilk[0]):
                sil = bool(re.search(r'(?i)emdr', ilk))
            elif re.search(r'(?i)emdr', ilk) and ilk.endswith('?'):
                sil = True
            if sil: continue
        out.append(parca)
    h = ''.join(out)
    # kalan: EMDR geçen madde ve paragraf cümleleri
    h = re.sub(r'(?is)<li[^>]*>(?:(?!</li>).)*?emdr(?:(?!</li>).)*?</li>', '', h)
    def _p(m):
        ic = m.group(2)
        cum = [c for c in re.split(r'(?<=[.?!])\s+', ic) if not re.search(r'(?i)emdr', re.sub(r'<[^>]+>', '', c))]
        return (m.group(1) + ' '.join(cum) + '</p>') if cum else ''
    h = re.sub(r'(?is)(<p[^>]*>)((?:(?!</p>).)*?emdr(?:(?!</p>).)*?)</p>', _p, h)
    return h

def sister_html(path):
    items = SISTER.get(path)
    if not items: return ''
    return '<aside class="route-box"><h3>İlgili kaynaklar</h3><ul>%s</ul></aside>' % ''.join(
        '<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (u, esc(t)) for u, t in items)

# ---------------------------------------------------------------- anahtar kelime sayfaları
def route_btns():
    return ('<div class="btn-row route-btns">'
            '<a class="btn btn-line" href="%(u)s&travelmode=transit" target="_blank" rel="noopener" data-cta-area="yol_tarifi_toplu">%(pin)s<span>Toplu taşımayla yol tarifi</span></a>'
            '<a class="btn btn-line" href="%(u)s&travelmode=driving" target="_blank" rel="noopener" data-cta-area="yol_tarifi_arac">%(pin)s<span>Araçla yol tarifi</span></a></div>') % {'u': DIR_URL, 'pin': ICON['pin']}


# Gerçek Google İşletme Profili puanı (kullanıcı tarayıcı ölçümü, 2 Kasım 2026: 4,9 · 51 yorum). Şema (AggregateRating) EKLENMEZ.
GOOGLE_YORUM = ('<p class="g-yorum" style="margin:0 0 18px;font-size:15px"><a href="https://www.google.com/maps?cid=13751506915416171389" '
                'target="_blank" rel="noopener" data-cta-area="google_yorum" style="color:inherit;text-decoration:underline;text-underline-offset:3px">'
                '★ 4,9 · Google&#39;da 50&#39;den fazla danışan yorumu ↗</a></p>')

def landing_page(cfg):
    rec = {'type': 'page', 'landing': True, 'path': cfg['path'], 'title': cfg['h1'], 'date': '2026-09-30', 'modified': cfg.get('mod') or '2026-09-30'}
    body = cfg['body'] % {'cta': inline_cta('Merhaba, %s sayfanızdan ulaşıyorum, randevu bilgisi almak istiyorum.' % cfg['h1'])}
    body = GOOGLE_YORUM + body
    # Ulaşım kutusuna Google Haritalar yol tarifi: ziyaretçinin kendi konumundan güncel toplu taşıma ve araç tarifi
    # (hat numarası ya da süre tahminle yazılmaz; Google'ın güncel verisi kullanılır)
    body = re.sub(r'(<div class="route-box">.*?</ul>)(</div>)', lambda m: m.group(1) + route_btns() + m.group(2), body, count=1, flags=re.S)
    ex = EXTRA.get(cfg['path'])
    faqs = UZMAN_SSS.get(cfg['path'], []) + cfg['faqs'] + (ex['faqs'] if ex else [])
    if ex:
        rec['modified'] = cfg.get('mod') or '2026-10-01'
        body += ex['html']
    body += sister_html(cfg['path']) + '<h2>Sık sorulan sorular</h2>' + faq_html(faqs)
    near = [(a, p) for a, p in AREAS if p != cfg['path']]
    after = '''<section class="section section-alt"><div class="wrap">%s%s</div></section>
<section class="section"><div class="wrap office-grid">%s<div class="office-photos">%s%s</div></div></section>
%s
<section class="section section-alt"><div class="wrap">%s<div class="area-chips">%s%s</div></div></section>''' % (
        section_head('Uzmanlarımız', 'Kiminle görüşmek istersiniz?'), expert_cards(),
        office_card(), img(opt('wp-content/uploads/2024/05/seans-odasi-1.jpg', 900, 'seans-odasi'), 'RN Psikoloji seans odası'),
        img(opt('wp-content/uploads/2024/05/prev01.webp', 900, 'bekleme-alani'), 'RN Psikoloji bekleme alanı'),
        ('<section class="section"><div class="wrap">%s%s</div></section>' % (section_head('Danışan yorumları', 'Danışanlarımız ne diyor?'), reviews_html(3))) if REVIEWS else '',
        section_head('Yakın bölgeler', 'Çevre semtlerden danışanlarımız'),
        ''.join('<a class="area-chip" href="%s">%s %s psikolog</a>' % (p, ICON['pin'], esc(a)) for a, p in near),
        ''.join('<a class="area-chip" href="%s">%s Çayyolu %s</a>' % (p, ICON['arrow'], esc(t)) for p, t in FOCUS if p != cfg['path']))
    if cfg['path'] in UZMAN_SSS:
        rec['modified'] = max(UZMAN_SSS_TARIHI, EKLER.get(cfg['path'], {}).get('tarih', ''))
    return article_page(rec, body, [('Ana Sayfa', '/'), (cfg['h1'], None)], kicker='RN Psikoloji · Yaşamkent ofisi',
                        lead=cfg['lead'], extra_after=after, extra_ld=[faq_ld(faqs), service_ld(cfg)], desc=cfg['desc'], title_tag=cfg['title'])

# 31 Ara: hizmet şemasında semt + komşu semtler (areaServed)
SEMT_KOMSU = {'/bilkent-psikolog/': ('Bilkent', 'Beytepe'), '/eryaman-psikolog/': ('Eryaman', 'Etimesgut', 'Elvankent'),
              '/umitkoy-psikolog/': ('Ümitköy', 'Çayyolu', 'Koru'), '/incek-psikolog/': ('İncek', 'Alacaatlı'),
              '/konutkent-psikolog/': ('Konutkent', 'Yaşamkent', 'Çayyolu'), '/yasamkent-psikolog/': ('Yaşamkent', 'Konutkent', 'Çayyolu')}

def service_ld(cfg):
    area = cfg['kw'].replace(' psikolog', '').replace(' Psikolog', '')
    return {'@type': 'Service', 'name': cfg['h1'], 'serviceType': 'Psikolojik danışmanlık', 'url': SITE + cfg['path'],
            'provider': {'@id': SITE + '/#isletme'},
            'areaServed': ([{'@type': 'Place', 'name': n + ', Ankara'} for n in SEMT_KOMSU[cfg['path']]] if cfg['path'] in SEMT_KOMSU else
                           {'@type': 'Place', 'name': '%s, Ankara' % area} if 'psikolog' in cfg['kw'].lower() and len(cfg['kw'].split()) == 2 else {'@type': 'City', 'name': 'Ankara'})}

# ---------------------------------------------------------------- diğer özel sayfalar
def experts_page(rec):
    body = '<p class="page-lead">RN Psikoloji Çayyolu şubesinde çocuk, ergen, yetişkin ve çift görüşmeleri yürüten uzmanlarımız.</p>' + expert_cards()
    rehber = '''<h2>Hangi uzmanla görüşeceğimi nasıl öğrenirim?</h2>
<p>Bunu sizin tek başınıza çözmeniz gerekmez. Aradığınızda telefonu Selda Hanım açar; başvuru nedeninizi birkaç cümleyle anlatmanız yeterlidir. Görüşmenin kimin için olduğu (çocuk, ergen, yetişkin, çift ya da aile), konunun ne olduğu ve yüz yüze mi online mı görüşmek istediğiniz konuşulur; buna göre size uygun uzman ve gün birlikte belirlenir. Aramanız sizi randevuya bağlamaz; yalnızca bilgi almak için de arayabilirsiniz.</p>
<p>Ekibimizde iki psikolog görüşme yapar. <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a> ağırlıklı olarak yetişkin, bireysel, çift ve aile görüşmeleri yürütür. <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> yetişkin ve ergen görüşmeleri, çift danışmanlığı, oyun terapisi ve psikolojik test değerlendirmesi alanlarında çalışır. İki uzmanımız da Yaşamkent ofisinde yüz yüze ve <a href="/online-terapi/">online</a> görüşme yapar.</p>
<h2>Çocuğum ya da ergenim için uygun uzman nasıl belirlenir?</h2>
<p>Çocuk ve ergen başvurularında süreç çoğunlukla ebeveynle yapılan bir ön görüşmeyle başlar. Bu görüşmede çocuğun yaşı, okul ve evdeki durumu, sizi kaygılandıran davranışlar ve daha önce bir uzmana başvurulup başvurulmadığı konuşulur. Küçük yaştaki çocuklarda oyunla çalışmak daha uygun olabileceğinden <a href="/oyun-terapisi-ankara/">oyun terapisi</a> deneyimi olan uzmanımız önerilir; ergenlerde ise gencin kendini rahat ifade edebileceği, mahremiyetine özen gösterilen bir görüşme düzeni kurulur. Hangi uzmanın uygun olduğu bu ön görüşmeden sonra size açıkça söylenir. Ayrıntılı bilgi için <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> ve <a href="/cayyolu-ergen-terapisti/">ergen terapisti</a> sayfalarına bakabilirsiniz.</p>
<h2>Rojin Hanım'la görüşmek istersem ne yapmalıyım?</h2>
<p>Aradığınızda görüşmeyi Rojin Hanım'la yapmak istediğinizi belirtmeniz yeterli; takvimindeki uygun gün ve saatleri Selda Hanım size iletir. Belirli bir uzman tercihiniz yoksa da bunu söylemeniz yeterlidir; başvuru nedeninize göre size en uygun seçenek önerilir.</p>
<p class="uzman-gozlem"><strong>Uzmandan gözlem:</strong> Danışanların ilk telefonda en çok çekindiği şey "doğru kişiye mi düştüm" sorusudur. Oysa ilk görüşmenin amacı da tam olarak budur: birbirinizi tanımak ve birlikte çalışmanın size iyi gelip gelmeyeceğini görmek. Uyum olmadığını hissederseniz bunu söylemeniz hiçbir sorun yaratmaz; ekip içinde başka bir uzmanla devam etmek mümkündür.</p>'''
    sss = [
        ('Hangi uzmanla görüşeceğimi ben mi seçmeliyim?', 'Hayır. Telefonda başvuru nedeninizi kısaca anlatmanız yeterlidir; görüşmenin kimin için olduğuna ve konuya göre size uygun uzman önerilir. Belirli bir uzman tercihiniz varsa bunu söyleyebilirsiniz.'),
        ('Çocuğum için ilk görüşmeye kim gelmeli?', 'Çocuk başvurularında süreç çoğunlukla ebeveynle yapılan bir ön görüşmeyle başlar. Çocuğun katılacağı görüşmelerin düzeni bu ön görüşmeden sonra birlikte planlanır.'),
        ('Uzmanlarınız online görüşme yapıyor mu?', 'Evet. İki uzmanımız da Yaşamkent ofisinde yüz yüze görüşmenin yanında online görüşme de yapar. Randevu ve bilgi için 0552 418 79 73 numarasını arayabilir ya da WhatsApp\'tan yazabilirsiniz.'),
    ]
    bc, bld = breadcrumb([('Ana Sayfa', '/'), ('Uzmanlarımız', None)])
    return head('Uzmanlarımız | %s' % BRAND, ACIKLAMA['/uzmanlarimiz/'], rec['path'], ld(business_ld(), bld, faq_ld(sss))) + nav_html(rec['path']) + '''
<section class="page-hero"><div class="wrap">%s<h1>Uzmanlarımız</h1><div class="btn-row hero-btns">%s%s</div>%s</div></section>
<section class="section section-tight"><div class="wrap">%s</div></section>
<section class="section"><div class="wrap narrow">%s%s</div></section>
<section class="section section-alt"><div class="wrap narrow">%s%s</div></section>''' % (bc, btn_call(), btn_wa(), OPEN_ROTA, body, rehber, inline_cta('Merhaba, hangi uzmanla görüşebileceğim konusunda bilgi almak istiyorum.', 'Size uygun uzmanı birlikte belirleyelim'), section_head('Uzmanlarımız hakkında', 'Sık sorulan sorular'), faq_html(sss)) + footer_html()

def contact_page(rec):
    bc, bld = breadcrumb([('Ana Sayfa', '/'), ('İletişim', None)])
    o1 = opt('wp-content/uploads/2024/05/seans-odasi-1.jpg', 900, 'seans-odasi')
    return head('Randevu: 0552 418 79 73 | İletişim – %s' % BRAND, "RN Psikoloji Çayyolu iletişim: Yaşamkent ofisi, görüşmeler Pazartesi – Pazar 09:00 – 22:00. Telefon ve WhatsApp: 0552 418 79 73. Yol tarifi ve randevu.", rec['path'], ld(business_ld(), bld, faq_ld())) + nav_html(rec['path']) + '''
<section class="page-hero"><div class="wrap">%(bc)s<p class="eyebrow">İletişim ve randevu</p><h1>Bize ulaşın</h1><p class="page-lead">Randevu ve bilgi için arayın ya da WhatsApp'tan yazın. Telefon ve görüşmeler her gün 09:00 – 22:00 arasında yapılır.</p>
<div class="btn-row hero-btns">%(call)s%(wa)s</div>%(open)s
<p class="contact-phone"><a href="tel:%(raw)s">%(phone)s</a> · <a href="mailto:%(email)s">%(email)s</a></p><p class="contact-note" style="margin-top:10px;font-size:14px">Bu telefon hattı danışan randevuları içindir. Basın, TV programı, reklam ve iş birliği teklifleri için lütfen e-posta ile yazın: <a href="mailto:%(email)s">%(email)s</a></p></div></section>
<section class="section section-tight"><div class="wrap">%(gy)s<p style="margin:0;font-size:15px"><a href="https://www.google.com/maps?cid=13751506915416171389" target="_blank" rel="noopener">Google profilimiz ve yol tarifi ↗</a> · <a href="https://www.instagram.com/rnpsikoloji/" target="_blank" rel="noopener">RN Psikoloji Instagram ↗</a> · <a href="https://www.linkedin.com/company/rn-psikoloji" target="_blank" rel="noopener">LinkedIn ↗</a></p></div></section>
<section class="section section-tight"><div class="wrap office-grid">%(office)s<div class="office-photos single">%(o1)s</div></div></section>
<section class="section section-tight"><div class="wrap">%(galeri)s</div></section>
<section class="section section-tight"><div class="wrap narrow"><h2>Yaşamkent ofisi haritası</h2><p>RN Psikoloji Çayyolu · Konutkent, Dumlupınar Bulvarı No:399 Kat:28 D:121, 06810 Çankaya / Ankara</p><div style="position:relative;width:100%%;aspect-ratio:16/9;border-radius:16px;overflow:hidden;margin-top:12px"><iframe title="RN Psikoloji Çayyolu ofisi haritası" src="https://www.google.com/maps?q=RN+Psikoloji+%%C3%%87ayyolu,+Dumlup%%C4%%B1nar+Bulvar%%C4%%B1+No:399,+06810+%%C3%%87ankaya%%2FAnkara&amp;output=embed" style="position:absolute;inset:0;width:100%%;height:100%%;border:0" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
<section class="section section-alt"><div class="wrap">%(h_exp)s%(experts)s</div></section>
<section class="section"><div class="wrap narrow">%(h_faq)s%(faq)s</div></section>''' % {
        'bc': bc, 'call': btn_call(), 'wa': btn_wa(), 'open': OPEN_ROTA, 'raw': PHONE_RAW, 'phone': PHONE, 'email': EMAIL,
        'office': office_card(), 'galeri': __import__('ofis_galeri').galeri('Ofisimizden kareler', 'Bekleme alanı, salon ve görüşme odaları. Fotoğrafa dokunup büyütebilirsiniz.'), 'gy': GOOGLE_YORUM, 'o1': img(o1, 'RN Psikoloji Çayyolu seans odası'),
        'h_exp': section_head('Uzmanlarımız', 'Kiminle görüşmek istersiniz?'), 'experts': expert_cards(),
        'h_faq': section_head('Randevu öncesi', 'Sık sorulan sorular'), 'faq': faq_html()} + footer_html()

def press_page(rec, yeni=False):
    # Logolu kartlar (eski WordPress görselleri). "Yılın En İyi Psikoloğu" yazılı ödül görseli bilerek çıkarıldı.
    items = [('wp-content/uploads/2024/05/cnn-1.png', 'CNN Türk – İşin Uzmanı'), ('wp-content/uploads/2024/05/milliyet-1.png', 'Milliyet'),
             ('wp-content/uploads/2024/05/sabah-1.png', 'Sabah'), ('wp-content/uploads/2024/05/posta-1.png', 'Posta'),
             ('wp-content/uploads/2024/05/beyaz-tv.webp', 'Beyaz TV · Duyduk Duymadık'), ('wp-content/uploads/2024/05/acunn-1.png', 'Acunn')]
    # Basılı gazete sayfaları: gazete · tarih · başlık (taramalardan okundu)
    kupur = [('milliyet-rojin.jpg', 'Milliyet', '13 Kasım 2022', 'Ergenlik dönemindeki çocukların psikolojilerine dikkat!'),
             ('aksam-rojin.jpg', 'Akşam Cumartesi', '25 Haziran 2022', 'Stresin olumsuz etkileri nelerdir?'),
             ('vatan-rojin.jpg', 'Vatan', '29 Ocak 2023', 'Aşırı düşünmek neden olur? Tehlikeleri nelerdir?'),
             ('yesil-rojin.jpg', 'Yeşil', '1 Ekim 2023', 'Aşırı düşünmek neden olur?'),
             ('guncel-rojin.jpg', 'Güncel', '1 Ekim 2023', 'Aşırı düşünmek neden olur?'),
             ('haber-rojin.jpg', 'Haber', '1 Ekim 2023', 'Çocuklar da ve ergenler de psikolojiye dikkat edilmeli!'),
             ('izgazete-rojin.jpg', 'İzgazete', '6 Kasım 2022', 'Ergen psikolojisinde terapilerin önemi'),
             ('degisim-rojin.jpg', 'Değişim', '6 Kasım 2022', 'Çocuklar da ve ergenler de psikolojiye dikkat edilmeli!'),
             ('hatay-rojin.jpg', 'Hatay', '6 Kasım 2022', 'Çocuklar da ve ergenler de psikolojiye dikkat edilmeli!'),
             ('avrupa-rojin.jpg', 'Avrupa', '17 Temmuz 2022', 'Uyku bozukluğuna dikkat! Uyku bozukluğu neden olur?'),
             ('asi-rojin2.jpg', 'Asi', '26 Haziran 2022', 'Neden stres yaparız?'),
             ('asi-rojin.jpg', 'Asi', '12 Haziran 2022', 'Depresyona yol açan faktörler')]
    g1 = ''.join('<figure class="press-item">%s<figcaption>%s</figcaption></figure>' % (img(opt(p, 720), 'Psikolog Rojin Nazik – ' + n), esc(n)) for p, n in items)
    g2 = ''.join('<figure class="press-item">%s<figcaption><strong>%s</strong> · %s<br>%s</figcaption></figure>' % (
        img(opt('assets/img/basin/' + f, 720), '%s gazetesi (%s): %s' % (g, t, h)), esc(g), esc(t), esc(h)) for f, g, t, h in kupur)
    vids = [('fw1zD6zr62k', 'CNN Türk · İşin Uzmanı', 'Panik atak nedir, belirtileri nelerdir?'),
            ('QaMYPc-FUw4', 'CNN Türk · İşin Uzmanı', 'Bilişsel davranışçı terapi teknikleri'),
            ('ZEPbGUV6MSE', 'Beyaz TV · Duyduk Duymadık', 'Programın konuk uzmanı')]
    v_html = ''.join('<figure class="bz-v"><button type="button" class="bz-vd" data-yt="%s" aria-label="%s – videoyu oynat"><img src="/assets/basin/video-%s.webp" alt="%s programında Psikolog Rojin Nazik" width="640" height="360" loading="lazy" decoding="async"><i></i></button><figcaption><strong>%s</strong> · %s</figcaption></figure>' % (v, esc(t), v, esc(k), esc(k), esc(t)) for v, k, t in vids)
    v_css = ('<style>.bz-vs{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:18px 0 8px}@media(max-width:760px){.bz-vs{grid-template-columns:1fr}}'
             '.bz-v{margin:0}.bz-v figcaption{font-size:14px;margin-top:8px}.bz-vd{all:unset;box-sizing:border-box;cursor:pointer;position:relative;display:block;width:100%;aspect-ratio:16/9;border-radius:14px;overflow:hidden;background:#111}'
             '.bz-vd img,.bz-vd iframe{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0;margin:0}'
             '.bz-vd i{position:absolute;left:50%;top:50%;width:58px;height:58px;margin:-29px 0 0 -29px;border-radius:50%;background:rgba(255,255,255,.94)}'
             '.bz-vd i:after{content:"";position:absolute;left:23px;top:17px;border-left:17px solid #14264A;border-top:12px solid transparent;border-bottom:12px solid transparent}</style>'
             '<script>document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest(".bz-vd");if(!b||b.querySelector("iframe"))return;var f=document.createElement("iframe");'
             'f.src="https://www.youtube-nocookie.com/embed/"+b.getAttribute("data-yt")+"?autoplay=1&rel=0";f.title=b.getAttribute("aria-label");f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.allowFullscreen=true;b.innerHTML="";b.appendChild(f);});</script>')
    import basin_sahne as _bs
    news = _bs.HABERLER
    news_html = ''.join('<li><a href="%s" target="_blank" rel="noopener"><strong>%s</strong> – %s</a></li>' % (esc(u), esc(o), esc(t)) for o, t, u in news)
    if yeni:  # Basın dosyası sahnesi (ön izleme): içerik ve başlıklar aynı, üstüne gazete ön sayfası + yayın monitörü
        import basin_sahne as bs
        body = '<div class="bd">' + bs.on_sayfa(vids, news, btn_call=btn_call(), btn_wa=btn_wa()) + v_css + ('<h2>Psikolog Rojin Nazik</h2><p>Kurucumuz Psikolog Rojin Nazik, CNN Türk, Beyaz TV ve TV8 INT programlarında konuk uzman; söyleşileri Milliyet, Akşam, Takvim ve Vatan gibi gazetelerde yayımlandı.</p>'
            '<h2>Ekranda</h2><div class="bz-vs">%s</div>'
            '<div class="btn-row" style="margin:18px 0 6px">%s%s</div>'
            '<h2>Gazete sayfalarında</h2>%s<div class="press-grid page bd-kay">%s</div>%s'
            '<h2>Yayınlardan</h2>%s<div class="press-grid page bd-kay">%s</div>'
            '<h2>Haberlerden seçmeler</h2><ul class="bd-hab">%s</ul>'
            '<p>Tüm haber, röportaj ve TV yayınları için <a href="https://www.psikologrojinnazik.com/basinda-biz/">Psikolog Rojin Nazik\'in basın arşivi</a> sayfasına bakabilirsiniz.</p></div>') % (
            v_html, btn_call(), btn_wa(), bs.ipucu(len(kupur)), g2, bs.orta_cta(btn_call(), btn_wa()), bs.ipucu(len(items)), g1, news_html) + bs.JS
    else:
      body = v_css + ('<h2>Psikolog Rojin Nazik</h2><p>Kurucumuz Psikolog Rojin Nazik, CNN Türk, Beyaz TV ve TV8 INT programlarında konuk uzman; söyleşileri Milliyet, Akşam, Takvim ve Vatan gibi gazetelerde yayımlandı.</p>'
            '<h2>Ekranda</h2><div class="bz-vs">%s</div>'
            '<div class="btn-row" style="margin:18px 0 6px">%s%s</div>'
            '<h2>Gazete sayfalarında</h2><div class="press-grid page">%s</div>'
            '<h2>Yayınlardan</h2><div class="press-grid page">%s</div>'
            '<h2>Haberlerden seçmeler</h2><ul>%s</ul>'
            '<p>Tüm haber, röportaj ve TV yayınları için <a href="https://www.psikologrojinnazik.com/basinda-biz/">Psikolog Rojin Nazik\'in basın arşivi</a> sayfasına bakabilirsiniz.</p>') % (v_html, btn_call(), btn_wa(), g2, g1, news_html)
    return article_page(dict(rec, title='Basında Biz'), body, [('Ana Sayfa', '/'), ('Basında Biz', None)], kicker='Basında RN Psikoloji',
                        lead='Psikolog Rojin Nazik ve ekibimizin televizyon ve gazete yayınları.',
                        desc='Basında RN Psikoloji: Psikolog Rojin Nazik\'in TV programları ve gazete röportajları.', title_tag='Basında Biz | %s' % BRAND)

def books_page(rec):
    books = [('wp-content/uploads/2024/05/bir-hayatla-evlenmek.webp', 'Bir Hayatla Evlenmek'), ('wp-content/uploads/2024/05/bir-odanin-otesi-500x500-1.webp', 'Bir Odanın Ötesi'),
             ('wp-content/uploads/2024/05/dengeyi-yakalamak.webp', 'Dengeyi Yakalamak')]
    soon = [('wp-content/uploads/2024/12/COK-YAKINDA.png', 'Çok yakında')]
    g = ''.join('<figure class="book big">%s<figcaption>%s</figcaption></figure>' % (img(opt(p, 520), n + ' – Psikolog Rojin Nazik'), esc(n)) for p, n in books)
    s = ''.join('<figure class="book big">%s<figcaption>%s</figcaption></figure>' % (img(opt(p, 520), n), esc(n)) for p, n in soon)
    body = '<h2>Psikolog Rojin Nazik\'in kitapları</h2><div class="books-grid">%s</div><h2>Yeni kitaplar</h2><div class="books-grid">%s</div><p>Kitaplar hakkında daha fazla bilgi: <a href="https://www.psikologrojinnazik.com/kitaplarim/" target="_blank" rel="noopener">psikologrojinnazik.com/kitaplarim</a></p>' % (g, s)
    body += '<p>Ruh sağlığı üzerine okuma ve izleme önerilerimiz için <a href="/onerilenler/">önerilen kitaplar ve kaynaklar</a> sayfamıza da göz atabilirsiniz.</p>'
    return article_page(dict(rec, title='Kitaplarımız'), body, [('Ana Sayfa', '/'), ('Kitaplarımız', None)], kicker='Yayınlar',
                        desc='Psikolog Rojin Nazik\'in kitapları: Bir Hayatla Evlenmek, Bir Odanın Ötesi ve Dengeyi Yakalamak.', title_tag='Kitaplarımız | %s' % BRAND)

def gallery_page(rec):
    pics = ['wp-content/uploads/2024/05/seans-odasi-1.jpg', 'wp-content/uploads/2024/05/prev01.webp', 'wp-content/uploads/2024/05/meet-05.webp',
            'wp-content/uploads/2024/05/meet-06.webp', 'wp-content/uploads/2024/05/meet-07.webp', 'wp-content/uploads/2024/05/meet-08.webp',
            'wp-content/uploads/2024/05/meet-03.webp', 'assets/img/ofis-salon.webp', 'assets/img/ofis-koltuk.webp']
    g = ''.join('<figure class="gal">%s</figure>' % img(opt(p, 900), 'RN Psikoloji Çayyolu ofis') for p in pics)
    return article_page(dict(rec, title='Galeri'), '<div class="gallery">%s</div>' % g, [('Ana Sayfa', '/'), ('Galeri', None)], kicker='Ofisimiz',
                        lead='Yaşamkent ofisimizden görüntüler.', desc='RN Psikoloji Çayyolu Yaşamkent ofisinden görüntüler: seans odaları ve bekleme alanı.', title_tag='Galeri | %s' % BRAND)

def blog_index(posts, path, title='Blog'):
    bc, bld = breadcrumb([('Ana Sayfa', '/'), (title, None)])
    cards = ''.join(blog_card(p) for p in posts)
    return head('%s | %s' % (title, BRAND), 'RN Psikoloji Çayyolu blog: Çayyolu ve Ankara\'da psikolojik destek, terapi yöntemleri, ilişkiler ve çocuk gelişimi üzerine yazılar.', path, ld(business_ld(), bld)) + nav_html('/blog/') + '''
<section class="page-hero"><div class="wrap">%s<h1>%s</h1><p class="page-lead">Psikolojik destek, terapi yöntemleri, ilişkiler ve çocuk gelişimi üzerine yazılar.</p><div class="btn-row hero-btns">%s</div></div></section>
<section class="section section-tight"><div class="wrap"><div class="blog-grid">%s</div></div></section>''' % (bc, esc(title), btn_call() + btn_wa('Merhaba, randevu bilgisi almak istiyorum.'), cards) + footer_html()

# ---------------------------------------------------------------- ana akış
def main():
    recs = json.load(open(os.path.join(SRC, 'icerik.json'), encoding='utf-8'))
    # Başka kaynaklardan çevrilmiş eski yazılar yayından kaldırıldı; yerlerine özgün makaleler geldi
    removed = {m['eski'] for m in MAKALELER if m.get('eski')}
    recs = [r for r in recs if r['path'] not in removed]
    for r in recs:
        if r['path'] in MERKEZ_NOTLARI: r['modified'] = MERKEZ_NOT_TARIHI
    for m in MAKALELER:
        recs.append({'type': 'post', 'path': m['path'], 'slug': m['path'].strip('/'), 'title': m['title'], 'date': m.get('date', '2026-09-30'),
                     'modified': m.get('date', '2026-09-30'), 'html': m['html'], 'excerpt': '', 'seo_title': m['seo_title'], 'seo_desc': m['desc'],
                     'thumb': '/' + m['thumb'], 'categories': ['Blog'], 'faqs': m.get('faqs', []), 'uzman_kontrolu': m.get('uzman_kontrolu')})
    # 'Ankara psikolog' ana kelimesi Rojin Nazik ana sayfasına bırakıldı (yamyamlığı önlemek için)
    moved = {'/ankara-psikolog/': RN + '/',
             '/ankara-psikolog-tavsiyesi-2025-cayyolu-ve-yakin-bolgelerde-guvenilir-terapi-hizmeti/': RN + '/psikolog-tavsiyesi/',
             # 'Çayyolu psikolog' tek sayfada toplanır: yıllardır sıralanan ana sayfa (2026-10-05)
             '/cayyolu-psikolog/': '/',
             # Hazal Akşahin artık ekipte değil (2026-10-07)
             '/psikolog-hazal-aksahin/': '/uzmanlarimiz/',
             # İki aile terapisi sayfası birbirini zayıflatıyordu; yerel ve güncel olan kalır (2026-10-12)
             '/aile-terapisi/': '/cayyolu-aile-terapisi/',
             # Ali Bahadır ekipte değil (2026-10-13)
             '/hipnoterapist-ali-bahadir/': '/uzmanlarimiz/',
             # Eski WordPress'ten kalan, 3 ayda neredeyse hiç gösterim almayan ve hizmet sayfalarını tekrarlayan sayfalar
             # konusu aynı sayfaya birleştirildi (2026-10-26)
             '/cayyolu-psikolog-tavsiyesi-2025-en-iyi-ozel-ve-kadin-terapist-arayanlara-rehber/': '/',
             '/cayyolu-kadin-psikolog-ve-guvenilir-psikolojik-danismanlik-hizmeti-tavsiye-edilen-psikoterapi-merkezi/': '/uzmanlarimiz/',
             '/cayyolu-ozel-terapi-alanlari-iliski-stres-dikkat-eksikligi-tik-uyku-ve-annelik-kaygisi-uzerine-psikolojik-destek/': '/bireysel-danismanlik/',
             '/cayyolu-psikolog-depresyon-panik-atak-sosyal-fobi-sinav-kaygisi-ve-travma-terapisi/': '/kaygi-sorunlari/',
             '/cayyolu-bireysel-terapi-hizmetleri-ozguven-ofke-travma-bosanma-ve-yas-sureclerinde-uzman-destegi/': '/bireysel-danismanlik/',
             '/ankarada-psikologa-nasil-karar-verilir-emdrdan-oyun-terapisine-en-dogru-tercihi-yapin/': '/ilk-terapi-seansi-rehberi/',
             '/cayyolu-terapi-hizmetleri-emdr-bdt-sema-terapi-mindfulness-ve-daha-fazlasi/': '/bireysel-danismanlik/',
             # Semt ve hizmet adlarını sıralayan son 6 eski WordPress sayfası semt/hizmet sayfalarıyla aynı kelimelerde yarışıyordu
             # (Search Console: 15.–36. sıra, toplam 28 tıklama); gücü ilgili sayfada toplanır (2026-10-28)
             '/ankara-bati-yakasi-psikolog-hizmeti-yasamkent-umitkoy-alacaatli-konutkent-incek-ve-bilkent/': '/yasamkent-psikolog/',
             '/ankara-psikolog-cayyolu-kizilay-umitkoy-yasamkent-incek-ve-cevresinde-guvenilir-psikolojik-destek/': '/umitkoy-psikolog/',
             '/ankarada-size-uygun-psikologu-secin-guvenilir-kadin-terapist-genc-ve-deneyimli-uzmanlar/': '/uzmanlarimiz/',
             '/cayyolu-psikolog-cocuk-ergen-aile-ve-bireysel-terapi-hizmetleri/': '/cayyolu-aile-terapisi/',
             '/cayyolu-psikolojik-danismanlik-umitkoy-yasamkent-konutkent-ve-incekte-terapi-arayanlara-rehber/': '/cayyolu-psikolojik-danismanlik-merkezi/',
             '/cayyolu-ve-cevresinde-uzman-terapi-hizmetleri-cocuk-terapisi-cift-terapisi-oyun-terapisi-ve-daha-fazlasi/': '/cayyolu-cocuk-psikologu/'}
    recs = [r for r in recs if r['path'] not in moved]
    for r in recs:
        h = r.get('html') or ''
        for a, b in moved.items():
            h = h.replace('href="%s"' % a, 'href="%s"' % b).replace('href="%s%s"' % (SITE, a), 'href="%s"' % b)
        # Eski WordPress'ten metin olarak kalmış, artık olmayan video adresleri (404) temizlenir
        h = re.sub(r'https?://www\.cayyolupsikolog\.com\.tr/yeni/wp-content/uploads/[^\s<]+?\.(?:mov|mp4)', '', h)
        r['html'] = semt_bagla(emdr_temizle(h), r['path'])
        for _k in ('excerpt', 'seo_desc'):
            if r.get(_k): r[_k] = emdr_temizle(r[_k], duz=True)
        if r['path'] in RETITLE:
            r.update(RETITLE[r['path']]); r['modified'] = RETITLE[r['path']].get('modified') or (MERKEZ_NOT_TARIHI if r['path'] in MERKEZ_NOTLARI else '2026-10-01')
        if r['path'] in EKLER:
            r['html'] += EKLER[r['path']]['html']; r['modified'] = EKLER[r['path']]['tarih']
            r['ek_sss'] = [tuple(x) for x in EKLER[r['path']].get('sss', [])]
    posts = sorted([r for r in recs if r['type'] == 'post'], key=lambda r: r['date'], reverse=True)
    benzer = benzer_yazilar(posts)
    rojin = next(r for r in recs if r['path'] == '/psikolog-rojin-nazik/')
    special = {'/': None, '/uzmanlarimiz/': experts_page, '/iletisim/': contact_page, '/basinda-biz/': lambda r: press_page(r, yeni=True),  # 3 Kasım: basın dosyası sahnesi onaylandı
              
               '/kitaplarimiz/': books_page, '/galeri/': gallery_page}
    pages = []
    for r in recs:
        p = r['path']
        if p == '/':
            write('/', home_page(recs, posts)); pages.append(('/', r.get('modified'))); continue
        if p in special:
            write(p, special[p](r)); pages.append((p, r.get('modified'))); continue
        body = clean_html(r['html'])
        expert = next((e for e in EXPERTS if e['path'] == p), None)
        boost = BOOST.get(p)
        if p in UZMAN_SSS:
            r = dict(r, modified=max(UZMAN_SSS_TARIHI, r.get('modified') or ''))
            if boost:
                boost = dict(boost, faqs=UZMAN_SSS[p] + boost['faqs'])
            else:
                r['faqs'] = UZMAN_SSS[p] + list(r.get('faqs') or [])
        if r.get('ek_sss'):
            if boost:
                boost = dict(boost, faqs=boost['faqs'] + r['ek_sss'])
            else:
                r = dict(r, faqs=list(r.get('faqs') or []) + r['ek_sss'])
        if boost:
            body = boost['intro'] % {'cta': inline_cta()} + body + '<h2>Sık sorulan sorular</h2>' + faq_html(boost['faqs'])
            r = dict(r, title=boost['h1'])
        else:
            body = with_mid_cta(body, expert)
        crumbs = [('Ana Sayfa', '/')]
        if expert:
            crumbs.append(('Uzmanlarımız', '/uzmanlarimiz/'))
            hero = None
        elif r['type'] == 'post':
            crumbs.append(('Blog', '/blog/'))
            th = r.get('thumb')
            hero = opt(th, 1100) if th and os.path.exists(os.path.join(ROOT, th.lstrip('/'))) else None
        else:
            hero = None
        crumbs.append((r['title'], None))
        after = ''
        if expert:
            after = related_block('Diğer uzmanlarımız', expert_cards(exclude=p))
        elif r['type'] == 'post':
            others = benzer[p]
            after = related_block('Diğer yazılar', '<div class="blog-grid">%s</div>' % ''.join(blog_card(x) for x in others))
        else:
            after = related_block('Hizmetlerimiz', service_cards())
        if p in KISILIK and [q for q in KISILIK if q != p and q not in NOINDEX_SAYFA]:
            # Kişilik sayfaları birbirine bağlanır (önceden hiçbir sayfadan bağlantı almıyorlardı)
            after = related_block('Kişilik üzerine diğer sayfalar', '<ul class="ilgili-liste">%s</ul>' % ''.join(
                '<li><a href="%s">%s</a></li>' % (q, esc(next(x['title'] for x in recs if x['path'] == q))) for q in KISILIK if q != p and q not in NOINDEX_SAYFA)) + after
        kicker = expert['role'] if expert else ('Blog' if r['type'] == 'post' else '')
        extra_ld = None
        body += sister_html(p)
        # Uzman onaylı makalelerde metnin sonunda "Uzman kontrolü" satırı (merkez adına Psikolog Rojin Nazik)
        if r.get('uzman_kontrolu'):
            body += '<p class="faq-uzman">Uzman kontrolü: <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a> (merkez adına) · %s</p>' % fmt_date(r['uzman_kontrolu'])
        if r.get('faqs'):
            body += '<h2>Sık sorulan sorular</h2>' + faq_html(r['faqs'])
            extra_ld = [faq_ld(r['faqs'])]
        if boost:
            after = related_block('Çevre semtler', '<div class="area-chips">%s</div>' % ''.join('<a class="area-chip" href="%s">%s %s psikolog</a>' % (q, ICON['pin'], esc(a)) for a, q in AREAS if q != p)) + after
            write(p, article_page(r, body, crumbs, kicker='RN Psikoloji · Yaşamkent ofisi', lead=boost['lead'], extra_after=after,
                                  extra_ld=[faq_ld(boost['faqs'])], desc=boost['desc'], title_tag=boost['title']))
        else:
            write(p, article_page(r, body, crumbs, kicker=kicker, expert=expert, hero_img=hero, extra_after=after, extra_ld=extra_ld))
        pages.append((p, r.get('modified')))
    # anahtar kelime sayfaları
    for cfg in LANDINGS:
        write(cfg['path'], landing_page(cfg)); pages.append((cfg['path'], cfg.get('mod') or ('2026-10-01' if cfg['path'] in EXTRA else '2026-09-30')))
    # Elif Erdoğan – yeni sayfa
    _elif_ek = EKLER.get('/psikolog-elif-erdogan/', {})
    ELIF_TAM = ELIF_BODY + _elif_ek.get('html', '')
    elif_rec = {'type': 'page', 'path': '/psikolog-elif-erdogan/', 'title': 'Psikolog Elif Erdoğan', 'date': '2026-09-30', 'modified': _elif_ek.get('tarih', '2026-09-30'), 'html': ELIF_TAM}
    ex = EXPERTS[1]
    write(elif_rec['path'], article_page(elif_rec, ELIF_TAM.replace('<h2>Psikolog Elif Erdoğan</h2>', '<figure class="article-hero-img">%s</figure>' % img(opt(ex['img'], 720, 'psikolog-elif-erdogan'), ex['name'])),
                                         [('Ana Sayfa', '/'), ('Uzmanlarımız', '/uzmanlarimiz/'), ('Psikolog Elif Erdoğan', None)], kicker='Psikolog', expert=ex,
                                         extra_after=related_block('Diğer uzmanlarımız', expert_cards(exclude=elif_rec['path'])),
                                         desc='Psikolog Elif Erdoğan: yetişkin, ergen ve çift görüşmeleri, oyun terapisi ve psikolojik test. Yorumlar nerede okunur, ilk görüşme nasıl geçer? Yaşamkent ofisi.',
                                         title_tag='Psikolog Elif Erdoğan: Çalışma Alanları ve Yorumlar'))
    pages.append((elif_rec['path'], elif_rec['modified']))
    # blog listeleri
    write('/blog/', blog_index(posts, '/blog/')); pages.append(('/blog/', None))
    # /category/blog/ eski WordPress adresi: /blog/ ile aynı içerik olduğu için .htaccess'te /blog/'a 301 (2026-10-14)
    # KVKK aydınlatma metni ve gizlilik özeti (ortak metin: _kaynak/kvkk.py, Rojin sitesindekiyle aynı veri sorumlusu)
    import kvkk
    write('/kvkk/', article_page({'title': 'KVKK Aydınlatma Metni', 'path': '/kvkk/', 'date': '2026-10-13', 'modified': '2026-10-13', 'type': 'page'},
                                 kvkk.kvkk_govde(BRAND, 'cayyolupsikolog.com.tr', EMAIL), [('Ana Sayfa', '/'), ('KVKK Aydınlatma Metni', None)],
                                 desc='RN Psikoloji Çayyolu kişisel verilerin korunması (KVKK) aydınlatma metni: veri sorumlusu, işlenen veriler, amaçlar ve haklarınız.',
                                 title_tag='KVKK Aydınlatma Metni | %s' % BRAND).replace('index, follow, max-image-preview:large', 'noindex, follow'))  # yasal sayfa: dizine eklenmez (2 Kasım: 'konutkent psikolog'da gizlilik sayfası 1. çıkıyordu)
    write('/gizlilik/', article_page({'title': 'Gizlilik Politikası', 'path': '/gizlilik/', 'date': '2026-10-13', 'modified': '2026-10-13', 'type': 'page'},
                                     kvkk.gizlilik_govde('/kvkk/'), [('Ana Sayfa', '/'), ('Gizlilik Politikası', None)],
                                     desc='RN Psikoloji Çayyolu gizlilik yaklaşımı: hangi bilgileri neden istediğimiz ve nasıl koruduğumuz.',
                                     title_tag='Gizlilik Politikası | %s' % BRAND).replace('index, follow, max-image-preview:large', 'noindex, follow'))  # yasal sayfa: dizine eklenmez
    # 404
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(
        head('Sayfa bulunamadı | %s' % BRAND, 'Aradığınız sayfa bulunamadı.', '/404.html', noindex=True) + nav_html('') +
        '<section class="page-hero"><div class="wrap"><h1>Sayfa bulunamadı</h1><p class="page-lead">Aradığınız sayfa taşınmış olabilir. Ana sayfaya dönebilir ya da bize doğrudan ulaşabilirsiniz.</p><div class="btn-row hero-btns">%s%s</div><p><a class="text-link" href="/">Ana sayfa %s</a></p></div></section>' % (btn_call(), btn_wa(), ICON['arrow']) + footer_html())
    # Google'da değerlendirme sayfası (noindex; site haritasında yok; review_click yalnız GA4 bilgisi) — 2026-12-29
    _yc = 'https://search.google.com/local/writereview?placeid=ChIJP-9vo9o50xQRfWO1U64q174'
    _yk = 'https://search.google.com/local/writereview?placeid=ChIJkau86GhP0xQRYgLPgXePgB0'
    _ybtn = lambda b, u, t, alt: ('<a class="btn %s" data-yorum="%s" href="%s" target="_blank" rel="noopener" style="width:100%%;max-width:420px;justify-content:space-between">'
                                  '<span>%s<small style="display:block;font-weight:500;font-size:13px;opacity:.85">%s</small></span>%s</a>') % ('btn-call' if b == 'cayyolu' else 'btn-wa', b, u, t, alt, ICON['arrow'])
    os.makedirs(os.path.join(ROOT, 'yorum'), exist_ok=True)
    open(os.path.join(ROOT, 'yorum', 'index.html'), 'w', encoding='utf-8').write(
        head("Google'da Değerlendirme | %s" % BRAND, 'Görüşmelerimizle ilgili düşüncelerinizi Google’da paylaşabilirsiniz.', '/yorum/', noindex=True) + nav_html('') +
        '<section class="page-hero"><div class="wrap"><p class="eyebrow">RN Psikoloji</p><h1>Deneyiminizi paylaşmak ister misiniz?</h1>'
        '<p class="page-lead">Görüşmelerimizle ilgili düşüncelerinizi Google’da paylaşabilirsiniz. Yorumunuz isteğe bağlıdır; kimlik ya da görüşme ayrıntısı paylaşmanız gerekmez.</p>'
        '<div class="yorum-btns" style="display:grid;gap:10px;margin:18px 0">%s%s</div>'
        '<p style="font-size:14px;color:#5b6470">Randevu ve bilgi: <a href="tel:%s">%s</a></p></div></section>'
        '<script>(function(){var w=document.querySelector(".yorum-btns");if(!w)return;if(/[?&]s=kizilay/.test(location.search)){var k=w.querySelector("[data-yorum=kizilay]");if(k)w.insertBefore(k,w.firstChild)}'
        'w.addEventListener("click",function(e){var a=e.target.closest("[data-yorum]");if(a)(window.dataLayer=window.dataLayer||[]).push({event:"review_click",branch:a.getAttribute("data-yorum")})})})();</script>'
        % (_ybtn('cayyolu', _yc, 'Çayyolu – Yaşamkent ofisi', 'RN Psikoloji Çayyolu Şubesi'), _ybtn('kizilay', _yk, 'Kızılay ofisi', 'Psikolog Rojin Nazik'), PHONE_RAW, PHONE) + footer_html())
    # Google Ads'e özel sade açılış sayfaları (noindex; site haritasına eklenmez) — _kaynak/reklam.py
    import reklam
    print('reklam sayfaları:', ', '.join(reklam.cayyolu_yaz(ROOT)))
    # Kendini değerlendirme testleri (asıl adres Rojin'de; canonical) — _kaynak/testler.py
    import testler
    print('testler:', ', '.join(testler.bagimsiz_yaz(ROOT, 'cayyolu')))
    # sitemap + robots
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p, mod in pages:
        if p in NOINDEX_SAYFA: continue
        sm.append('<url><loc>%s%s</loc>%s</url>' % (SITE, p, ('<lastmod>%s</lastmod>' % mod) if mod else ''))
    sm.append('</urlset>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write('\n'.join(sm))
    open(os.path.join(ROOT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nDisallow: /_kaynak/\n\n# Yapay zekâ arama botları açıkça izinli (3 Ara)\nUser-agent: OAI-SearchBot\nUser-agent: ChatGPT-User\nUser-agent: GPTBot\nUser-agent: PerplexityBot\nUser-agent: ClaudeBot\nUser-agent: Claude-SearchBot\nUser-agent: Google-Extended\nUser-agent: Bingbot\nAllow: /\nDisallow: /_kaynak/\n\nSitemap: %s/sitemap.xml\n' % SITE)
    # 23 Kas 2026: Çayyolu sunucusu yük altında ara sıra 502 veriyor; ölçüm ve form betikleri
    # yüklenemezse 1,5 ve 4 sn sonra farklı adresle yeniden denenir (dönüşüm kaybını önler).
    yedekli_betikler(ROOT)
    kis27(ROOT)
    # sosyal paylaşım görseli
    opt('wp-content/uploads/2024/05/seans-odasi-1.jpg', 1200, 'og')
    print('sayfa:', len(pages))

# === KIŞ 2027 — "KIŞ SABAHI, YAŞAMKENT" (24 Kas 2026 – 10 Oca 2027 dahil; 11 Oca 00:00 TR'de kendiliğinden kapanır) ===
# Tek ayar: _kaynak/mevsim-ayar.json (mod: otomatik | acik | kapali). Kapatmak: mod "kapali" yapıp derleyin.
# Tarih kararı ziyaretçinin tarayıcısında verilir (önbellekteki eski HTML de zamanında kapanır). Önizleme: ?kis27=1 / ?kis27=0
# Başlık, H1, ana metin, bağlantılar ve yapılandırılmış veri değişmez; mevsim öğeleri .k27-y (yalnız temada görünür).
import kis27_kapi as _K
_K27 = _K.oku(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mevsim-ayar.json'))
_K27_CSS = '<style id="kis27">' + re.sub(r'\s*\n\s*', '', re.sub(r'/\*.*?\*/', '', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kis27_cayyolu.css'), encoding='utf-8').read(), flags=re.S)) + '</style>'
_K27_ODA = ('<figure class="k27-y k27-oda" role="img" aria-label="RN Psikoloji Çayyolu, Yaşamkent ofisindeki seans odası">'
            '<figcaption>Seans odası · Yaşamkent ofisi</figcaption></figure>')
_K27_NOT = '<p class="k27-y k27-not">Kış 2026–27 · Yaşamkent ofisi</p>'
_K27_ONYUKLE = [('/assets/img/kis27/oda-detay-480.webp', '(max-width:899px)', '/assets/img/kis27/oda-detay-480.webp 480w, /assets/img/kis27/oda-detay-780.webp 780w', '100vw'), ('/assets/img/kis27/oda-pencere-1100.webp', '(min-width:900px)')]
def kis27(kok):
    n = 0
    for kd, dirs, files in os.walk(kok):
        dirs[:] = [x for x in dirs if not x.startswith(('_', '.'))]
        for f in files:
            if not f.endswith('.html') or f == '404.html': continue
            yol = os.path.join(kd, f); h = open(yol, encoding='utf-8').read()
            if 'id="kis27-kapi"' in h or '</head>' not in h or '<meta charset' not in h: continue
            ev = os.path.relpath(yol, kok) == 'index.html'
            # viewport etiketinden SONRA: önyükleme medya sorgusu telefonda doğru genişlikle değerlendirilsin
            v = h.find('<meta name="viewport"')
            m = h.index('>', v if 0 < v < h.index('</head>') else h.index('<meta charset')) + 1
            h = h[:m] + _K.kapi(_K27, _K27_ONYUKLE if ev else None) + h[m:]
            h = h.replace('</head>', _K27_CSS + '</head>', 1)
            if ev:
                h = h.replace('<section class="hero">\n  <div class="wrap hero-grid">', '<section class="hero k27-ev">\n  <div class="wrap hero-grid">' + _K27_ODA, 1)
                h = h.replace('<p class="eyebrow">RN Psikoloji · Çayyolu Şubesi</p>', '<p class="eyebrow"><span class="k27-y">Kış 2026–27 · </span>RN Psikoloji · Çayyolu Şubesi</p>', 1)
                a = h.index('<div class="btn-row hero-btns">', h.index('k27-ev'))
                e = h.index('</div>', a)
                blok = h[a:e].replace('<div class="btn-row hero-btns">', '<div class="btn-row hero-btns" data-cta-area="hero">', 1)
                blok = blok.replace('<span>Hemen Ara · 0552 418 79 73</span>', '<span class="k27-g">Hemen Ara · 0552 418 79 73</span><span class="k27-y">Çayyolu ofisini ara<small>0552 418 79 73</small></span>', 1)
                h = h[:a] + blok + h[e:]
                assert 'k27-oda' in h and 'Çayyolu ofisini ara' in h, 'ana sayfa kancaları bulunamadı'
            else:
                # iç sayfa (page-hero) ve reklam sayfası (.acik): mevcut durum satırının hemen altına küçük not
                for k in ('<div class="open-status" data-open-status>', '<p class="acik"', '<div class="acik"'):
                    a = h.find(k)
                    if a > 0:
                        etiket = 'div' if k.startswith('<div') else 'p'
                        e = h.index('</%s>' % etiket, a) + len(etiket) + 3
                        h = h[:e] + _K27_NOT + h[e:]
                        break
            open(yol, 'w', encoding='utf-8').write(h); n += 1
    print('kış 2027 kapısı:', n, 'sayfa · mod:', _K27['mod'])

def yedekli_betikler(kok):
    import re as _re
    desen = _re.compile(r'<script src="(/assets/js/(?:ads-conversion|pusula|after-hours|vitrin|site)\.js\?v=[^"]+)"((?: data-pos="[^"]*")?) defer></script>')
    def degis(m):
        src, ek = m.group(1), m.group(2)
        oe = ("var t=this,n=+(t.dataset.yd||0)+1;if(n>2)return;setTimeout(function(){var s=document.createElement('script');"
              "s.src='%s&yd='+n;s.dataset.yd=n;%ss.onerror=t.onerror;document.head.appendChild(s)},n*1500)") % (src, "s.setAttribute('data-pos','bottom');" if 'bottom' in ek else '')
        return '<script src="%s"%s defer onerror="%s"></script>' % (src, ek, oe)
    n = 0
    for kd, dirs, files in os.walk(kok):
        dirs[:] = [x for x in dirs if not x.startswith(('_', '.'))]
        for f in files:
            if not f.endswith('.html'): continue
            yol = os.path.join(kd, f); h = open(yol, encoding='utf-8').read()
            if 'onerror="var t=this,n=' in h: continue
            h2 = desen.sub(degis, h)
            if h2 != h: open(yol, 'w', encoding='utf-8').write(h2); n += 1
    print('yedekli betik:', n, 'sayfa')


if __name__ == '__main__':
    main()
