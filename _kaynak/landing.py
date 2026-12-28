# -*- coding: utf-8 -*-
"""Anahtar kelime sayfaları (semt ve hizmet odaklı).
Search Console'da zayıf kalan aramalar için yazılmış özgün içerikler.
build.py tarafından içe aktarılır."""

# Ortak sözlük alanları:
# path, kw (ana arama), h1, title, desc, lead, body (HTML), faqs [(soru, cevap)], near [(ad, yol)]

LANDINGS = [
{
 'path': '/umitkoy-psikolog/',
 'kw': 'Ümitköy psikolog',
 'h1': 'Ümitköy Psikolog',
 'title': 'Ümitköy Psikolog | Otoparklı Ofis, Hafta Sonu – RN Psikoloji',
 'desc': "Ümitköy'e birkaç dakika mesafedeki ofisimizde yetişkin, çift, çocuk ve ergen görüşmeleri. Pazartesi – Pazar 09:00 – 22:00. Randevu: 0552 418 79 73.",
 'lead': "Ümitköy'de yaşıyor ya da çalışıyorsanız, Dumlupınar Bulvarı üzerindeki ofisimiz size çok yakın. Yetişkin, çift, çocuk ve ergen görüşmeleri için hafta içi ve cumartesi randevu verebiliyoruz.",
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Ümitköy'den psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Ümitköy'den ofisimize kısa bir mesafede ulaşılır. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>Ümitköy'den en sık iş stresi, ebeveynlik ve çift ilişkisindeki gerginlikler için başvuruluyor; çocuk ve ergen görüşmeleri de yapılır.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_umitkoy"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20%%C3%%9Cmitk%%C3%%B6y%%27den%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Ümitköy'de psikolog arayanlar için kısa bilgi</h2>
<p>Ümitköy; üniversitelere, iş merkezlerine ve Eskişehir Yolu'na yakınlığıyla hem öğrencilerin hem de yoğun tempoda çalışan ailelerin tercih ettiği bir semt. Bu tempo; iş stresi, uykusuzluk, ilişkide iletişim sorunları ya da çocukların okul uyumu gibi konuları gündelik hayatın parçası hâline getirebiliyor. RN Psikoloji Çayyolu şubesi, Ümitköy'den gelen danışanlarımızın trafiğe takılmadan, uzun yol yapmadan ulaşabileceği bir konumda.</p>
<p>Görüşmeler randevu ile ve yüz yüze yapılır. İlk adımı atmak için telefonla aramanız ya da WhatsApp'tan kısa bir mesaj bırakmanız yeterli; başvuru nedeninize göre size uygun uzmanı ve saati birlikte belirleriz.</p>
<div class="route-box"><h3>Ümitköy'den ofisimize ulaşım</h3><ul>
<li>Ofisimiz Konutkent'te, <b>Dumlupınar Bulvarı No:399</b> adresinde, Ümitköy'ün hemen batısında yer alır.</li>
<li>Özel araçla Eskişehir Yolu üzerinden kısa bir sürüş mesafesindedir; binada <b>ücretsiz otopark</b> vardır.</li>
<li>Toplu taşımada Eskişehir Yolu güzergâhındaki metro ve otobüs hatlarını kullanabilirsiniz.</li>
</ul></div>
<h2>Ümitköy'den gelen danışanlarımızın en sık başvuru nedenleri</h2>
<ul class="topic-grid">
<li><b>Kaygı ve stres:</b> iş yükü, sınav dönemi, sürekli tetikte olma hâli</li>
<li><b>İlişki ve evlilik:</b> iletişim kopukluğu, güven, tekrar eden tartışmalar</li>
<li><b>Ergenlik dönemi:</b> okul motivasyonu, ekran kullanımı, aileyle çatışma</li>
<li><b>Çocuklarda uyum:</b> okula başlama, kardeş kıskançlığı, öfke nöbetleri</li>
<li><b>Yaşam geçişleri:</b> taşınma, iş değişikliği, ayrılık ve yas</li>
<li><b>Özgüven:</b> kendini ifade etme, sınır koyma, sosyal ortamlarda zorlanma</li>
</ul>
%(cta)s
<h2>Size uygun uzmanı nasıl belirliyoruz?</h2>
<p>Ofisimizde görüşme yürüten psikologlarımız farklı yaş gruplarında ve farklı konularda deneyim sahibidir. Yetişkin bireysel görüşmeler ve çift çalışmaları için kurucu psikoloğumuz <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>; ergen, çift görüşmeleri ve oyun terapisi için <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> ile randevu alabilirsiniz. Hangisinin size uygun olduğundan emin değilseniz, kısaca durumunuzu anlatmanız yeterli.</p>
%(cta)s
<h2>İlk görüşmede neler olur?</h2>
<p>İlk görüşme bir tanışma ve değerlendirme görüşmesidir. Sizi buraya getiren konu, ne zamandır sürdüğü, günlük hayatınızı nasıl etkilediği ve görüşmelerden beklentileriniz konuşulur. Görüşmenin sonunda nasıl bir yol izleneceği, görüşmelerin sıklığı ve süreç hakkında net bir bilgi alırsınız. Her şey gizlilik ilkesi çerçevesinde yürütülür.</p>
<h2>Ümitköy psikolog fiyatları ve ücretleri</h2>
<p>Görüşme ücretleri uzmana ve görüşme türüne (bireysel, çift, çocuk-ergen) göre değişir. Güncel ücret bilgisini WhatsApp'tan yazarak ya da arayarak hemen öğrenebilirsiniz; telefonda size uygun gün ve saati de birlikte planlarız.</p>
''',
 'faqs': [
  ("Ümitköy'e en yakın ofisiniz nerede?", "Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399 Kat:28 Daire:121 adresindedir. Ümitköy'e birkaç dakikalık sürüş mesafesindedir ve ücretsiz otopark vardır."),
  ("Ümitköy'den akşam saatlerinde görüşmeye gelebilir miyim?", "Evet. Görüşmeler Pazartesi – Pazar 09:00 – 22:00 arasında yapılır; iş çıkışı saatleri için erken aramanızı öneririz."),
  ("Ergen çocuğum için randevu alabilir miyim?", "Evet. Ergen görüşmelerinde önce ebeveynle kısa bir ön görüşme yapılır, ardından gencin kendisiyle görüşmeler planlanır."),
  ("Çift olarak birlikte gelebilir miyiz?", "Evet. Çift görüşmeleri iki tarafın birlikte katılımıyla yapılır; gerektiğinde bireysel görüşmeler de planlanabilir."),
  ("Randevu için ne yapmam gerekiyor?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz. Kısaca başvuru nedeninizi paylaşmanız yeterli."),
 ],
},
{
 'path': '/yasamkent-psikolog/',
 'kw': 'Yaşamkent psikolog',
 'h1': 'Yaşamkent Psikolog',
 'title': 'Yaşamkent Psikolog | RN Psikoloji Yaşamkent Ofisi – Randevu',
 'desc': "Yaşamkent ofisimizde yüz yüze psikolojik danışmanlık: yetişkin, çift, aile, çocuk ve ergen. Ücretsiz otopark. Pazartesi – Pazar 09:00 – 22:00. Tel: 0552 418 79 73.",
 'lead': "RN Psikoloji'nin Yaşamkent ofisi, Dumlupınar Bulvarı üzerinde, Yaşamkent ve Konutkent'in kesiştiği noktada. Yakınınızda, randevulu ve yüz yüze psikolojik danışmanlık.",
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Yaşamkent'te psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Yaşamkent'e en yakın ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>Yaşamkent'ten yetişkinler kaygı ve yoğun iş temposu, aileler ise çocuklarının okul ve davranış konuları için sık başvuruyor.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_yasamkent"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Ya%%C5%%9Famkent%%27ten%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Yaşamkent'te, yürüme ve kısa sürüş mesafesinde</h2>
<p>Yaşamkent'te psikolog ararken çoğu kişi için en önemli iki şey, güvenilir bir uzman ve düzenli gelebileceği bir konum. Görüşmelerin etkili olması için süreklilik önemli; bu yüzden eve ya da işe yakın bir ofis, sürecin aksamadan devam etmesini kolaylaştırır. Yaşamkent ofisimiz tam da bu ihtiyaç için burada.</p>
<p>Ofisimizde yetişkin bireysel görüşmeler, çift ve aile görüşmeleri ile çocuk ve ergen görüşmeleri yapılır. Sakin, aydınlık ve mahremiyete uygun seans odalarımızda, randevu saatinize göre sizi bekleme yaşatmadan karşılamaya özen gösteririz.</p>
<div class="route-box"><h3>Ofis bilgileri</h3><ul>
<li><b>Adres:</b> Konutkent, Dumlupınar Blv. No:399 Kat:28 Daire:121, Çankaya / Ankara</li>
<li><b>Görüşme günleri:</b> Pazartesi – Pazar, 09:00 – 22:00</li>
<li><b>Otopark:</b> Ücretsiz otopark mevcut</li>
<li>Yaşamkent'in tüm sitelerinden ve Konutkent'ten kısa sürede ulaşılır.</li>
</ul></div>
<h2>Yaşamkent ofisimizde hangi konularda destek alabilirsiniz?</h2>
<ul class="topic-grid">
<li><b>Bireysel danışmanlık:</b> kaygı, stres, özgüven, öfke yönetimi</li>
<li><b>Çift ve evlilik:</b> iletişim, güven, evlilik öncesi hazırlık</li>
<li><b>Aile görüşmeleri:</b> ebeveynlik, sınırlar, aile içi iletişim</li>
<li><b>Çocuk:</b> oyun terapisi, okul uyumu, duygu düzenleme</li>
<li><b>Ergen:</b> sınav kaygısı, akran ilişkileri, kimlik arayışı</li>
<li><b>Zor dönemler:</b> boşanma, kayıp ve yas, iş değişikliği</li>
</ul>
%(cta)s
<h2>Neden RN Psikoloji?</h2>
<p>RN Psikoloji, kurucusu <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>'in uzun yıllara dayanan danışmanlık deneyimi üzerine kurulu. Rojin Nazik'in televizyon programlarına katılımları, gazete röportajları ve yayımlanmış kitapları, psikolojiyi herkesin anlayabileceği bir dille aktarma çabasının parçası. Ekibimizde <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> de görüşme yürütüyor.</p>
<p>Her başvuruyu kendi koşulları içinde değerlendiriyor, hazır kalıplar yerine kişiye özel bir görüşme planı oluşturuyoruz. Bilimsel temelli yöntemleri esas alıyor, gizliliği ve etik ilkeleri sürecin merkezinde tutuyoruz.</p>
%(cta)s
<h2>Randevu nasıl alınır?</h2>
<p>Telefonla aradığınızda ya da WhatsApp'tan yazdığınızda size birkaç kısa soru sorarız: görüşmeyi kimin için istediğiniz, genel olarak hangi konuda destek aradığınız ve hangi gün ve saatlerin size uyduğu. Buna göre uygun uzman ve randevu saati belirlenir. Mesai dışında yazdığınız mesajlara ilk mesai saatinde dönüş yapılır.</p>
''',
 'faqs': [
  ("Yaşamkent ofisiniz tam olarak nerede?", "Konutkent, Dumlupınar Bulvarı No:399 Kat:28 Daire:121, Çankaya / Ankara adresindeyiz. Yol tarifi için sayfadaki “Yol tarifi al” bağlantısını kullanabilirsiniz."),
  ("Yaşamkent'te hangi günler görüşme yapılıyor?", "Pazartesi – Pazar, 09:00 – 22:00 saatleri arasında randevu ile görüşme yapılır."),
  ("Otopark var mı?", "Evet, ücretsiz otopark mevcuttur."),
  ("Çocuğum için hangi uzmanla görüşmeliyim?", "Çocuk ve ergen görüşmeleri için Psikolog Elif Erdoğan ile randevu alabilirsiniz. Kısaca durumu paylaşırsanız size uygun uzmanı öneririz."),
  ("Ücret bilgisini nasıl öğrenebilirim?", "WhatsApp'tan yazarak ya da 0552 418 79 73 numarasını arayarak güncel ücret bilgisini öğrenebilirsiniz."),
 ],
},
{
 'path': '/konutkent-psikolog/',
 'kw': 'Konutkent psikolog',
 'h1': 'Konutkent Psikolog',
 'title': 'Konutkent Psikolog | RN Psikoloji – Dumlupınar Bulvarı, Randevu',
 'desc': "Konutkent'te, Dumlupınar Bulvarı üzerindeki ofisimizde yetişkin, çift, çocuk ve ergen görüşmeleri. Pazartesi – Pazar 09:00 – 22:00. Randevu: 0552 418 79 73.",
 'lead': "Ofisimiz Konutkent'in içinde, Dumlupınar Bulvarı No:399'da. Konutkent sitelerinden birkaç dakikada ulaşabileceğiniz, sakin ve mahremiyete önem veren bir ortamda görüşüyoruz.",
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Konutkent'te psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Ofisimiz doğrudan Konutkent'te, Dumlupınar Bulvarı No:399 Kat:28'dedir; binada ücretsiz otopark bulunur.</li><li>Konutkent'ten evden çalışan yetişkinler, çiftler ve okul çağında çocuğu olan aileler sık başvuruyor.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_konutkent"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Konutkent%%27ten%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Konutkent'te mahallenizdeki psikolog</h2>
<p>Konutkent, site yaşamının yoğun olduğu, ailelerin ve çalışan profesyonellerin bir arada yaşadığı bir bölge. Böyle bir çevrede psikolojik destek almak isteyen birçok kişi, hem yakın hem de gizliliğe özen gösterilen bir yer arıyor. RN Psikoloji Çayyolu şubesi Konutkent'in tam içinde; randevu saatleri, danışanların birbirleriyle karşılaşmayacağı şekilde planlanır.</p>
<p>Yakınlık, psikolojik danışmanlıkta küçümsenmeyecek bir avantajdır: yol ve trafik yükü azaldıkça görüşmelere düzenli devam etmek kolaylaşır. Konutkent'ten gelen danışanlarımızın çoğu iş çıkışı ya da cumartesi saatlerini tercih ediyor.</p>
<div class="route-box"><h3>Konutkent'ten ulaşım</h3><ul>
<li><b>Adres:</b> Dumlupınar Blv. No:399 Kat:28 Daire:121, Konutkent</li>
<li>Konutkent sitelerinden birkaç dakikalık yürüme veya sürüş mesafesi</li>
<li>Ücretsiz otopark</li>
</ul></div>
<h2>Konutkent'ten en sık başvurulan konular</h2>
<ul class="topic-grid">
<li><b>İş ve kariyer stresi:</b> tükenmişlik, performans kaygısı</li>
<li><b>Ebeveynlik:</b> sınır koyma, ekran süresi, uyku düzeni</li>
<li><b>Çift ilişkisi:</b> çocuk sonrası değişen ilişki dengesi</li>
<li><b>Ergenler:</b> okul başarısı, sınav dönemi, sosyal medya</li>
<li><b>Kaygı:</b> panik hissi, sürekli endişe, beden duyumlarına odaklanma</li>
<li><b>Kayıp ve yas:</b> bir yakının kaybı sonrası uyum</li>
</ul>
%(cta)s
<h2>Görüşmeler nasıl ilerler?</h2>
<p>İlk görüşmede sizi dinler, başvuru nedeninizi ve beklentilerinizi birlikte netleştiririz. Sonraki görüşmelerde belirlenen hedefler doğrultusunda, kişiye özel ve bilimsel temelli bir yol izlenir. Görüşmelerin sıklığı ve süreci ihtiyacınıza göre planlanır; her aşamada sorularınızı rahatça sorabilirsiniz.</p>
%(cta)s
<h2>Uzmanlarımız</h2>
<p>Kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a> yetişkin, çift ve aile görüşmeleri yürütür. <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> yetişkin, ergen ve çift görüşmeleri ile oyun terapisi alanında çalışır.</p>
''',
 'faqs': [
  ("Konutkent'te ofisiniz hangi binada?", "Dumlupınar Bulvarı No:399, Kat:28, Daire:121 adresindeyiz. Yol tarifi bağlantısıyla doğrudan navigasyon başlatabilirsiniz."),
  ("Cumartesi günü görüşme yapılıyor mu?", "Evet, Cumartesi de dahil olmak üzere Pazartesi – Pazar 09:00 – 22:00 arasında randevu verilir."),
  ("Görüşmeler gizli mi?", "Evet. Görüşmelerde konuşulanlar etik ilkeler ve gizlilik çerçevesinde korunur."),
  ("Çocuk ve ergen görüşmesi yapıyor musunuz?", "Evet. Çocuklarla oyun terapisi yaklaşımıyla, ergenlerle yaşlarına uygun yöntemlerle çalışılır; ebeveyn görüşmeleri de sürecin parçasıdır."),
 ],
},
{
 'path': '/incek-psikolog/',
 'kw': 'İncek psikolog',
 'h1': 'İncek Psikolog',
 'title': 'İncek Psikolog | RN Psikoloji – Çocuk, Ergen, Aile ve Yetişkin',
 'desc': "İncek'e yakın ofisimizde çocuk, ergen, aile, çift ve yetişkin görüşmeleri. Ücretsiz otopark, Pazartesi – Pazar 09:00 – 22:00. Randevu: 0552 418 79 73.",
 'lead': "İncek'ten gelen danışanlarımız için Yaşamkent ofisimiz kısa bir sürüş mesafesinde. Özellikle çocuklu aileler, çiftler ve yetişkinler için randevulu, yüz yüze psikolojik danışmanlık.",
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: İncek'ten psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>İncek'ten ofisimize araçla ulaşılır. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>İncek'teki ailelerden en sık çocuk, ergen ve ebeveyn görüşmeleri için başvuru alıyoruz; yetişkin ve çift görüşmeleri de yapılır.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_incek"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20%%C4%%B0ncek%%27ten%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>İncek'te yaşayan aileler için psikolojik destek</h2>
<p>İncek, son yıllarda genç ailelerin ve çocuklu hanelerin yoğun olarak yerleştiği, doğayla iç içe ama şehir merkezine uzak bir yaşam alanı. Bu mesafe, gündelik ihtiyaçlar için olduğu gibi psikolojik destek için de yakın bir seçenek bulmayı önemli hâle getiriyor. Yaşamkent ofisimiz, İncek'ten merkeze inmeden ulaşabileceğiniz bir konumda.</p>
<p>Taşınma ve yeni bir çevreye uyum, okul değişikliği, iki ebeveynin de çalıştığı yoğun bir aile düzeni ya da çift ilişkisinde biriken yorgunluk; İncek'ten gelen danışanlarımızla en sık konuştuğumuz konular arasında.</p>
<div class="route-box"><h3>İncek'ten ofisimize</h3><ul>
<li>Ofisimiz Konutkent, Dumlupınar Bulvarı No:399'dadır.</li>
<li>İncek'ten Yaşamkent yönüne doğru kısa bir sürüşle ulaşılır; şehir merkezi trafiğine girmeniz gerekmez.</li>
<li>Ücretsiz otopark mevcuttur, randevunuza zamanında yetişmeniz kolaylaşır.</li>
</ul></div>
<h2>İncek'ten başvuran ailelerin en sık ihtiyaçları</h2>
<ul class="topic-grid">
<li><b>Okul öncesi ve ilkokul çağı:</b> uyum, ayrılık kaygısı, öfke</li>
<li><b>Ergenlik:</b> motivasyon, ekran bağımlılığı, sınav stresi</li>
<li><b>Ebeveyn danışmanlığı:</b> tutarlı sınırlar, ortak tutum</li>
<li><b>Çift ilişkisi:</b> iş ve ev yükünün paylaşımı, iletişim</li>
<li><b>Yetişkin:</b> kaygı, yalnızlık hissi, yaşam geçişleri</li>
<li><b>Aile görüşmeleri:</b> kardeş ilişkileri, aile içi çatışma</li>
</ul>
%(cta)s
<h2>Çocuğunuz için doğru uzman</h2>
<p>Çocuk ve ergen görüşmelerinde ilk adım genellikle ebeveynle yapılan bir ön görüşmedir. Çocuğunuzun gelişim öyküsü, okul ve evdeki durumu dinlenir; ardından çocuğunuzla yaşına uygun yöntemlerle, küçük yaş grubunda oyun terapisi yaklaşımıyla görüşmeler planlanır. Bu alanda <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> ile çalışabilirsiniz. Yetişkin, çift ve aile görüşmeleri için kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a> ile randevu alabilirsiniz.</p>
%(cta)s
<h2>Randevu ve bilgi</h2>
<p>Hangi uzmanın size uygun olduğunu bilmiyorsanız sorun değil. Arayın ya da WhatsApp'tan kısaca yazın; ihtiyacınıza göre yönlendirme yapalım. Güncel ücret bilgisini de aynı şekilde öğrenebilirsiniz.</p>
''',
 'faqs': [
  ("İncek'ten ofisinize ne kadar sürede ulaşırım?", "Trafiğe bağlı olarak değişmekle birlikte, İncek'ten Konutkent'teki ofisimize kısa bir sürüşle ulaşılır. Ücretsiz otopark mevcuttur."),
  ("Çocuğum için ilk görüşmeye kim gelmeli?", "Genellikle ilk görüşme ebeveynlerle yapılır. Çocuğunuzla görüşmeler bu ön değerlendirmeden sonra planlanır."),
  ("Oyun terapisi yapıyor musunuz?", "Evet. Küçük yaştaki çocuklarla oyun terapisi yaklaşımıyla çalışılır."),
  ("Hafta sonu randevu var mı?", "Cumartesi günleri de 09:00 – 22:00 arasında randevu verilmektedir."),
 ],
},
{
 'path': '/beysukent-psikolog/',
 'kw': 'Beysukent psikolog',
 'h1': 'Beysukent Psikolog',
 'title': 'Beysukent Psikolog ve Psikolojik Danışmanlık | RN Psikoloji',
 'desc': "Beysukent'e yakın ofisimizde yetişkin, üniversite öğrencisi, çift ve ergen görüşmeleri. Pazartesi – Pazar 09:00 – 22:00. Randevu: 0552 418 79 73.",
 'lead': "Beysukent'e yakın Yaşamkent ofisimizde; yetişkinler, üniversite öğrencileri, çiftler ve ergenler için randevulu, yüz yüze psikolojik danışmanlık.",
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Beysukent'ten psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Beysukent'ten ofisimize kısa bir mesafede ulaşılır. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>Beysukent'ten gençler, üniversite öğrencileri ve birlikte yaşamaya yeni başlayan çiftler sık başvuruyor.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_beysukent"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Beysukent%%27ten%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Beysukent ve çevresinden gelen danışanlarımız</h2>
<p>Beysukent, üniversite yerleşkelerine yakınlığıyla öğrencilerin, akademisyenlerin ve ailelerin bir arada yaşadığı bir semt. Bu çeşitlilik, psikolojik destek ihtiyaçlarına da yansıyor: bir yanda sınav ve gelecek kaygısı yaşayan gençler, diğer yanda iş ve aile sorumluluklarını dengelemeye çalışan yetişkinler.</p>
<p>RN Psikoloji Çayyolu şubesi, Beysukent'e yakın konumuyla her iki gruba da ulaşılabilir bir seçenek sunuyor. Görüşmeler yüz yüze, randevu ile ve gizlilik ilkesine bağlı kalınarak yapılır.</p>
<div class="route-box"><h3>Beysukent'ten ulaşım</h3><ul>
<li>Ofisimiz Konutkent, Dumlupınar Bulvarı No:399 Kat:28'dedir.</li>
<li>Beysukent'ten Eskişehir Yolu bağlantısıyla kısa bir sürüş mesafesindedir.</li>
<li>Ücretsiz otopark mevcuttur.</li>
</ul></div>
<h2>Koru ve çevresinden gelenler için</h2>
<p>Ofisimiz Beysukent'in yanı sıra Koru'ya da yakındır; Bilkent ve Beytepe için ayrıca <a href="/bilkent-psikolog/">Bilkent psikolog</a> sayfamıza bakabilirsiniz. Üniversite yerleşkelerinde okuyan öğrenciler, akademisyenler ve Koru'daki siteler ile Eskişehir Yolu üzerindeki iş merkezlerinde çalışanlar Yaşamkent ofisimize kısa sürede ulaşabilir. Ders ve iş programına uygun saatleri telefonda birlikte planlayabiliriz; şehir dışı dönemlerde görüşmelere <a href="/online-terapi/">online</a> devam etmek de mümkündür.</p>
<h2>Beysukent'ten en sık başvurulan konular</h2>
<ul class="topic-grid">
<li><b>Üniversite dönemi:</b> uyum, yalnızlık, akademik baskı</li>
<li><b>Gelecek kaygısı:</b> kariyer seçimi, karar vermede zorlanma</li>
<li><b>Sınav kaygısı:</b> lise ve üniversite sınav dönemleri</li>
<li><b>İlişkiler:</b> romantik ilişkiler, ayrılık, bağlanma</li>
<li><b>Yetişkin:</b> iş stresi, tükenmişlik, özgüven</li>
<li><b>Aile:</b> ebeveyn-genç iletişimi, evden ayrılma süreci</li>
</ul>
%(cta)s
%(cta)s
<h2>Genç yetişkinlerle çalışırken</h2>
<p>Üniversite yılları; bağımsızlaşma, kimlik ve ilişkiler açısından yoğun bir dönem. Bu dönemde yaşanan zorlanmalar çoğu zaman “geçer” diye ertelenir. Oysa erken dönemde alınan destek; kaygıyla baş etme, ilişkilerde sağlıklı sınırlar kurma ve karar verme becerilerini güçlendirebilir. Görüşmelerde gencin kendi hedefleri merkeze alınır.</p>
<h2>Uzman seçimi ve randevu</h2>
<p>Yetişkin ve çift görüşmeleri için <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>, ergen ve genç yetişkinlerle çalışmak için <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> ile görüşebilirsiniz. Randevu için arayabilir veya WhatsApp'tan yazabilirsiniz.</p>
''',
 'faqs': [
  ("Beysukent'e en yakın ofisiniz nerede?", "Konutkent, Dumlupınar Bulvarı No:399 Kat:28 Daire:121 adresindeki Yaşamkent ofisimiz Beysukent'e kısa bir sürüş mesafesindedir."),
  ("Üniversite öğrencileriyle görüşüyor musunuz?", "Evet. Uyum, kaygı, ilişkiler ve gelecek planlaması gibi konularda genç yetişkinlerle görüşmeler yapılır."),
  ("Sınav kaygısı için destek alabilir miyim?", "Evet. Lise ve üniversite öğrencilerinde sınav kaygısı sık başvuru nedenlerindendir; kaygıyı yönetmeye yönelik çalışılır."),
  ("Randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
},
{
 'path': '/bilkent-psikolog/',
 'kw': 'Bilkent psikolog',
 'mod': '2026-10-07',
 'h1': 'Bilkent ve Beytepe Psikolog',
 'title': 'Bilkent Psikolog | Beytepe, Üniversite Öğrencileri – RN Psikoloji',
 'desc': "Bilkent ve Beytepe'ye yakın Yaşamkent ofisimizde üniversite öğrencileri, akademisyenler ve yetişkinlerle yüz yüze ya da online görüşme. Randevu: 0552 418 79 73.",
 'lead': "Bilkent ve Hacettepe Beytepe yerleşkelerine yakın Yaşamkent ofisimizde; öğrenciler, akademisyenler ve bölgede yaşayan yetişkinler için randevulu psikolojik danışmanlık.",
 'body': """
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Bilkent ve Beytepe'den psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Bilkent ve Beytepe'den ofisimize araçla ulaşılır. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>Öğrenciler sınav kaygısı, uyum ve yalnızlık; akademisyenler ve çalışanlar iş yükü ve tükenmişlik için sık başvuruyor.</li><li>Ders ve iş programına göre akşam ve hafta sonu saatleri planlanabilir; yoğun dönemlerde görüşmeler online sürdürülebilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_bilkent"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Bilkent%%27ten%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Bilkent ve Beytepe'den gelen danışanlarımız</h2>
<p>Bilkent ve Beytepe çevresi; üniversite öğrencileri, akademisyenler ve sitelerde yaşayan ailelerden oluşan bir bölge. Başvurular da bu yapıyı yansıtıyor: Akademik baskı ve sınav dönemleri, şehre ve yurda uyum, yalnızlık, ilişkiler ve gelecek kaygısı en sık konuşulan konular arasında.</p>
<p>RN Psikoloji'nin Yaşamkent ofisi, Bilkent ve Beytepe ile aynı bulvar (Eskişehir Yolu) üzerindedir; M2 metrosuyla Koru'ya, oradan otobüs ya da taksiyle kısa sürede ulaşılır. Ders ve iş programına uygun saatleri birlikte planlarız; dönem arası ya da şehir dışındayken görüşmelere <a href="/online-terapi/">online</a> devam etmek mümkündür.</p>
<div class="route-box"><h3>Bilkent ve Beytepe'den ulaşım</h3><ul>
<li>Ofisimiz Konutkent, Dumlupınar Bulvarı No:399 Kat:28'dedir. Bilkent ve ODTÜ ile aynı bulvar (Eskişehir Yolu) üzerindedir.</li>
<li><b>Metroyla:</b> M2 Kızılay–Koru hattında Bilkent ya da Beytepe durağından Koru yönüne binip son durak Koru'da inin. Koru metro çıkışındaki EGO duraklarından otobüsle ya da kısa bir taksi yolculuğuyla Konutkent'e ulaşabilirsiniz. Güncel hat ve saatleri EGO CEP'TE uygulamasından kontrol edebilirsiniz.</li>
<li><b>Araçla:</b> Eskişehir Yolu (Dumlupınar Bulvarı) üzerinden Koru yönüne devam edin; binada ücretsiz otopark mevcuttur.</li>
<li>Pazartesi – Pazar 09:00 – 22:00 arasında, akşam saatleri dahil randevu verilir.</li>
</ul></div>
<h2>Üniversite döneminde sık başvurulan konular</h2>
<ul class="topic-grid">
<li><b>Akademik baskı:</b> sınav dönemleri, erteleme, motivasyon kaybı</li>
<li><b>Uyum:</b> yeni şehir, yurt ve ev hayatı, yalnızlık</li>
<li><b>Kaygı ve panik:</b> sunum, sınav ve sosyal ortamlarda kaygı</li>
<li><b>İlişkiler:</b> romantik ilişkiler, ayrılık, aile ile iletişim</li>
<li><b>Gelecek kaygısı:</b> bölüm, kariyer ve karar verme</li>
<li><b>Akademisyenler:</b> iş yükü, tükenmişlik, iş–aile dengesi</li>
</ul>
%(cta)s
<h2>Gizlilik ve öğrenciler</h2>
<p>Görüşmelerde konuşulanlar etik kurallar çerçevesinde gizli tutulur; 18 yaşını doldurmuş bir öğrencinin görüşmeleri hakkında aileyle bilgi paylaşılmaz. Üniversitelerin psikolojik danışmanlık birimleri de değerli bir kaynaktır; daha düzenli ve uzun soluklu bir çalışma ya da kampüs dışında bir alan isteyenler için ofisimiz bir seçenek sunar.</p>
%(cta)s
<h2>Uzman seçimi ve randevu</h2>
<p>Yetişkin ve çift görüşmeleri için <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>, genç yetişkin ve ergenlerle çalışmak için <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> ile görüşebilirsiniz. Komşu semtler için <a href="/beysukent-psikolog/">Beysukent</a> ve <a href="/umitkoy-psikolog/">Ümitköy</a> sayfalarımıza da göz atabilirsiniz.</p>
""",
 'faqs': [
  ("Bilkent ve Beytepe'ye en yakın ofisiniz nerede?", "Konutkent, Dumlupınar Bulvarı No:399 Kat:28 Daire:121 adresindeki Yaşamkent ofisimiz, Eskişehir Yolu üzerinden kısa bir sürüş mesafesindedir."),
  ("Üniversite öğrencileriyle görüşüyor musunuz?", "Evet. Akademik baskı, uyum, kaygı, ilişkiler ve gelecek planlaması gibi konularda öğrencilerle görüşmeler yapılır."),
  ("Görüşmelerim aileme bildirilir mi?", "Hayır. 18 yaşını doldurmuş danışanların görüşmeleri etik kurallar çerçevesinde gizli tutulur ve izniniz olmadan kimseyle paylaşılmaz."),
  ("Dönem arasında şehir dışındayken görüşmeye devam edebilir miyim?", "Evet. Görüşmelere online olarak devam etmek mümkündür."),
 ],
},
{
 'path': '/eryaman-psikolog/',
 'kw': 'Eryaman psikolog',
 'mod': '2026-10-07',
 'h1': 'Eryaman ve Etimesgut Psikolog',
 'title': "Eryaman Psikolog | Online ve Yaşamkent'te Yüz Yüze – RN Psikoloji",
 'desc': "Eryaman ve Etimesgut'tan online psikolog görüşmesi ya da Yaşamkent ofisinde yüz yüze (araçla ~20–30 dk, ücretsiz otopark). Yetişkin, çift, çocuk ve ergen.",
 'lead': "Eryaman ve Etimesgut'tan gelen danışanlar için Yaşamkent ofisimizde yüz yüze; yoğun günlerde online psikolojik danışmanlık.",
 'body': """
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Eryaman'dan psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Ofisimiz Eryaman'da değil, Yaşamkent'te (Konutkent, Dumlupınar Bulvarı No:399); Eryaman'dan araçla trafiğe bağlı olarak genellikle 20–30 dakika sürer ve binada ücretsiz otopark vardır.</li><li>Her hafta yola çıkmak zor olduğunda aynı uzmanla online görüşme yapılabilir; pek çok danışan ilk görüşmeyi yüz yüze yapıp sonra online ya da dönüşümlü devam eder.</li><li>Yetişkin, çift, aile, çocuk ve ergen görüşmeleri yapılır; randevular her gün 09:00–22:00 arasında planlanabilir.</li></ul></div>
<h2>Eryaman ve Etimesgut'tan gelen danışanlarımız</h2>
<p>Eryaman ve Etimesgut, genç ailelerin ve çalışan yetişkinlerin yoğun olduğu, hızla büyüyen semtler. Başvurularda iş ve aile sorumluluklarını dengelemenin yarattığı stres, çift ilişkisi, ebeveynlik ve çocukların okul uyumu öne çıkıyor.</p>
<p>RN Psikoloji'nin Yaşamkent ofisi, Eryaman'dan araçla, trafiğe bağlı olarak genellikle 20–30 dakikalık mesafededir. Akşam saatleri ve Cumartesi randevusu, iş çıkışı gelmek isteyenler için kolaylık sağlar; yoğun dönemlerde görüşmeler <a href="/online-terapi/">online</a> da yapılabilir.</p>
<div class="route-box"><h3>Eryaman ve Etimesgut'tan ulaşım</h3><ul>
<li>Ofisimiz Konutkent, Dumlupınar Bulvarı No:399 Kat:28'dedir.</li>
<li><b>Araçla:</b> Eryaman'da bulunduğunuz noktaya göre yaklaşık 17–23 km; trafiğe bağlı olarak genellikle 20–30 dakika sürer. Binada ücretsiz otopark mevcuttur.</li>
<li><b>Toplu taşımayla:</b> Eryaman'dan Çayyolu–Konutkent yönüne aktarmalı güzergâhlar bulunur; bulunduğunuz yere en uygun hattı EGO CEP'TE uygulamasından ya da harita uygulamanızdan planlayabilirsiniz.</li>
<li>Pazartesi – Pazar 09:00 – 22:00 arasında randevu verilir; akşam ve hafta sonu saatleri iş çıkışı gelmek isteyenler için uygundur.</li>
</ul></div>
<h2>Eryaman ve Etimesgut'tan sık başvurulan konular</h2>
<ul class="topic-grid">
<li><b>Çift ve evlilik:</b> iletişim, sık tartışma, güven</li>
<li><b>Ebeveynlik:</b> öfke nöbetleri, ekran, kardeş kıskançlığı</li>
<li><b>Çocuk ve ergen:</b> okul uyumu, sınav kaygısı</li>
<li><b>Yetişkin:</b> kaygı, iş stresi, tükenmişlik</li>
<li><b>Aile:</b> aile içi iletişim, yaşam değişiklikleri</li>
<li><b>Online görüşme:</b> yoğun programlar için</li>
</ul>
%(cta)s
<h2>Uzman seçimi ve randevu</h2>
<p>Yetişkin, çift ve aile görüşmeleri için <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>; çocuklarla oyun terapisi ve ergenlerle görüşmeler için <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> ile çalışabilirsiniz. Çocuğunuz için destek arıyorsanız <a href="/cayyolu-cocuk-psikologu/">çocuk psikoloğu</a> sayfamıza da göz atabilirsiniz.</p>
""",
 'faqs': [
  ("Eryaman'a en yakın ofisiniz nerede?", "Konutkent, Dumlupınar Bulvarı No:399 Kat:28 Daire:121 adresindeki Yaşamkent ofisimiz Eryaman'dan araçla, trafiğe bağlı olarak genellikle 20–30 dakikalık mesafededir."),
  ("Akşam ya da Cumartesi randevusu alabilir miyim?", "Evet. Pazartesi – Pazar 09:00 – 22:00 arasında, iş çıkışı saatleri dahil randevu verilir."),
  ("Çocuğum için görüşme yapıyor musunuz?", "Evet. Küçük çocuklarla oyun terapisi, ergenlerle görüşmeler ve ebeveyn danışmanlığı yapılır; ilk görüşme genellikle ebeveynlerle olur."),
  ("Online görüşme mümkün mü?", "Evet. Yetişkin, çift ve ebeveyn görüşmeleri online olarak da yapılabilir."),
 ],
},
{
 'path': '/alacaatli-psikolog/',
 'kw': 'Alacaatlı psikolog',
 'h1': 'Alacaatlı Psikolog',
 'title': 'Alacaatlı Psikolog | RN Psikoloji – Yüz Yüze Danışmanlık',
 'desc': "Alacaatlı'ya yakın Yaşamkent ofisimizde yetişkin, çift, aile, çocuk ve ergen görüşmeleri. Ücretsiz otopark. Randevu: 0552 418 79 73.",
 'lead': "Alacaatlı'dan gelen danışanlarımız için Yaşamkent ofisimiz kısa bir mesafede. Yetişkin, çift, aile, çocuk ve ergen görüşmeleri; Pazartesi – Pazar.",
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Alacaatlı'dan psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Alacaatlı'dan ofisimize kısa bir mesafede ulaşılır. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>Alacaatlı'dan en sık çocuk, çift ve aile görüşmeleri ile hamilelik ve doğum sonrası dönem için başvuru alıyoruz.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_alacaatli"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Alacaatl%%C4%%B1%%27dan%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Alacaatlı'dan kısa mesafede psikolog</h2>
<p>Alacaatlı, geniş bahçeli evleri ve yeni konut projeleriyle sakin bir yaşam arayan ailelerin tercih ettiği bir bölge. Sakin yaşamın içinde de iş yükü, çocukların okul dönemleri, çift ilişkisindeki gerginlikler ya da yaşam değişiklikleri zorlayıcı olabiliyor. Destek almak istediğinizde uzun yol gitmeden ulaşabileceğiniz bir ofis, sürece düzenli devam etmenizi kolaylaştırır.</p>
<p>RN Psikoloji'nin Yaşamkent ofisi, Alacaatlı'dan kısa bir sürüşle ulaşılabilen Konutkent'te. Görüşmeler randevu ile, yüz yüze ve gizlilik ilkesi çerçevesinde yapılır.</p>
<div class="route-box"><h3>Alacaatlı'dan ofisimize</h3><ul>
<li><b>Adres:</b> Dumlupınar Blv. No:399 Kat:28 Daire:121, Konutkent</li>
<li>Alacaatlı'dan Yaşamkent üzerinden kısa bir sürüş mesafesi</li>
<li>Ücretsiz otopark</li>
</ul></div>
<h2>Hangi konularda görüşüyoruz?</h2>
<ul class="topic-grid">
<li><b>Kaygı ve stres:</b> sürekli endişe, uyku sorunları</li>
<li><b>Evlilik ve çift:</b> iletişim, güven, ortak karar alma</li>
<li><b>Ebeveynlik:</b> çocukla iletişim, sınırlar, disiplin</li>
<li><b>Çocuk ve ergen:</b> okul uyumu, duygu düzenleme</li>
<li><b>Boşanma süreci:</b> çocuklara anlatma, yeni düzene uyum</li>
<li><b>Kişisel gelişim:</b> özgüven, kendini tanıma</li>
</ul>
%(cta)s
%(cta)s
<h2>İlk adım</h2>
<p>Arayın ya da WhatsApp'tan kısa bir mesaj bırakın. Görüşmeyi kimin için istediğinizi ve genel olarak hangi konuda destek aradığınızı paylaşmanız yeterli. Size uygun uzmanı ve saati birlikte belirleriz. Kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a> başta olmak üzere ekibimizin profillerini <a href="/uzmanlarimiz/">Uzmanlarımız</a> sayfasında inceleyebilirsiniz.</p>
''',
 'faqs': [
  ("Alacaatlı'ya en yakın ofisiniz hangisi?", "Konutkent, Dumlupınar Bulvarı No:399 adresindeki Yaşamkent ofisimizdir; kısa bir sürüş mesafesindedir."),
  ("Hangi gün ve saatlerde görüşüyorsunuz?", "Pazartesi – Pazar 09:00 – 22:00 arasında randevu ile görüşme yapılır."),
  ("Aile olarak birlikte görüşme yapabilir miyiz?", "Evet. Aile görüşmeleri ve ebeveyn danışmanlığı yapılmaktadır."),
  ("Ücret bilgisi nasıl alınır?", "WhatsApp'tan yazarak ya da arayarak güncel ücret bilgisini öğrenebilirsiniz."),
 ],
},
{
 'path': '/cayyolu-cocuk-psikologu/',
 'kw': 'Çayyolu çocuk psikoloğu',
 'h1': 'Çayyolu Çocuk ve Ergen Psikoloğu',
 'title': 'Çayyolu Çocuk Psikoloğu | Ergen ve Oyun Terapisi – RN Psikoloji',
 'desc': "Çayyolu'nda çocuk ve ergen psikoloğu: oyun terapisi, okul uyumu, sınav kaygısı, öfke ve ebeveyn danışmanlığı. Yaşamkent ofisi. Randevu: 0552 418 79 73.",
 'lead': "Çocuğunuzun ya da ergen yaştaki gencinizin duygusal ve davranışsal zorlanmalarında, yaşına uygun yöntemlerle çalışan psikologlarımızla yanınızdayız. Oyun terapisi, ergen görüşmeleri ve ebeveyn danışmanlığı.",
 'body': '''
<h2>Çocuğunuz için ne zaman destek almalısınız?</h2>
<p>Her çocuk gelişim sürecinde zorlanır; bu doğaldır. Ancak bir davranış haftalarca sürüyor, evde ya da okulda günlük hayatı belirgin biçimde etkiliyor ya da siz ebeveyn olarak ne yapacağınızı bilemediğinizi hissediyorsanız, bir uzmanla konuşmak iyi bir adımdır. Erken dönemde alınan destek, sorunların büyümesini önlemeye yardımcı olabilir.</p>
<ul class="topic-grid">
<li><b>Okula uyum:</b> okula gitmek istememe, ayrılık kaygısı</li>
<li><b>Öfke ve duygu düzenleme:</b> sık öfke nöbetleri, ağlama krizleri</li>
<li><b>Kardeş kıskançlığı:</b> yeni kardeş, rekabet, geri çekilme</li>
<li><b>Korkular:</b> karanlık, yalnız kalma, uyku sorunları</li>
<li><b>Dikkat ve odak:</b> ders çalışmada zorlanma, dağınıklık</li>
<li><b>Aile değişiklikleri:</b> taşınma, boşanma, kayıp</li>
</ul>
<h2>Ergenlik döneminde destek</h2>
<p>Ergenlik; kimlik arayışı, akran ilişkileri ve bağımsızlaşma isteğiyle yoğun bir dönem. Sınav baskısı, sosyal medya, ekran süresi ve aileyle yaşanan çatışmalar gençlerin en sık zorlandığı alanlar. Ergen görüşmelerinde gencin kendini güvende hissetmesi ve görüşmelerin gizliliği önemlidir; ebeveynlerle ise gencin mahremiyeti korunarak ayrıca görüşülür.</p>
<ul class="topic-grid">
<li><b>Sınav kaygısı:</b> LGS ve üniversite sınavı dönemleri</li>
<li><b>Özgüven:</b> beden algısı, sosyal çekingenlik</li>
<li><b>Akran ilişkileri:</b> dışlanma, zorbalık, yalnızlık</li>
<li><b>Aile iletişimi:</b> sık tartışmalar, içine kapanma</li>
</ul>
%(cta)s
<h2>Oyun terapisi nedir?</h2>
<p>Küçük çocuklar duygularını çoğu zaman kelimelerle anlatamaz; oyun onların doğal dilidir. Oyun terapisinde çocuk, güvenli bir ortamda oyun aracılığıyla yaşadıklarını ifade eder. Psikolog bu süreçte çocuğun duygularını anlamaya, baş etme becerilerini güçlendirmeye ve ebeveynlere evde nasıl destek olabileceklerini göstermeye odaklanır.</p>
<h2>Süreç nasıl işler?</h2>
<ol>
<li><b>Ebeveyn ön görüşmesi:</b> Çocuğunuzun gelişim öyküsü, evdeki ve okuldaki durumu dinlenir.</li>
<li><b>Çocukla tanışma:</b> Yaşına uygun yöntemlerle çocuğunuzla görüşmeler başlar.</li>
<li><b>Ebeveyn geri bildirimi:</b> Düzenli aralıklarla sizinle süreç paylaşılır, evde uygulanabilecek öneriler konuşulur.</li>
</ol>
<h2>Çocuk ve ergen görüşmesi yapan uzmanlarımız</h2>
<p><a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> çocuklarla oyun terapisi yaklaşımıyla, ergenlerle ise yapılandırılmış ve bilimsel temelli yöntemlerle çalışır. Ebeveyn ve aile görüşmeleri için kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a> ile de randevu alabilirsiniz. Daha fazla bilgi için <a href="/cocuk-ergen-danismanligi/">Çocuk ve Ergen Danışmanlığı</a> sayfamıza göz atabilirsiniz.</p>
''',
 'faqs': [
  ("Çocuğumu ilk görüşmeye getirmeli miyim?", "Genellikle ilk görüşme yalnızca ebeveynlerle yapılır. Çocuğunuzla görüşmeler bu ön görüşmeden sonra planlanır."),
  ("Hangi yaştaki çocuklarla çalışıyorsunuz?", "Okul öncesi dönemden ergenlik sonuna kadar çocuk ve gençlerle yaşlarına uygun yöntemlerle çalışılır."),
  ("Ergen çocuğum görüşmeye gelmek istemiyor, ne yapmalıyım?", "Bu sık karşılaşılan bir durumdur. Öncelikle ebeveynlerle görüşerek gencin sürece nasıl dahil edilebileceği birlikte planlanır."),
  ("Görüşmelerde konuşulanlar bizimle paylaşılır mı?", "Çocuğun ve gencin güveni için görüşme içerikleri ayrıntılı olarak aktarılmaz; ancak ebeveynlere sürecin genel gidişatı ve evde yapılabilecekler hakkında düzenli bilgi verilir. Güvenliği ilgilendiren durumlar bunun dışındadır."),
  ("Çayyolu'ndan randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
},
{
 'path': '/cayyolu-cift-terapisi/',
 'kw': 'Çayyolu çift terapisi',
 'h1': 'Çayyolu Çift Terapisi ve Evlilik Danışmanlığı',
 'title': 'Çayyolu Çift Terapisi ve Evlilik Danışmanlığı – RN Psikoloji',
 'desc': "Çayyolu ve Yaşamkent'te çift terapisi, evlilik ve ilişki danışmanlığı: iletişim, güven, aldatılma sonrası süreç, evlilik öncesi hazırlık. Randevu: 0552 418 79 73.",
 'lead': "İlişkinizde iletişim koptuysa, aynı tartışmalar tekrar ediyorsa ya da güven sarsıldıysa, çift görüşmeleri iki tarafın da sesinin duyulduğu güvenli bir alan sunar.",
 'body': '''
<h2>Çift terapisi kimler için?</h2>
<p>Çift terapisi yalnızca “bitmek üzere olan” ilişkiler için değildir. Birbirini seven ama anlaşmakta zorlanan, çocuk sonrası değişen düzene uyum sağlamaya çalışan, evliliğe hazırlanan ya da zor bir dönemi birlikte atlatmak isteyen her çift için bir destek alanıdır. Sorunlar kronikleşmeden alınan destek, çiftin kendi çözüm yollarını bulmasını kolaylaştırır.</p>
<ul class="topic-grid">
<li><b>İletişim:</b> konuşamamak, sürekli tartışmak, geri çekilme</li>
<li><b>Güven:</b> aldatılma sonrası süreç, kıskançlık</li>
<li><b>Yakınlık:</b> duygusal ve fiziksel uzaklaşma</li>
<li><b>Ebeveynlik:</b> çocuk yetiştirmede farklı tutumlar</li>
<li><b>Aile sınırları:</b> geniş aileyle ilişkiler</li>
<li><b>Karar dönemleri:</b> evlilik, taşınma, ayrılık kararı</li>
</ul>
%(cta)s
<h2>Görüşmeler nasıl yürütülür?</h2>
<p>Çift görüşmelerine genellikle iki taraf birlikte katılır. İlk görüşmede ilişkinin öyküsü, yaşanan zorluklar ve her iki tarafın beklentileri dinlenir. Gerektiğinde her bir partnerle ayrı görüşmeler de planlanabilir. Psikolog hiçbir tarafın “haklı” ya da “haksız” olduğunu belirlemez; amaç çiftin birbirini daha iyi anlaması ve birlikte işleyen yeni yollar geliştirmesidir.</p>
<h2>Evlilik öncesi danışmanlık</h2>
<p>Evliliğe adım atmadan önce beklentileri, maddi ve ailevi konuları, çatışma çözme biçimlerini konuşmak; ilişkinin sağlam bir zemine oturmasına yardımcı olur. Ayrıntılı bilgi için <a href="/evlilik-oncesi-danismanlik/">Evlilik Öncesi Danışmanlık</a> sayfamızı inceleyebilirsiniz.</p>
<h2>Çift görüşmesi yapan uzmanlarımız</h2>
<p>Kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>, çift ve aile ilişkileri üzerine uzun yıllara dayanan deneyimiyle çift görüşmeleri yürütür; “Bir Hayatla Evlenmek” kitabının da yazarıdır. <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> da çift ve ilişki danışmanlığı alanında görüşme yapmaktadır. Genel bilgi için <a href="/cift-iliski-terapisi/">Çift ve İlişki Terapisi</a> sayfamıza bakabilirsiniz.</p>
''',
 'faqs': [
  ("Partnerim gelmek istemezse ne yapabilirim?", "Bireysel olarak başlayabilirsiniz. İlişkinizde sizin tarafınızdan neler değişebileceği üzerine çalışmak da ilişkiye olumlu yansıyabilir; partneriniz daha sonra sürece katılabilir."),
  ("Çift görüşmeleri ne sıklıkla yapılır?", "Görüşme sıklığı çiftin ihtiyacına göre belirlenir; genellikle haftalık ya da iki haftada bir planlanır."),
  ("Aldatılma sonrası çift terapisi işe yarar mı?", "Birçok çift bu süreçte destek alarak güveni yeniden inşa etmeye çalışır. Sürecin nasıl ilerleyeceği iki tarafın da istekliliğine bağlıdır."),
  ("Görüşmede taraf tutulur mu?", "Hayır. Psikolog iki tarafa da eşit mesafede durur ve ilişkinin kendisine odaklanır."),
  ("Randevu için ne yapmalıyız?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
},
{
 'path': '/cayyolu-aile-terapisi/',
 'kw': 'Çayyolu aile terapisi',
 'h1': 'Çayyolu Aile Terapisi ve Ebeveyn Danışmanlığı',
 'title': 'Çayyolu Aile Terapisi | Ebeveyn Danışmanlığı – RN Psikoloji',
 'desc': "Çayyolu ve Yaşamkent'te aile terapisi ve ebeveyn danışmanlığı: aile içi iletişim, ergen-ebeveyn çatışması, boşanma sürecinde çocuklar. Randevu: 0552 418 79 73.",
 'lead': "Aile içindeki gerginlikler herkesi etkiler. Aile görüşmeleri, her bireyin sesinin duyulduğu, suçlamadan uzak bir ortamda birlikte çözüm aramaya odaklanır.",
 'body': '''
<h2>Aile terapisi neye odaklanır?</h2>
<p>Aile, birbirini sürekli etkileyen bireylerden oluşan bir bütündür. Bir çocuğun okul sorunu, ebeveynler arasındaki gerginlik ya da bir aile üyesinin yaşadığı kriz tüm aileyi etkileyebilir. Aile görüşmelerinde sorun tek bir kişide aranmaz; aile içi iletişim, roller ve sınırlar birlikte ele alınır.</p>
<ul class="topic-grid">
<li><b>İletişim:</b> sık tartışmalar, konuşamamak, küslükler</li>
<li><b>Ergen – ebeveyn çatışması:</b> kurallar, özerklik, güven</li>
<li><b>Ortak ebeveynlik:</b> anne ve babanın farklı tutumları</li>
<li><b>Boşanma süreci:</b> çocuklara anlatma, iki evli düzen</li>
<li><b>Yeni aile düzenleri:</b> üvey ebeveyn, birleşik aileler</li>
<li><b>Kayıp ve kriz:</b> hastalık, yas, ani değişiklikler</li>
</ul>
%(cta)s
<h2>Ebeveyn danışmanlığı</h2>
<p>Bazen çocukla doğrudan görüşmek yerine ebeveynlerle çalışmak daha etkilidir. Ebeveyn danışmanlığında çocuğunuzun davranışlarının arkasındaki ihtiyaçları anlamanız, tutarlı sınırlar koymanız ve evde uygulanabilir yöntemler geliştirmeniz hedeflenir. Özellikle okul öncesi ve ilkokul çağındaki çocukların ebeveynleri için bu yaklaşım sık tercih edilir.</p>
<h2>Görüşmeler nasıl planlanır?</h2>
<p>İlk görüşmede aileden kimlerin katılacağı, başvuru nedeni ve beklentiler konuşulur. Sonraki görüşmeler ihtiyaca göre tüm aileyle, yalnızca ebeveynlerle ya da aile üyeleriyle ayrı ayrı yapılabilir. Görüşme planı ve sıklığı sizinle birlikte belirlenir.</p>
<h2>Uzmanlarımız</h2>
<p>Aile ve ebeveyn görüşmeleri için kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a> ile randevu alabilirsiniz; çocuk ve ergen boyutu olan durumlarda <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> de sürece dahil olabilir.</p>
''',
 'faqs': [
  ("Aile görüşmesine herkesin katılması şart mı?", "Hayır. Görüşmeler ihtiyaca göre tüm aileyle, yalnızca ebeveynlerle ya da bireysel olarak planlanabilir."),
  ("Boşanma sürecinde çocuklar için destek veriyor musunuz?", "Evet. Boşanmanın çocuklara nasıl anlatılacağı ve yeni düzene uyum sürecinde hem ebeveynlerle hem de çocuklarla görüşülür."),
  ("Ergen çocuğumuzla sürekli tartışıyoruz, aile görüşmesi uygun mu?", "Ergen – ebeveyn çatışmaları aile görüşmelerinin en sık konularındandır. Gençle ve ebeveynlerle ayrı ve ortak görüşmeler planlanabilir."),
  ("Çayyolu'ndan randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
},
{
 'path': '/cayyolu-psikolog-fiyatlari/',
 'kw': 'Çayyolu psikolog fiyatları',
 'h1': 'Çayyolu Psikolog Fiyatları ve Seans Ücretleri',
 'title': 'Çayyolu Psikolog Fiyatları 2026 | Seans Ücretleri – RN Psikoloji',
 'desc': "Çayyolu, Yaşamkent ve Konutkent'te psikolog seans ücretleri: bireysel, çift, aile, çocuk ve ergen görüşmelerinde ücreti belirleyen etkenler ve güncel bilgi. Tel: 0552 418 79 73.",
 'lead': "Seans ücretleri uzmana ve görüşme türüne göre değişir. Güncel ücret bilgisini arayarak ya da WhatsApp'tan yazarak birkaç dakika içinde öğrenebilirsiniz; bu sayfada ücreti belirleyen etkenleri özetledik.",
 'body': """
<h2>Psikolog ücretlerini neler belirler?</h2>
<p>Psikolojik danışmanlık ücretleri her merkezde ve her uzmanda farklıdır. Bu farklılığın arkasında birkaç temel etken vardır. Ücret karşılaştırırken yalnızca rakama değil, uzmanın unvanına, deneyim alanına ve etik çerçeveye de bakmanızı öneririz.</p>
<ul class="topic-grid">
<li><b>Görüşme türü:</b> bireysel, çift, aile ya da çocuk-ergen görüşmesi</li>
<li><b>Uzmanın deneyimi:</b> çalışma yılı, uzmanlık alanı ve aldığı eğitimler</li>
<li><b>Değerlendirme ihtiyacı:</b> psikolojik test ve değerlendirme uygulanıp uygulanmayacağı</li>
<li><b>Görüşme şekli:</b> yüz yüze ya da online görüşme</li>
</ul>
%(cta)s
<h2>Görüşme türlerine göre kısa bilgi</h2>
<p><b>Bireysel görüşmeler:</b> Kaygı, stres, özgüven ve yaşam geçişleri gibi konularda yetişkinlerle yapılan görüşmelerdir. Ücret, görüşmeyi yürüten uzmana göre belirlenir.</p>
<p><b>Çift ve aile görüşmeleri:</b> Birden fazla kişinin katıldığı ve hazırlığı daha kapsamlı olan görüşmelerdir. Bu nedenle ücretleri genellikle bireysel görüşmelerden bir miktar farklıdır.</p>
<p><b>Çocuk ve ergen görüşmeleri:</b> Çocukla yapılan görüşmelerin yanında ebeveyn görüşmelerini de içerir. Süreç, çocuğun yaşına ve ihtiyacına göre planlanır.</p>
<p><b>Psikolojik test ve değerlendirme:</b> Uygulanacak teste ve değerlendirmenin kapsamına göre ayrıca bilgi verilir.</p>
<h2>Güncel ücret bilgisini nasıl öğrenirim?</h2>
<p>Ücretler dönemsel olarak güncellendiği için en doğru bilgiyi telefonda veya WhatsApp'ta paylaşıyoruz. Görüşme türünü ve varsa tercih ettiğiniz uzmanı belirtmeniz yeterli. Kurucu psikoloğumuzun güncel ücret tablosunu <a href="https://www.psikologrojinnazik.com/ankara-psikolog-fiyatlari/" target="_blank" rel="noopener">Ankara psikolog fiyatları</a> sayfasında da inceleyebilirsiniz.</p>
<h2>Ücretsiz bilgi, şeffaf süreç</h2>
<p>Randevu öncesinde ücret, görüşme sıklığı ve süreç hakkında aklınızdaki soruları sormaktan çekinmeyin. İlk görüşmeden önce ücretlendirmeyi net olarak bilirsiniz; sürpriz bir ücretlendirme yapılmaz. Randevu değişikliği ve iptal koşulları da randevu oluşturulurken sizinle paylaşılır.</p>
""",
 'faqs': [
  ("Çayyolu'nda psikolog seans ücreti ne kadar?", "Ücret, görüşme türüne ve görüşmeyi yürüten uzmana göre değişir. Güncel ücret bilgisini 0552 418 79 73 numarasını arayarak ya da WhatsApp'tan yazarak hemen öğrenebilirsiniz."),
  ("İlk görüşme ücreti farklı mı?", "İlk görüşme de aynı görüşme türünün ücretine göre planlanır. Ayrıntıları randevu sırasında sizinle paylaşıyoruz."),
  ("Çift terapisi ücreti bireysel görüşmeden farklı mı?", "Çift ve aile görüşmeleri birden fazla kişinin katıldığı görüşmeler olduğu için ücretleri bireysel görüşmelerden farklı olabilir."),
  ("Online görüşme ücreti farklı mı?", "Online görüşmeler de görüşme türüne göre ücretlendirilir. Güncel bilgi için bize yazabilirsiniz."),
 ],
},
{
 'path': '/cayyolu-psikolojik-danismanlik-merkezi/',
 'kw': 'Çayyolu psikolojik danışmanlık merkezi',
 'h1': 'Çayyolu Psikolojik Danışmanlık Merkezi',
 'title': 'Çayyolu Psikolojik Danışmanlık Merkezi | RN Psikoloji Çayyolu',
 'desc': "RN Psikoloji Çayyolu: bireysel, çift, aile, çocuk ve ergen psikolojik danışmanlık merkezi. Yaşamkent ofisi, ücretsiz otopark, Pazartesi – Pazar. Tel: 0552 418 79 73.",
 'lead': "Bireysel, çift, aile, çocuk ve ergen görüşmelerinin bir arada yürütüldüğü, deneyimli psikologlardan oluşan ekibimizle Çayyolu bölgesinde hizmet veriyoruz.",
 'body': '''
<h2>Tek adreste farklı yaş ve ihtiyaçlar</h2>
<p>Bir aile içinde farklı bireylerin farklı ihtiyaçları olabilir: annenin yaşadığı kaygı, gencin sınav stresi, küçük çocuğun uyum sorunu, çiftin iletişim zorluğu. RN Psikoloji Çayyolu, bu ihtiyaçların farklı uzmanlarca ama aynı çatı altında, birbiriyle uyumlu biçimde ele alınabildiği bir psikolojik danışmanlık merkezidir.</p>
<ul class="topic-grid">
<li><b><a href="/bireysel-danismanlik/">Bireysel danışmanlık</a>:</b> kaygı, stres, özgüven</li>
<li><b><a href="/cayyolu-cift-terapisi/">Çift terapisi</a>:</b> iletişim, güven, yakınlık</li>
<li><b><a href="/cayyolu-aile-terapisi/">Aile terapisi</a>:</b> aile içi iletişim, ebeveynlik</li>
<li><b><a href="/cayyolu-cocuk-psikologu/">Çocuk ve ergen</a>:</b> oyun terapisi, okul, sınav</li>
<li><b><a href="/evlilik-oncesi-danismanlik/">Evlilik öncesi</a>:</b> beklentiler, hazırlık</li>
<li><b><a href="/bosanma-sonrasi-danismanlik/">Boşanma sonrası</a>:</b> uyum ve yeniden yapılanma</li>
</ul>
%(cta)s
<h2>Merkezimizin yaklaşımı</h2>
<p>Her danışanı kendi öyküsüyle ele alıyoruz. İlk görüşmede ihtiyacınızı ve beklentilerinizi dinliyor, ardından size uygun, bilimsel temelli bir görüşme planı oluşturuyoruz. Gizlilik ve etik ilkeler çalışmalarımızın temelini oluşturur. Klinik tanı ya da ilaç tedavisi gerektiren durumlarda psikiyatri uzmanına yönlendirme yapıyoruz.</p>
<h2>Kurucumuz: Psikolog Rojin Nazik</h2>
<p><a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a>, RN Psikoloji'nin kurucusudur. Televizyon programlarına katılımları, ulusal gazetelerdeki röportajları ve yayımlanmış üç kitabıyla psikolojiyi geniş kitlelere anlaşılır bir dille ulaştırmaya çalışmaktadır. Basın çalışmalarını <a href="/basinda-biz/">Basında Biz</a>, kitaplarını <a href="/kitaplarimiz/">Kitaplarımız</a> sayfasında inceleyebilirsiniz.</p>
<h2>Konum ve çalışma saatleri</h2>
<p>Merkezimiz Konutkent, Dumlupınar Bulvarı No:399 Kat:28 Daire:121 adresindedir; Çayyolu, Ümitköy, Yaşamkent, İncek, Alacaatlı ve Beysukent'e yakındır. Görüşmeler Pazartesi – Pazar 09:00 – 22:00 saatleri arasında randevu ile yapılır. Ücretsiz otopark mevcuttur.</p>
''',
 'faqs': [
  ("Merkezinizde hangi hizmetler veriliyor?", "Bireysel danışmanlık, çift ve evlilik terapisi, aile terapisi, çocuk ve ergen danışmanlığı, evlilik öncesi ve boşanma sonrası danışmanlık hizmetleri verilmektedir."),
  ("Tanı veya ilaç tedavisi yapıyor musunuz?", "Hayır. Merkezimizde psikolojik danışmanlık ve destek hizmeti verilir; tanı veya ilaç tedavisi gerektiren durumlarda psikiyatri uzmanına yönlendirme yapılır."),
  ("Hangi uzmanla görüşeceğimi nasıl seçerim?", "Kısaca durumunuzu paylaşmanız yeterli; başvuru nedeninize ve yaş grubuna göre size uygun uzmanı öneririz."),
  ("Merkeziniz nerede?", "Konutkent, Dumlupınar Bulvarı No:399 Kat:28 Daire:121, Çankaya / Ankara adresindeyiz."),
 ],
},
]

# Mevcut sayfalara eklenecek güçlendirme blokları (adres değişmez)
BOOST = {
 '/ankara-psikolog/': {
  'h1': 'Ankara Psikolog',
  'title': 'Ankara Psikolog | RN Psikoloji – Çayyolu, Yaşamkent Ofisi, Randevu',
  'desc': "Ankara'da psikolog: RN Psikoloji Yaşamkent ofisinde yetişkin, çift, aile, çocuk ve ergen görüşmeleri. Pazartesi – Pazar 09:00 – 22:00. Randevu: 0552 418 79 73.",
  'lead': "Ankara'nın batı yakasında, Çayyolu – Yaşamkent bölgesindeki ofisimizde deneyimli psikologlarla yüz yüze görüşme. Randevu için arayın ya da WhatsApp'tan yazın.",
  'intro': '''<h2>Ankara'da psikolog seçerken dikkat edilmesi gerekenler</h2>
<p>Ankara'da psikolog ararken çok sayıda seçenekle karşılaşırsınız. Doğru seçimi yapmak için uzmanın eğitimi ve deneyim alanı, sizin yaş grubunuz ve konunuzla ne kadar çalıştığı, görüşmelere düzenli devam edebileceğiniz bir konumda olması ve kendinizi rahat hissedip hissetmediğiniz önemlidir. İlk görüşme, bu uyumu değerlendirmek için de bir fırsattır.</p>
<ul class="topic-grid">
<li><b>Eğitim:</b> psikoloji lisansı ve alanında aldığı eğitimler</li>
<li><b>Deneyim alanı:</b> çocuk, ergen, yetişkin, çift</li>
<li><b>Konum:</b> düzenli gelebileceğiniz bir ofis</li>
<li><b>İletişim:</b> sorularınıza açık ve net yanıt verilmesi</li>
</ul>
%(cta)s
''',
  'faqs': [
   ("Ankara'da hangi semtlere hizmet veriyorsunuz?", "Yaşamkent'teki ofisimiz Çayyolu, Ümitköy, Konutkent, İncek, Alacaatlı ve Beysukent'e yakındır. Ankara'nın her yerinden danışanlarımız randevu ile görüşmeye gelebilir."),
   ("Ankara'da psikolog randevusu nasıl alınır?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz; uygun uzman ve saat birlikte belirlenir."),
   ("Hangi yaş gruplarıyla çalışıyorsunuz?", "Çocuk, ergen, yetişkin, çift ve ailelerle görüşme yapılmaktadır."),
   ("Görüşme saatleri nelerdir?", "Pazartesi – Pazar 09:00 – 22:00 arasında randevu ile görüşme yapılır."),
  ],
 },
 '/cayyolu-psikolog/': {
  'h1': 'Çayyolu Psikolog',
  'title': 'Çayyolu Psikolog | RN Psikoloji Çayyolu – Randevu 0552 418 79 73',
  'desc': "Çayyolu psikolog: RN Psikoloji'nin Yaşamkent ofisinde yetişkin, çift, aile, çocuk ve ergen görüşmeleri. Ücretsiz otopark, Pazartesi – Pazar. Randevu: 0552 418 79 73.",
  'lead': "Çayyolu'na birkaç dakika mesafedeki ofisimizde, kurucu psikoloğumuz Rojin Nazik ve ekibiyle yüz yüze psikolojik danışmanlık.",
  'intro': '''<h2>Çayyolu'nda yakınınızda psikolojik destek</h2>
<p>Çayyolu ve çevresinde yaşayanlar için RN Psikoloji'nin Yaşamkent ofisi, trafiğe ve uzun yollara takılmadan ulaşılabilecek bir konumda. Yetişkin bireysel görüşmelerden çift ve aile çalışmalarına, çocuk ve ergen görüşmelerinden evlilik öncesi danışmanlığa kadar geniş bir alanda deneyimli psikologlarımızla çalışıyoruz.</p>
<ul class="topic-grid">
<li><b><a href="/cayyolu-cocuk-psikologu/">Çocuk ve ergen psikoloğu</a></b></li>
<li><b><a href="/cayyolu-cift-terapisi/">Çift terapisi</a></b></li>
<li><b><a href="/cayyolu-aile-terapisi/">Aile terapisi</a></b></li>
<li><b><a href="/bireysel-danismanlik/">Bireysel danışmanlık</a></b></li>
</ul>
%(cta)s
''',
  'faqs': [
   ("Çayyolu'na en yakın ofisiniz nerede?", "Konutkent, Dumlupınar Bulvarı No:399 Kat:28 Daire:121 adresindeki Yaşamkent ofisimiz Çayyolu'na birkaç dakika mesafededir."),
   ("Çayyolu'nda hafta sonu psikolog randevusu alabilir miyim?", "Cumartesi günleri de 09:00 – 22:00 arasında randevu verilmektedir."),
   ("Otopark var mı?", "Evet, ücretsiz otopark mevcuttur."),
   ("Çayyolu'ndan randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
  ],
 },
}

# 2026-10-01: semt sayfalarına ek bölümler (her semte özgü) + ek sorular
EXTRA = {
 '/yasamkent-psikolog/': {
  'html': '''<h2>Yaşamkent psikolog: iş çıkışı ve hafta sonu randevusu</h2>
<p>Yaşamkent'te yaşayanların büyük kısmı gün içinde şehrin merkezine ya da Eskişehir Yolu üzerindeki iş merkezlerine gidip geliyor. Bu yüzden görüşmeleri iş çıkışına ya da hafta sonuna sığdırmak çoğu zaman tek seçenek oluyor. Ofisimizde Pazartesi'den Pazar'a 09:00 – 22:00 arasında randevu verdiğimiz için akşam saatlerinde ya da Cumartesi günü gelmeniz mümkün. Çocuğu olan aileler için okul çıkışı saatleri de planlanabiliyor.</p>
<h2>Yaşamkent'te psikolog fiyatları</h2>
<p>Ücret; görüşmenin türüne (bireysel, çift, aile, çocuk ve ergen) ve görüşeceğiniz uzmana göre değişir. Güncel bilgiyi telefonda ya da WhatsApp'ta açıkça paylaşıyoruz; genel bir fikir edinmek için <a href="/cayyolu-psikolog-fiyatlari/">Çayyolu ve Yaşamkent psikolog fiyatları</a> sayfamıza göz atabilirsiniz.</p>''',
  'faqs': [("Yaşamkent'te akşam saatlerinde görüşme yapılabiliyor mu?", "Evet. Pazartesi – Pazar 22:00'ye kadar randevu verilmektedir; iş çıkışı saatleri için önceden yazmanız yeterli."),
           ("Yaşamkent'ten online görüşme de yapabilir miyim?", "Evet. Ofise gelemediğiniz dönemlerde görüşmeleri online olarak sürdürmek mümkündür.")],
 },
 '/umitkoy-psikolog/': {
  'html': '''<h2>Ümitköy psikolog: öğrenciler ve çalışan aileler için esnek saatler</h2>
<p>Ümitköy, ODTÜ, Bilkent ve Hacettepe Beytepe kampüslerine yakınlığı nedeniyle hem üniversite öğrencilerinin hem de çocuklu ailelerin yoğun yaşadığı bir semt. Sınav ve tez dönemleri, yurt dışı başvuruları, iş temposu ve çocukların okul düzeni aynı evin içinde üst üste binebiliyor. Akşam 22:00'ye kadar ve hafta sonu da randevu verebildiğimiz için ders ya da mesai saatlerinizi aksatmadan görüşmeye gelebilirsiniz.</p>
<p>Yetişkinlerde kaygı, panik, tükenmişlik ve ilişki sorunları; gençlerde sınav kaygısı, sosyal kaygı ve motivasyon; çocuklarda ise uyum ve davranış konuları en sık başvuru nedenleri arasında. Psikologlar tanı koymaz ve ilaç yazmaz; ilaç değerlendirmesi gereken durumlarda sizi bir psikiyatri uzmanına yönlendiririz.</p>''',
  'faqs': [("Ümitköy'de üniversite öğrencileriyle görüşüyor musunuz?", "Evet. Sınav kaygısı, ders motivasyonu, aileden ayrı yaşama ve ilişki konularında genç yetişkinlerle görüşmeler yapılmaktadır."),
           ("Ümitköy'den gelmek yerine online görüşebilir miyim?", "Evet, uygun durumlarda görüşmeler online da yapılabilir; ilk görüşmede birlikte karar verilir.")],
 },
 '/incek-psikolog/': {
  'html': '''<h2>İncek psikolog: yeni yerleşen aileler için</h2>
<p>İncek son yıllarda hızla büyüyen, yeni sitelerin ve genç ailelerin yoğun olduğu bir bölge. Yeni bir eve ve okula taşınmak, kardeş doğumu, işe dönüş ya da şehir değiştirmek gibi geçişler hem çocuklarda hem yetişkinlerde uyku, öfke, kaygı ve uyum sorunlarıyla kendini gösterebiliyor. Bu dönemlerde kısa ve odaklı bir destek bile aile içindeki gerginliği belirgin biçimde azaltabiliyor.</p>
<p>İncek'ten gelen ailelerle en sık çocuklarda <a href="/cocuklarda-uyku-sorunlari/">uyku sorunları</a>, <a href="/cocuklarda-kaygi-ebeveyn-rehberi/">kaygı</a> ve okula uyum; yetişkinlerde ise ilişki ve ebeveynlik yükü üzerine çalışıyoruz. Çocuk görüşmelerinde ebeveynlerle düzenli bilgi paylaşımı yapılır.</p>
<h2>İncek psikolog fiyatları</h2>
<p>Ücretler görüşmenin türüne ve uzmana göre değişir; güncel bilgi için arayabilir ya da WhatsApp'tan yazabilirsiniz. Genel bilgi: <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a>.</p>''',
  'faqs': [("İncek'te çocuk psikoloğu arıyorum, ilk adım ne olmalı?", "İlk görüşmeye genellikle ebeveynler gelir; çocuğun gelişim öyküsü ve yaşanan sorun konuşulur, ardından çocukla görüşmelerin nasıl planlanacağı belirlenir."),
           ("İncek'ten cumartesi randevusu alabilir miyim?", "Evet, Cumartesi günleri de 09:00 – 22:00 arasında randevu verilmektedir.")],
 },
 '/konutkent-psikolog/': {
  'html': '''<h2>Konutkent psikolog fiyatları</h2>
<p>Konutkent'te psikolog ücretleri; görüşmenin bireysel, çift, aile ya da çocuk-ergen görüşmesi olmasına ve uzmanın deneyimine göre değişir. Güncel ücreti telefonda ve WhatsApp'ta açıkça paylaşıyoruz; sürpriz bir ek ücretle karşılaşmazsınız. Genel aralıklar için <a href="/cayyolu-psikolog-fiyatlari/">Çayyolu, Konutkent ve Yaşamkent psikolog fiyatları</a> sayfasına bakabilirsiniz.</p>
<h2>Konutkent'te yürüme mesafesinde olmanın avantajı</h2>
<p>Ofisimiz doğrudan Konutkent'te, Dumlupınar Bulvarı üzerinde. Konutkent'te oturanlar için bu, görüşmeye araç çıkarmadan yürüyerek gelebilmek, çocuğu okuldan aldıktan sonra randevuya yetişebilmek ve görüşmeleri düzenli sürdürebilmek demek. Düzenli devam, psikolojik danışmanlıkta ilerlemenin en önemli koşullarından biri.</p>''',
  'faqs': [("Konutkent'te psikolog ücreti ne kadar?", "Ücret, görüşme türüne ve uzmana göre değişir. Güncel bilgiyi 0552 418 79 73 numarasından ya da WhatsApp'tan öğrenebilirsiniz."),
           ("Konutkent'te çift terapisi yapıyor musunuz?", "Evet. Çift ve evlilik görüşmeleri ofisimizde yüz yüze ya da uygun durumlarda online yapılmaktadır.")],
 },
 '/beysukent-psikolog/': {
  'html': '''<h2>Bilkent ve Beysukent'te psikolog fiyatları</h2>
<p>Öğrenciler ve genç yetişkinler için ücret çoğu zaman belirleyici bir konu. Ücret görüşme türüne ve uzmana göre değişir; güncel bilgiyi telefonda ya da WhatsApp'ta açıkça paylaşıyoruz. Genel bilgi için <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a> sayfamıza bakabilirsiniz. Ücretsiz ya da düşük ücretli seçenekler arıyorsanız üniversitelerin psikolojik danışmanlık birimleri de iyi bir başlangıç noktasıdır.</p>''',
  'faqs': [("Bilkent'te okuyorum, ofisinize gelmek kolay mı?", "Ofisimiz Konutkent'te, Dumlupınar Bulvarı üzerindedir; Bilkent ve Beytepe'den Eskişehir Yolu üzerinden kısa sürede ulaşılır. Online görüşme seçeneği de vardır.")],
 },
 '/alacaatli-psikolog/': {
  'html': '''<h2>Alacaatlı'da yaşayan aileler için psikolojik destek</h2>
<p>Alacaatlı, Çayyolu'nun batısında yeni sitelerle hızla gelişen ve çocuklu ailelerin yoğun olduğu bir bölge. Taşınma, okul değişikliği, iş ve ev arasında sıkışan bir gündelik tempo; yetişkinlerde stres ve ilişki sorunlarını, çocuklarda ise uyum ve davranış konularını gündeme getirebiliyor. Ofisimiz Alacaatlı'ya yakın olduğu için görüşmeleri günlük düzeninizi bozmadan sürdürebilirsiniz.</p>
<h2>Alacaatlı psikolog fiyatları</h2>
<p>Ücretler görüşme türüne ve uzmana göre değişir. Güncel bilgi için arayabilir ya da WhatsApp'tan yazabilirsiniz; genel bilgi için <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a> sayfamıza bakabilirsiniz.</p>''',
  'faqs': [("Alacaatlı'dan akşam saatinde gelebilir miyim?", "Evet. Pazartesi – Pazar 22:00'ye kadar randevu verilmektedir.")],
 },
}

# 25 Ara 2026 (kullanıcı: "terapist çayyolu kelimesine ayrı sayfa çalış") – 'Çayyolu terapist' için ayrı sayfa
LANDINGS.append({
 'path': '/cayyolu-terapist/',
 'kw': 'Çayyolu terapist',
 'h1': 'Çayyolu Terapist: Yetişkin, Çift, Çocuk ve Aile Görüşmeleri',
 'title': 'Çayyolu Terapist | Yüz Yüze ve Online Terapi – RN Psikoloji',
 'desc': "Çayyolu'nda terapist arıyorsanız: yetişkin, çift, çocuk ve aile görüşmeleri, terapist seçerken nelere bakılır, ilk görüşme. Yaşamkent ofisi, her gün 09–22.",
 'lead': "Çayyolu'nda terapist ararken kiminle, nasıl bir görüşmeye başlayacağınızı bilmek ilk adımı kolaylaştırır. Bu sayfada terapist seçimini, ilk görüşmeyi ve ofisimizdeki görüşme seçeneklerini sade bir dille anlattık.",
 'body': '''
<h2>Çayyolu'nda terapist arıyorsanız önce bunu bilin</h2>
<p>"Terapist", terapi görüşmesini yürüten uzmanı anlatan genel bir kelimedir; tek başına bir unvan değildir. Ofisimizde terapi görüşmelerini psikologlar yürütür. Bu yüzden terapist seçerken unvandan çok uzmanın aldığı eğitime, hangi yaş grubu ve konularla çalıştığına, kullandığı yaklaşıma ve kendinizi onunla rahat hissedip hissetmediğinize bakmak gerekir. Bu soruları ilk aramada ya da ilk görüşmede sormanız son derece doğaldır.</p>
<ul class="topic-grid">
<li><b>Yetişkinler:</b> kaygı, stres, tükenmişlik, özgüven, yaşam geçişleri</li>
<li><b>Çiftler:</b> iletişim, güven, tekrarlayan tartışmalar</li>
<li><b>Çocuklar:</b> oyun terapisi, uyku, öfke, okul uyumu</li>
<li><b>Ergenler:</b> sınav stresi, ekran, arkadaşlık, aile içi çatışma</li>
<li><b>Aileler:</b> ebeveyn danışmanlığı, ayrılık sonrası düzen</li>
<li><b>Online:</b> ofise gelemediğiniz haftalarda aynı uzmanla görüşme</li>
</ul>
%(cta)s
<h2>Hangi terapist size uygun?</h2>
<p>Kendiniz için destek arıyorsanız <a href="/bireysel-danismanlik/">bireysel danışmanlık</a>, ilişkinizle ilgili bir konu için <a href="/cayyolu-cift-terapisi/">çift terapisi</a>, çocuğunuz için <a href="/cayyolu-cocuk-psikologu/">çocuk ve ergen görüşmeleri</a>, evdeki düzenin herkesi etkilediği durumlarda ise <a href="/cayyolu-aile-terapisi/">aile terapisi</a> uygun başlangıç olabilir. Hangisiyle başlayacağınızdan emin değilseniz bunu bilmek zorunda değilsiniz; ilk aramada kısaca konuyu anlatmanız, sizi doğru görüşmeye ve uzmana yönlendirmemize yeter.</p>
<h2>İlk görüşmede neler olur?</h2>
<p>İlk görüşmede sizi buraya getiren konu, bunun gündelik hayatınızı nasıl etkilediği ve görüşmelerden ne beklediğiniz konuşulur. Her şeyi ilk görüşmede anlatmak zorunda değilsiniz; terapist sizin hızınıza göre ilerler. Görüşmenin sonunda nasıl bir çalışma düzeninin uygun olabileceği, görüşmelerin sıklığı ve yüz yüze mi online mı devam edileceği birlikte belirlenir. Terapistle uyum yakalayamadığınızı hissederseniz bunu söylemeniz sürecin bir parçasıdır; gerekirse ekibimizdeki başka bir uzmanla devam edilebilir.</p>
<h2>Görüşmeyi yürüten uzmanlarımız</h2>
<p>Kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog Rojin Nazik</a> yetişkin, çift ve aile görüşmeleri; <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> yetişkin, ergen, çift görüşmeleri ve çocuklarla oyun terapisi yürütür. İlk aramada konunuza göre hangi uzmanla görüşmenin uygun olacağını birlikte belirleriz.</p>
<h2>Çayyolu, Ümitköy ve Yaşamkent'ten ulaşım</h2>
<p>Ofisimiz Yaşamkent'te, Konutkent'e komşu konumda; Çayyolu, Ümitköy, İncek ve Beysukent'ten birkaç dakikalık mesafededir ve ücretsiz otopark bulunur. Görüşmeler pazar dahil her gün 09:00–22:00 arasında planlanabilir; iş çıkışı ve hafta sonu saatleri sık tercih edilir. Ofise gelmenin zor olduğu dönemlerde aynı uzmanla <a href="/online-terapi/">online terapi</a> de mümkündür.</p>
<h2>Uzmandan gözlem: "Terapiste gidecek kadar kötü değilim"</h2>
<p>Çayyolu'ndan arayan yetişkinlerin sık kurduğu cümlelerden biri budur. Oysa terapiye başlamak için bir krizin içinde olmak gerekmez. Uykusu bozulan, sabrı azalan, aynı tartışmaları tekrar tekrar yaşayan ya da bir karar karşısında sıkışıp kalan pek çok kişi birkaç görüşmede durumuna farklı bir yerden bakabildiğini söyler. Erken başlanan destek çoğu zaman daha kısa sürer.</p>
<h2>Terapi ne kadar sürer?</h2>
<p>Terapinin süresi konuya, hedeflere ve görüşmelerin düzenine göre değişir. Belirli bir konu üzerine odaklanan çalışmalar birkaç ay içinde tamamlanabilirken, uzun süredir devam eden zorluklarda süreç daha uzun olabilir. İlerleme düzenli aralıklarla birlikte değerlendirilir; hedeflere ulaşıldığında görüşmeler seyreltilerek sonlandırılır. Süreç boyunca neyin işe yaradığını ve neyin değişmesi gerektiğini terapistinizle açıkça konuşabilirsiniz.</p>
<h2>Gizlilik</h2>
<p>Görüşmelerde konuşulanlar etik kurallar çerçevesinde gizli tutulur. Gizliliğin tek istisnası, sizin ya da bir başkasının güvenliğinin ciddi risk altında olduğu durumlardır; bu sınır ilk görüşmede açıkça anlatılır. Çocuk ve ergen görüşmelerinde ebeveynlerle hangi bilgilerin paylaşılacağı da baştan konuşulur.</p>
<h2>Ne zaman destek almalı?</h2>
<p>Zorlandığınız durum haftalardır sürüyorsa; uykunuz, iştahınız, işiniz ya da ilişkileriniz etkilenmeye başladıysa veya kendinizi sürekli gergin, yorgun ya da çaresiz hissediyorsanız bir terapistle konuşmak iyi gelebilir. Kendinizin ya da bir başkasının güvenliğiyle ilgili acil bir durum varsa beklemeden 112'yi arayın.</p>
<p>Ücretlerin neye göre değiştiğini <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a> sayfamızda anlattık.</p>
''',
 'faqs': [
  ("Çayyolu'nda terapist ile psikolog arasında fark var mı?", "Ofisimizde terapi görüşmelerini psikologlar yürütür. 'Terapist' terapi görüşmesi yapan uzmanı anlatan genel bir kelimedir; seçerken uzmanın eğitimine, çalıştığı konulara ve kendinizi rahat hissedip hissetmediğinize bakmanız önerilir."),
  ("Terapistimi beğenmezsem değiştirebilir miyim?", "Evet. Uyum yakalayamadığınızı hissederseniz bunu konuşabilirsiniz; gerekirse ekibimizdeki başka bir uzmanla devam edilebilir."),
  ("Terapi görüşmeleri ne sıklıkla yapılır?", "Genellikle haftada bir ya da iki haftada bir planlanır; sıklık ihtiyacınıza göre ilk görüşmelerde birlikte belirlenir."),
  ("Akşam ya da hafta sonu görüşme yapılabiliyor mu?", "Evet. Görüşmeler pazar dahil her gün 09:00–22:00 arasında planlanabilir."),
  ("Çayyolu'ndan randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
})

# 25 Ara 2026 (kullanıcı: "hepsini gir") – semt + çocuk psikoloğu sayfaları
LANDINGS.append({
 'path': '/umitkoy-cocuk-psikologu/',
 'kw': 'Ümitköy çocuk psikoloğu',
 'h1': 'Ümitköy Çocuk Psikoloğu: Çocuklar ve Ebeveynler İçin Destek',
 'title': 'Ümitköy Çocuk Psikoloğu | Oyun Terapisi ve Ebeveyn Görüşmesi',
 'desc': "Ümitköy'de çocuk psikoloğu arayan aileler için: okul öncesi ve okul çağı görüşmeleri, oyun terapisi, ebeveyn danışmanlığı. Yaşamkent ofisi, ücretsiz otopark.",
 'lead': "Ümitköy'deki aileler çocukları için destek ararken çoğu zaman aynı sorularla gelir: Çocuğumdaki değişiklik geçici mi, kime gitmeliyim, süreç nasıl işler? Bu sayfada bu soruları sırayla yanıtladık.",
 'body': '''
<h2>Ümitköy'deki aileler hangi konularla başvuruyor?</h2>
<p>Ümitköy'den gelen ebeveynlerin başvuru nedenleri çoğu zaman çocuğun gündelik düzenindeki bir değişiklikle başlar: Sabahları okula gitmekte zorlanma, akşamları uykuya dalamama, küçük şeylere verilen büyük öfke tepkileri ya da daha önce rahat olduğu ortamlarda çekingenleşme. Bazı aileler ise öğretmenden gelen bir geri bildirimle yola çıkar. Bu işaretlerin bir kısmı gelişimin doğal parçasıdır; bir kısmı ise çocuğun zorlandığı bir şeyi davranışla anlatma biçimidir. Ayrımı yapmak için önce ebeveynlerle ayrıntılı bir görüşme yapılır.</p>
<ul class="topic-grid">
<li><b>Okul:</b> okula başlama, okul reddi, ders çalışma çatışmaları</li>
<li><b>Duygular:</b> kaygı, korkular, öfke patlamaları</li>
<li><b>Uyku ve yemek:</b> uykuya geçiş, gece uyanmaları, seçici yeme</li>
<li><b>Arkadaşlık:</b> grup içinde zorlanma, dışlanma, utangaçlık</li>
<li><b>Aile değişiklikleri:</b> kardeş, taşınma, ayrılık</li>
<li><b>Ekran:</b> tablet ve telefon etrafında süren kavgalar</li>
</ul>
%(cta)s
<h2>İlk adım: Önce ebeveyn görüşmesi</h2>
<p>Çocukla çalışmaya başlamadan önce genellikle yalnızca ebeveynlerle bir ilk görüşme yapılır. Bu görüşmede çocuğun gelişim öyküsü, evdeki ve okuldaki durumu, sorunun ne zamandır sürdüğü ve ailenin bugüne kadar neler denediği konuşulur. Ebeveynler çocuğun yanında rahat konuşamayacakları konuları bu görüşmede paylaşabilir. Ardından çocukla tanışma görüşmesi planlanır ve sürecin nasıl ilerleyeceği birlikte belirlenir.</p>
<h2>Yaşa göre değişen çalışma biçimi</h2>
<p>Üç-altı yaş arasındaki çocuklarla çalışma büyük ölçüde oyun üzerinden yürür; çocuk yaşadıklarını oyuncaklar, çizimler ve oyun sahneleriyle anlatır. İlkokul çağında oyuna konuşma ve günlük hayattan örnekler eklenir; çocuk duygularını adlandırmayı ve zor anlarda ne yapabileceğini adım adım öğrenir. Ergenliğe yaklaşan çocuklarda ise gencin kendi alanı ve mahremiyeti daha belirleyici hâle gelir. Küçük yaştaki çocuklar için yöntemin ayrıntıları <a href="/oyun-terapisi-ankara/">oyun terapisi</a> sayfamızda yer alır.</p>
<h2>Okul ve öğretmenle iş birliği</h2>
<p>Çocuğun okulda yaşadığı zorluklar söz konusu olduğunda öğretmenin gözlemleri değerli bir bilgi kaynağıdır. Ebeveynin onayıyla öğretmenle görüşmek ya da öğretmenin gözlemlerini ebeveyn aracılığıyla almak, evde ve okulda aynı yaklaşımın izlenmesine yardım eder. Okulla hangi bilgilerin paylaşılacağına her zaman aile karar verir.</p>
<h2>Ümitköy'den ofisimize</h2>
<p>Ofisimiz Yaşamkent'te, Konutkent'e komşu konumdadır ve ücretsiz otopark bulunur. Görüşmeler pazar dahil her gün 09:00–22:00 arasında planlanabilir; pek çok aile görüşmeleri okul çıkışı saatlerine ya da hafta sonuna yerleştirir. Yetişkinler için görüşme seçenekleri <a href="/umitkoy-psikolog/">Ümitköy psikolog</a> sayfamızda, çocuk ve ergen görüşmelerinin genel çerçevesi ise <a href="/cayyolu-cocuk-psikologu/">çocuk ve ergen psikoloğu</a> sayfamızda anlatılır.</p>
<h2>Uzmandan gözlem: "Evde başka, okulda başka"</h2>
<p>Ümitköy'den gelen ebeveynlerin sık anlattığı bir durum, çocuğun evde ve okulda çok farklı davranmasıdır: Okulda uyumlu ve sessiz olan çocuk eve gelince öfkeli ve huzursuzdur ya da tam tersi. Bu çoğu zaman çocuğun gün boyu bastırdığı gerginliği güvende hissettiği yerde boşaltmasıyla ilgilidir. Görüşmelerde bu iki tablonun birlikte ele alınması, ebeveynin çocuğun davranışına farklı bir yerden bakmasını sağlar ve evdeki çatışmaları azaltır.</p>
<h2>Süreç ne kadar sürer?</h2>
<p>Çocuk görüşmelerinin süresi konuya ve çocuğun yaşına göre değişir. Belirli bir korku ya da uyum sorunu üzerine yapılan çalışmalar birkaç ay içinde tamamlanabilirken, birden fazla alanı etkileyen zorluklarda süreç daha uzun olabilir. Görüşmeler genellikle haftada bir yapılır; ilerleme ebeveyn görüşmelerinde düzenli olarak birlikte değerlendirilir. Çocuk kendini daha iyi hissetmeye başladığında görüşmeler hemen kesilmez, aralıklar açılarak sonlandırılır. Bu, öğrenilen becerilerin günlük hayatta yerleşmesine fırsat tanır ve olası küçük geri dönüşlerin de güvenle karşılanmasını sağlar.</p>
<h2>Ne zaman destek almalı?</h2>
<p>Zorlanma birkaç haftadan uzun sürüyorsa, çocuğun okula gitmesini, uykusunu ya da arkadaşlıklarını etkiliyorsa veya ebeveyn olarak ne yapacağınızı bilemediğinizi hissediyorsanız bir çocuk psikoloğuyla görüşmek iyi gelebilir. Çocuğunuzun kendine ya da başkasına zarar verme riski varsa beklemeden 112'yi arayın. Ücretlerin neye göre değiştiğini <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a> sayfamızda anlattık.</p>
''',
 'faqs': [
  ("Ümitköy'den çocuğum için ilk görüşmeye birlikte mi gelmeliyiz?", "Genellikle ilk görüşme yalnızca ebeveynlerle yapılır. Çocuğun öyküsü ve ailenin gözlemleri dinlendikten sonra çocukla tanışma görüşmesi planlanır."),
  ("Çocuk görüşmeleri kaç yaşından itibaren yapılır?", "Okul öncesi dönemden itibaren görüşme yapılabilir. Küçük yaşlarda çalışma çoğunlukla oyun ve ebeveyn görüşmeleriyle yürür."),
  ("Öğretmenle görüşüyor musunuz?", "Ailenin onayıyla öğretmenin gözlemleri alınabilir. Okulla hangi bilgilerin paylaşılacağına aile karar verir."),
  ("Görüşmeleri okul çıkışına planlayabilir miyiz?", "Evet. Görüşmeler pazar dahil her gün 09:00–22:00 arasında planlanabilir; okul çıkışı ve hafta sonu saatleri sık tercih edilir."),
  ("Ümitköy'den randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
})

LANDINGS.append({
 'path': '/yasamkent-cocuk-psikologu/',
 'kw': 'Yaşamkent çocuk psikoloğu',
 'h1': 'Yaşamkent Çocuk Psikoloğu: Ofisimiz Mahallenizde',
 'title': 'Yaşamkent Çocuk Psikoloğu | Çocuk ve Ergen Görüşmeleri',
 'desc': "Yaşamkent'te çocuk psikoloğu: oyun terapisi, ebeveyn görüşmesi, okul ve davranış sorunlarında destek. Ofisimiz Yaşamkent'te; ücretsiz otopark, her gün 09–22.",
 'lead': "Ofisimiz Yaşamkent'te. Çocuğu için destek arayan Yaşamkentli aileler için görüşmelerin nasıl planlandığını, çocuğun sürece nasıl hazırlanacağını ve ebeveynin rolünü bu sayfada anlattık.",
 'body': '''
<h2>Mahallede bir çocuk psikoloğu: Avantajları ve merak edilenler</h2>
<p>Çocuk görüşmeleri çoğu zaman haftalık ve birkaç ay süren bir düzen gerektirir. Ofisin eve yakın olması, okul ve kurs programının arasına görüşme yerleştirmeyi kolaylaştırır; yolun kısa olması çocuğun görüşmeye yorgun ve gergin gelmesini de önler. Yaşamkentli ailelerin bir kısmı ise mahallede tanıdık biriyle karşılaşma ihtimalini merak eder. Bekleme alanı ve randevu düzeni, ailelerin birbiriyle karşılaşmasını en aza indirecek biçimde planlanır; görüşmede konuşulanlar ise etik kurallar çerçevesinde gizli kalır.</p>
<ul class="topic-grid">
<li><b>Okul öncesi:</b> ayrılık kaygısı, tuvalet ve uyku düzeni, öfke nöbetleri</li>
<li><b>İlkokul:</b> okula uyum, dikkat ve ödev çatışmaları, korkular</li>
<li><b>Ortaokul:</b> sınav stresi, arkadaş grubu, beden algısı</li>
<li><b>Ergenlik:</b> içe kapanma, ekran, aileyle iletişim</li>
<li><b>Aile:</b> kardeş kıskançlığı, ayrılık, yeni düzen</li>
<li><b>Ebeveynlik:</b> sınır koymak, tutarlı olmak, birlikte karar almak</li>
</ul>
%(cta)s
<h2>Çocuğunuzu ilk görüşmeye nasıl hazırlarsınız?</h2>
<p>Çocuğa görüşmeyi bir ceza ya da "sorunlu olduğu için" gidilen bir yer gibi anlatmamak önemlidir. Küçük çocuklara "duygular hakkında konuşan ve oyun oynayan biriyle tanışacağız" demek, okul çağındaki çocuklara ise "son zamanlarda zorlandığın şeyleri konuşabileceğin biri" diye anlatmak yeterli olur. Çocuğun sorularını geçiştirmeden yanıtlamak ve ilk görüşmede ebeveynin yakında olacağını bilmesi, kaygısını azaltır. Ayrıntılı öneriler için <a href="/cocuga-psikologa-gidecegini-anlatmak/">çocuğa psikoloğa gideceğini anlatmak</a> yazımıza bakabilirsiniz.</p>
<h2>Oyun terapisi ve diğer yöntemler</h2>
<p>Küçük yaştaki çocuklarla çalışmanın temelinde oyun vardır; çocuk yaşadıklarını ve duygularını oyun aracılığıyla ifade eder. Okul çağında buna duyguları tanıma, zor anlarda sakinleşme ve sorun çözme becerileri üzerine yapılan çalışmalar eklenir. Hangi yöntemin uygun olduğu çocuğun yaşına, konusuna ve ailenin ihtiyacına göre belirlenir. <a href="/oyun-terapisi-ankara/">Oyun terapisi</a> sayfamızda yöntemin ayrıntılarını bulabilirsiniz.</p>
<h2>Ebeveynin rolü</h2>
<p>Çocuk görüşmelerinde ebeveyn, sürecin en önemli ortağıdır. Belirli aralıklarla yapılan ebeveyn görüşmelerinde çocuğun gelişimi değerlendirilir, evde uygulanabilecek küçük adımlar konuşulur ve ebeveynin kendi zorlandığı anlar da ele alınır. Çocuğun görüşmede anlattıkları onun mahremiyeti gözetilerek ele alınır; ebeveynlerle genel yönlendirmeler ve öneriler paylaşılır.</p>
<h2>Ofis ve randevu</h2>
<p>Ofisimiz Yaşamkent'te, Konutkent'e komşu konumdadır ve ücretsiz otopark bulunur. Görüşmeler pazar dahil her gün 09:00–22:00 arasında planlanabilir. Ebeveyn görüşmeleri gerektiğinde online da yapılabilir; çocukla yapılan görüşmeler ise çoğunlukla yüz yüze yürütülür. Yetişkinler için seçenekler <a href="/yasamkent-psikolog/">Yaşamkent psikolog</a> sayfamızda, çocuk ve ergen görüşmelerinin genel çerçevesi <a href="/cayyolu-cocuk-psikologu/">çocuk ve ergen psikoloğu</a> sayfamızda yer alır.</p>
<h2>Uzmandan gözlem: "Ona ne söyleyeceğimizi bilemedik"</h2>
<p>Yaşamkent'ten gelen ebeveynlerin sık paylaştığı bir duygu, çocuğun yaşadığı bir değişiklik karşısında ne söyleyeceğini bilememektir: bir kayıp, bir ayrılık ya da evdeki bir hastalık. Pek çok ebeveyn çocuğu korumak için konuyu hiç açmamayı seçer. Oysa çocuklar evdeki değişikliği genellikle hisseder ve açıklama yapılmadığında boşluğu kendi hayal gücüyle doldurur. Ebeveyn görüşmelerinde çocuğun yaşına uygun, sade ve dürüst bir anlatım birlikte hazırlanır.</p>
<h2>Ebeveynler farklı düşündüğünde</h2>
<p>Bazı ailelerde ebeveynlerden biri destek almayı gerekli görürken diğeri "zamanla geçer" diye düşünür. Bu farklılık doğaldır ve çocuğa zarar vermez; önemli olan kararın çocuğun önünde tartışılmamasıdır. İlk ebeveyn görüşmesine iki ebeveynin birlikte katılması, iki farklı bakış açısının da dinlenmesini ve ortak bir yol bulunmasını kolaylaştırır. Ayrı yaşayan ebeveynlerde de mümkünse iki tarafın sürece dahil olması, çocuğun iki evde de benzer bir yaklaşımla karşılaşmasına yardım eder. Bir ebeveynin katılamadığı durumlarda süreç diğer ebeveynle başlatılabilir.</p>
<h2>Ne zaman destek almalı?</h2>
<p>Çocuğunuzdaki değişiklik birkaç haftadır sürüyor, okul, uyku ya da arkadaşlık ilişkilerini etkiliyorsa veya aile olarak çıkış yolu bulmakta zorlanıyorsanız bir çocuk psikoloğuyla görüşmek iyi gelebilir. Çocuğunuzun ya da bir başkasının güvenliği risk altındaysa beklemeden 112'yi arayın. Ücretlerin neye göre değiştiğini <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a> sayfamızda anlattık.</p>
''',
 'faqs': [
  ("Yaşamkent'te mahallede biriyle karşılaşır mıyız?", "Randevular, bekleme alanında ailelerin karşılaşmasını en aza indirecek biçimde planlanır. Görüşmede konuşulanlar etik kurallar çerçevesinde gizli kalır."),
  ("Çocuğumla görüşmeler online yapılabilir mi?", "Ebeveyn görüşmeleri gerektiğinde online yapılabilir. Çocukla yapılan görüşmeler ise çoğunlukla yüz yüze yürütülür."),
  ("Çocuğum görüşmede anlattıklarını bize söyler misiniz?", "Çocuğun anlattıkları mahremiyeti gözetilerek ele alınır; ebeveynlerle genel yönlendirmeler paylaşılır. Güvenlik riski olduğunda aile mutlaka bilgilendirilir."),
  ("Görüşmeler ne sıklıkla yapılır?", "Çocuk görüşmeleri genellikle haftada bir planlanır; ebeveyn görüşmeleri belirli aralıklarla eklenir."),
  ("Yaşamkent'ten randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
})


# 26 Ara 2026 – yeni semt sayfası
LANDINGS.append({
 'path': '/koru-psikolog/',
 'kw': 'Koru psikolog',
 'h1': 'Koru Psikolog',
 'title': 'Koru Psikolog | Yüz Yüze ve Online – RN Psikoloji',
 'desc': "Koru'dan psikolog arayanlar için Konutkent ofisinde yüz yüze ya da online görüşme: yetişkin, çift, ergen ve çocuk. Ücretsiz otopark, her gün 09–22.",
 'lead': "Koru'da yaşayan yetişkinler, çiftler ve aileler için Konutkent ofisimizde yüz yüze; yoğun haftalarda online psikolojik danışmanlık.",
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Koru'dan psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Koru'dan ofisimize kısa bir mesafede ulaşılır. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>Koru'dan en sık ergenlik ve sınav dönemi, iki ebeveynin de çalıştığı ailelerde iş–ev dengesi ve çift ilişkisi için başvuruluyor.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_koru"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Koru%%27dan%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Koru'da yaşayan aileler ve yetişkinler için psikolojik destek</h2>
<p>Koru, Çayyolu'nun batısında, site yaşamının ve geniş ailelerin yoğun olduğu bir yerleşim. Başvurularda en çok duyduğumuz cümle, gün içinde herkesin kendi programına dağıldığı bir evde "birbirimize yetişemiyoruz" duygusu. Sabah servisleri, iş yolu, akşam kursları ve antrenmanlar arasında aile bir ekip gibi işler; ama bu ekipte duygular çoğu zaman konuşulmadan kalır. Görüşmelerde bu temponun her aile üyesini nasıl etkilediğine birlikte bakıyoruz.</p>
<p>Koru'dan bize ulaşanlar arasında yetişkinler, çiftler, ergenler ve küçük çocuklu aileler var. Bireysel görüşmeler, çift görüşmeleri, ebeveyn danışmanlığı ve çocuklarla oyun temelli çalışma aynı ofiste, ihtiyaca göre planlanır.</p>
%(cta)s
<h2>Ergenlik ve sınav dönemi</h2>
<p>Koru'daki ailelerin sık başvuru nedenlerinden biri, lise çağındaki gençlerin sınav dönemidir. Bu dönemde gencin uykusu, iştahı ve ruh hâli değişebilir; ebeveynler ise "nasıl destek olacağımızı bilmiyoruz" diye gelir. Bazı gençler odasına kapanır, bazıları her konuşmayı tartışmaya çevirir. Görüşmelerde gençle ayrı, ebeveynlerle ayrı ve gerektiğinde birlikte çalışılır. Amaç yalnızca sınav kaygısını azaltmak değil, evde konuşmanın yeniden mümkün olmasıdır. Ayrıntılı bilgi için <a href="/cayyolu-cocuk-psikologu/">çocuk ve ergen görüşmeleri</a> sayfamıza bakabilirsiniz.</p>
<h2>İki ebeveynin de çalıştığı evlerde iş–ev dengesi</h2>
<p>Çalışan iki ebeveynin olduğu evlerde yük çoğu zaman görünmez biçimde paylaşılır: Kim okul toplantısına gidecek, kim hasta çocukla evde kalacak, akşam yemeğini kim düşünecek? Bu sorular konuşulmadığında küçük kırgınlıklar birikir. Görüşmelerde sorumlulukların nasıl dağıldığını açıkça konuşmak, her iki ebeveynin de "yalnız taşıyorum" duygusunu azaltır. Eşler arasında gerginlik belirginleştiyse <a href="/cayyolu-cift-terapisi/">çift terapisi</a> de sürece eklenebilir.</p>
<h2>Yetişkinler için bireysel görüşmeler</h2>
<p>Koru'dan bireysel görüşme için başvuran yetişkinler en sık kaygı, uyku sorunları, iş yerindeki baskı ve yaşam geçişlerinden söz ediyor. Bazıları ise belirgin bir sorun olmadan, "bir süredir kendim gibi değilim" diye gelir. İlk görüşmede bu duygunun nereden geldiği ve görüşmelerden ne beklendiği konuşulur. Terapist seçimine dair merak ettikleriniz için <a href="/cayyolu-terapist/">Çayyolu'nda terapist</a> sayfamıza göz atabilirsiniz.</p>
%(cta)s
<h2>Uzmandan gözlem: "Bir hafta sonu dinlenirsek geçer"</h2>
<p>Koru'dan gelen ailelerde sık duyduğumuz bir beklenti, yoğun bir dönemin ardından kısa bir tatilin her şeyi düzelteceği düşüncesidir. Dinlenmek gerçekten iyi gelir; ama evdeki iletişim düzeni değişmediğinde aynı gerginlik birkaç gün içinde geri döner. Çoğu zaman fark yaratan, haftanın içine küçük ama düzenli bir "konuşma zamanı" koymaktır. Görüşmelerde bunun ailenize uygun biçimini birlikte bulmaya çalışırız.</p>
<h2>Ne zaman destek almalı?</h2>
<p>Zorlanma haftalardır sürüyorsa; uyku, okul ya da iş düzeni bozulduysa; evde tartışmalar sıklaştıysa ya da bir aile üyesi belirgin biçimde içine kapandıysa bir uzmanla konuşmak iyi gelebilir. Kendinizin ya da bir yakınınızın güvenliğiyle ilgili acil bir durum varsa beklemeden 112'yi arayın.</p>
<p>Komşu semtlerden <a href="/umitkoy-psikolog/">Ümitköy</a> ve <a href="/yasamkent-psikolog/">Yaşamkent</a> sayfalarımıza da bakabilir, ücretleri neyin belirlediğini <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a> sayfamızda okuyabilirsiniz.</p>
''',
 'faqs': [
  ("Koru'dan ofisinize nasıl ulaşırım?", "Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır ve Koru'dan kısa bir mesafededir; binada ücretsiz otopark bulunur."),
  ('Ergen çocuğum için görüşme yapıyor musunuz?', 'Evet. Gençle ayrı, ebeveynlerle ayrı ve gerektiğinde birlikte görüşmeler planlanır; gencin mahremiyeti gözetilir.'),
  ('Akşam ya da hafta sonu randevu var mı?', 'Evet. Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir.'),
  ('Online görüşme yapılabilir mi?', 'Evet. Ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.'),
  ("Koru'dan randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
})


# 26 Ara 2026 – yeni semt sayfası
LANDINGS.append({
 'path': '/mutlukent-psikolog/',
 'kw': 'Mutlukent psikolog',
 'h1': 'Mutlukent Psikolog',
 'title': 'Mutlukent Psikolog | Yüz Yüze ve Online – RN Psikoloji',
 'desc': "Mutlukent'ten psikolog arayanlar için Konutkent ofisinde yüz yüze ya da online görüşme: yetişkin, çift ve aile. Ücretsiz otopark, her gün 09–22.",
 'lead': "Mutlukent'te yaşayan yetişkinler, çiftler ve aileler için Konutkent ofisimizde yüz yüze ya da online psikolojik danışmanlık.",
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Mutlukent'ten psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Mutlukent'ten ofisimize kısa bir mesafede ulaşılır. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>Mutlukent'ten en sık çocukları büyüyen ebeveynler, yetişkin çocuklarıyla ilişkisini yeniden kuran aileler ve çiftler başvuruyor.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_mutlukent"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Mutlukent%%27ten%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Mutlukent'ten gelen danışanlarımız</h2>
<p>Mutlukent, Çayyolu ve Ümitköy çevresinde, uzun yıllardır yerleşik ailelerin yaşadığı oturmuş bir semt. Bu semtten gelen başvurularda aile yaşam döngüsünün geç dönemlerine ait konular öne çıkıyor: Çocukların üniversiteye ya da başka bir şehre gitmesi, evin sessizleşmesi, emekliliğe yaklaşmak, yaşlanan anne babaya bakım. Bunlar doğal geçişlerdir; ama kimi zaman beklenmedik bir boşluk ya da gerginlik duygusuyla birlikte gelir.</p>
<p>Ofisimizde yetişkin, çift, aile, ergen ve çocuk görüşmeleri yapılır. İlk görüşmede başvuru nedeninizi ve size uygun görüşme düzenini birlikte belirleriz.</p>
%(cta)s
<h2>Çocuklar evden ayrıldığında</h2>
<p>Yıllarca günlük programı çocukların okulu ve ihtiyaçları belirlemiş ebeveynler için evin bir anda sessizleşmesi kafa karıştırıcı olabilir. Kimi ebeveyn kendini işe vurur, kimi sürekli telefonla çocuğunu arar, kimi ise eşiyle yıllardır konuşulmamış konularla yüz yüze gelir. Görüşmelerde bu dönemi bir kayıp kadar yeni bir başlangıç olarak da ele almaya, çift olarak ortak bir hayatı yeniden düşünmeye alan açarız. Bu süreçte eşler arasında uzaklaşma belirginleştiyse <a href="/cayyolu-cift-terapisi/">çift terapisi</a> yardımcı olabilir.</p>
<h2>Yetişkin çocukla ilişkiyi yeniden kurmak</h2>
<p>Çocuk büyüdükçe ebeveynlik biçimi de değişmek zorundadır. Mutlukent'ten gelen ailelerde sık konuştuğumuz konulardan biri, yetişkin çocuğun kararlarına ne ölçüde karışılacağıdır: iş seçimi, evlilik, taşınma ya da para. Ebeveynin endişesi ile gencin özerklik ihtiyacı çatıştığında konuşmalar kısa sürede kırgınlığa dönüşebilir. Görüşmeler bu ilişkiyi kontrolden çok karşılıklı saygı üzerine yeniden kurmaya yardım eder.</p>
<h2>Kendini kaybolmuş hisseden yetişkinler</h2>
<p>Bu semtten bireysel görüşme için gelen yetişkinler çoğu zaman "hep başkaları için yaşadım, şimdi ne istediğimi bilmiyorum" der. Uzun yıllar aile, iş ve sorumluluklar etrafında şekillenen bir hayatın ardından kişinin kendi ihtiyaçlarını yeniden fark etmesi zaman alabilir. Bireysel görüşmelerde değerler, ilgi alanları ve ilişkiler üzerine çalışılır. Terapist seçimine dair bilgiler <a href="/cayyolu-terapist/">Çayyolu'nda terapist</a> sayfamızda yer alıyor.</p>
%(cta)s
<h2>Uzmandan gözlem: "Artık sorun çıkaracak yaşta değiliz"</h2>
<p>Mutlukent'ten gelen bazı çiftler, uzun bir evliliğin ardından destek almayı yadırgadıklarını söyler. Oysa ilişkide en çok değişimin yaşandığı dönemlerden biri tam da çocukların evden ayrıldığı yıllardır. Yıllarca ebeveyn olarak birlikte çalışmış iki kişi, yeniden "çift" olmayı öğrenmek zorunda kalır. Bu konuları konuşmak için hiçbir yaş geç değildir; çoğu zaman birkaç görüşme bile iletişimi belirgin biçimde rahatlatır.</p>
<h2>Ne zaman destek almalı?</h2>
<p>Uzun süredir devam eden bir isteksizlik, uyku ve iştah değişiklikleri, eşinizle ya da çocuğunuzla tekrar eden tartışmalar veya yaşlanan bir yakınınıza bakım verirken tükenmişlik hissediyorsanız bir uzmanla konuşmak iyi gelebilir. Acil bir durumda beklemeden 112'yi arayın.</p>
<p>Yakın semtlerden <a href="/umitkoy-psikolog/">Ümitköy</a> ve <a href="/konutkent-psikolog/">Konutkent</a> sayfalarımıza da bakabilirsiniz; ücret bilgisi için <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a>.</p>
''',
 'faqs': [
  ("Mutlukent'ten ofisinize nasıl ulaşırım?", "Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır ve Mutlukent'ten kısa bir mesafededir; binada ücretsiz otopark bulunur."),
  ('Çocuklarımız evden ayrıldıktan sonra yaşadığımız boşluk için destek alabilir miyiz?', 'Evet. Bu dönem hem bireysel hem çift görüşmelerinde sık ele alınan doğal bir yaşam geçişidir.'),
  ('Uzun yıllık evlilikte çift terapisi işe yarar mı?', 'Evet. Çocukların evden ayrıldığı yıllar ilişkide en çok değişimin yaşandığı dönemlerdendir; görüşmeler iletişimi yeniden kurmaya yardım eder.'),
  ('Online görüşme yapılabilir mi?', 'Evet. Ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.'),
  ("Mutlukent'ten randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
})


# 26 Ara 2026 – yeni semt sayfası
LANDINGS.append({
 'path': '/dodurga-psikolog/',
 'kw': 'Dodurga psikolog',
 'h1': 'Dodurga Psikolog',
 'title': 'Dodurga Psikolog | Yüz Yüze ve Online – RN Psikoloji',
 'desc': "Dodurga'dan psikolog arayanlar için Konutkent ofisinde yüz yüze ya da online görüşme: çocuk, ebeveyn, çift ve yetişkin. Ücretsiz otopark.",
 'lead': "Dodurga'da yaşayan aileler ve yetişkinler için Konutkent ofisimizde yüz yüze; yoğun haftalarda online psikolojik danışmanlık.",
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Dodurga'dan psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Dodurga'dan ofisimize araçla kısa bir mesafede ulaşılır. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>Dodurga'dan en sık yeni taşınan genç aileler, okul öncesi ve ilkokul çağında çocuğu olan ebeveynler başvuruyor.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_dodurga"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Dodurga%%27dan%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Dodurga'da yeni bir düzen kuran aileler için</h2>
<p>Dodurga, Çayyolu'nun güneyinde son yıllarda hızla gelişen, yeni sitelerin ve genç ailelerin yoğunlaştığı bir bölge. Buradan gelen başvurularda taşınmanın kendisi sık bir konu: Yeni ev, yeni okul, işe giden yolun değişmesi, eski komşulardan ve aile büyüklerinden uzaklaşmak. Taşınma çoğu zaman güzel bir hedefle yapılır; ama ilk aylar beklenenden daha yorucu geçebilir ve bu yorgunluk aile içi ilişkilere yansır.</p>
<p>Ofisimizde yetişkin, çift, aile ve çocuk görüşmeleri yapılır; küçük çocuklarla çalışmada oyun ve ebeveyn görüşmeleri birlikte yürür.</p>
%(cta)s
<h2>Okul öncesi ve ilkokul çağındaki çocuklar</h2>
<p>Dodurga'daki ailelerin önemli bir kısmının küçük çocukları var. En sık duyduğumuz konular uyku düzeni, yeni okula ya da kreşe uyum, ayrılırken ağlama, öfke nöbetleri ve kardeş kıskançlığı. Bu yaşta çocuklar duygularını sözle değil davranışla anlatır; taşınma gibi bir değişiklikten sonra daha küçük yaştaki alışkanlıklara geri dönmeleri sık görülür. Çalışmaya genellikle ebeveynlerle bir ön görüşmeyle başlanır; gerekirse çocukla oyun temelli görüşmeler planlanır. Ayrıntılar için <a href="/cayyolu-cocuk-psikologu/">çocuk psikoloğu</a> sayfamıza bakabilirsiniz.</p>
<h2>Taşınma sonrası çift ilişkisi</h2>
<p>Taşınma kararını çoğu zaman eşlerden biri daha çok ister, diğeri daha çok fedakârlık yapar. Bir eşin iş yolunun uzaması, diğerinin evde daha fazla yük üstlenmesi ya da sosyal çevrenin daralması söylenmeyen kırgınlıklar doğurabilir. Bu kırgınlıklar genellikle bulaşık, fatura ya da çocuğun uyku saati gibi küçük konular üzerinden tartışmaya dönüşür. <a href="/cayyolu-cift-terapisi/">Çift görüşmelerinde</a> bu dengesizliği suçlamadan konuşmak ve yeni evde ortak bir düzen kurmak üzerinde çalışılır.</p>
<h2>Yeni bir çevrede yalnızlık</h2>
<p>Dodurga'ya başka bir şehirden ya da Ankara'nın uzak bir semtinden taşınan yetişkinler, ilk aylarda belirgin bir yalnızlık duygusundan söz ediyor. Özellikle evden çalışan ya da küçük çocukla evde kalan ebeveynler için gün çok uzun ve sessiz geçebilir. Bireysel görüşmelerde bu duygunun yanı sıra kişinin yeni çevrede kendine nasıl bir alan açabileceği de konuşulur. Terapist seçimiyle ilgili bilgiler için <a href="/cayyolu-terapist/">Çayyolu'nda terapist</a> sayfamıza göz atabilirsiniz.</p>
%(cta)s
<h2>Uzmandan gözlem: "Ev bitince her şey yoluna girecek sanıyorduk"</h2>
<p>Yeni bir eve taşınan ailelerden sık duyduğumuz bu cümle, ev hazırlığı sürecinde ertelenmiş duyguların taşınmadan sonra ortaya çıktığını anlatır. Aylarca süren hazırlık, kredi, tadilat ve kararlar sırasında herkes "sonra konuşuruz" der. Taşınma bitip hayat yavaşladığında birikmiş yorgunluk ve kırgınlıklar görünür hâle gelir. Bu normaldir; çoğu aile için birkaç görüşmede bu birikimi konuşmak yeni evde daha sakin bir başlangıç yapmayı kolaylaştırır.</p>
<h2>Ne zaman destek almalı?</h2>
<p>Çocuğunuzun uyku, yemek ya da davranışlarındaki değişiklik haftalardır sürüyorsa, eşinizle tartışmalar sıklaştıysa ya da kendinizi sürekli yorgun ve yalnız hissediyorsanız bir uzmanla konuşmak iyi gelebilir. Acil bir durumda beklemeden 112'yi arayın.</p>
<p>Yakın semtlerden <a href="/yasamkent-psikolog/">Yaşamkent</a> ve <a href="/incek-psikolog/">İncek</a> sayfalarımıza da bakabilirsiniz; ücretler için <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a>.</p>
''',
 'faqs': [
  ("Dodurga'dan ofisinize nasıl ulaşırım?", "Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır ve Dodurga'dan araçla kısa bir mesafededir; binada ücretsiz otopark bulunur."),
  ('Küçük çocuğumuz taşınmadan sonra uyumakta zorlanıyor, destek alabilir miyiz?', 'Evet. Taşınma sonrası uyku ve uyum zorlukları sık görülür; genellikle ebeveyn görüşmesiyle başlanır, gerekirse çocukla oyun temelli çalışılır.'),
  ('Çift görüşmesi için ikimizin de gelmesi şart mı?', 'Genellikle iki eş birlikte katılır; eşiniz hazır değilse bireysel olarak başlayabilirsiniz.'),
  ('Akşam ya da hafta sonu randevu var mı?', 'Evet. Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir.'),
  ("Dodurga'dan randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
})


# 26 Ara 2026 – yeni semt sayfası
LANDINGS.append({
 'path': '/angora-evleri-psikolog/',
 'kw': 'Angora Evleri psikolog',
 'h1': 'Angora Evleri Psikolog',
 'title': 'Angora Evleri Psikolog | Yüz Yüze ve Online – RN Psikoloji',
 'desc': "Angora Evleri ve Beysukent'ten psikolog arayanlar için Konutkent ofisinde yüz yüze ya da online, gizliliğe özen gösterilen görüşmeler.",
 'lead': 'Angora Evleri ve çevresindeki yetişkinler, çiftler ve aileler için Konutkent ofisimizde yüz yüze ya da online psikolojik danışmanlık.',
 'body': '''
<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Angora Evleri'nden psikolog görüşmesi nasıl yapılır?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Angora Evleri, Beysukent tarafındadır; ofisimize araçla kısa bir mesafede ulaşılır. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur.</li><li>Angora Evleri'nden en sık ergen-ebeveyn ilişkisi, çift ilişkisi ve gizliliğe önem veren yetişkinlerin bireysel görüşmeleri için başvuruluyor.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında planlanabilir; ofise gelmenin zor olduğu haftalarda aynı uzmanla online görüşme yapılabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_angora_evleri"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Angora%%20Evleri%%27nden%%20yaz%%C4%%B1yorum%%2C%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp'tan yazın</a></div></div>
<h2>Angora Evleri ve çevresinden gelen danışanlarımız</h2>
<p>Angora Evleri, Beysukent tarafında site ve müstakil konutlardan oluşan, ailelerin uzun süre yaşamayı tercih ettiği bir yerleşim. Bu bölgeden gelen danışanlar arasında yetişkinler, çiftler ve ergenlik çağında çocuğu olan aileler öne çıkıyor. Sık duyduğumuz bir ihtiyaç da gizlilik: Komşuların, okul çevresinin ya da iş çevresinin birbirini tanıdığı bir ortamda kişiler, destek aldıklarının duyulmamasını önemsiyor.</p>
<p>Görüşmelerde konuşulanlar etik kurallar çerçevesinde gizli tutulur; gizliliğin tek istisnası ciddi bir güvenlik riskidir ve bu sınır ilk görüşmede açıkça anlatılır. Ofise gelmek istemeyenler için görüşmeler online da yapılabilir.</p>
%(cta)s
<h2>Ergenlerle ebeveynler arasında</h2>
<p>Bu bölgeden gelen ailelerin sık konularından biri, ergenlik çağındaki gençle iletişimin kopmasıdır. Telefon ve sosyal medya kullanımı, ders başarısı, arkadaş çevresi ve eve dönüş saatleri gibi konular evde gerginlik yaratabilir. Bazı gençler ebeveynlerinin beklentilerinin ağırlığını sessizce taşır ve bunu ancak uyku, iştah ya da ders motivasyonundaki değişikliklerle belli eder. Görüşmelerde gence kendi alanında dinlenme imkânı tanınır, ebeveynlerle ise gencin mahremiyetini koruyarak çalışılır. Ayrıntılar için <a href="/cayyolu-cocuk-psikologu/">çocuk ve ergen görüşmeleri</a>.</p>
<h2>Uzun ilişkilerde yeniden yakınlaşmak</h2>
<p>Angora Evleri'nden gelen çiftlerin bir kısmı uzun süredir birlikte; çocuklar büyümüş, kariyerler oturmuş, ama aradaki yakınlık bir yerde kaybolmuş. "Kavga etmiyoruz ama konuşmuyoruz da" cümlesi bu çiftlerde sık duyulur. <a href="/cayyolu-cift-terapisi/">Çift görüşmelerinde</a> bu sessizliğin arkasındaki kırgınlıklar ve karşılanmamış ihtiyaçlar suçlamadan konuşulur; iki kişinin yeniden birbirine merak duyabilmesi için küçük ama düzenli adımlar planlanır.</p>
<h2>Gizliliğe önem veren yetişkinler için bireysel görüşmeler</h2>
<p>Bireysel görüşme için başvuran yetişkinler en sık iş yükü, kaygı, uyku sorunları ve kendini sürekli güçlü göstermek zorunda hissetmekten söz ediyor. Çevresinde "her şey yolunda" görünen kişiler için zorlandığını kabul etmek ayrıca zor olabilir. Görüşmeler bu yükü güvenli bir alanda konuşmaya ve kişinin kendine daha gerçekçi beklentiler kurmasına yardım eder. Terapist seçimine dair ayrıntılar <a href="/cayyolu-terapist/">Çayyolu'nda terapist</a> sayfamızda.</p>
%(cta)s
<h2>Uzmandan gözlem: "Kimse bilmesin istiyorum"</h2>
<p>İlk aramada sık duyduğumuz bu cümle, destek almanın hâlâ bir zayıflık gibi algılandığını gösteriyor. Oysa görüşmeye gelen pek çok kişi, çevresinde güçlü ve başarılı olarak bilinen insanlardır. Gizliliğin nasıl korunduğunu baştan konuşmak bu kaygıyı büyük ölçüde azaltır; bazı danışanlar da ilk görüşmeleri online yaparak başlamayı tercih eder.</p>
<h2>Ne zaman destek almalı?</h2>
<p>Zorlandığınız durum haftalardır sürüyorsa, ergen çocuğunuzla iletişim tamamen koptuysa, eşinizle aranızdaki mesafe büyüdüyse ya da kendinizi sürekli gergin ve yorgun hissediyorsanız bir uzmanla konuşmak iyi gelebilir. Acil bir durumda beklemeden 112'yi arayın.</p>
<p>Yakın semtlerden <a href="/beysukent-psikolog/">Beysukent</a> ve <a href="/bilkent-psikolog/">Bilkent</a> sayfalarımıza da bakabilirsiniz; ücretler için <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a>.</p>
''',
 'faqs': [
  ("Angora Evleri'nden ofisinize nasıl ulaşırım?", "Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399'dadır; Angora Evleri'nden araçla kısa bir mesafededir ve binada ücretsiz otopark bulunur."),
  ('Görüşmelerde gizlilik nasıl korunuyor?', 'Konuşulanlar etik kurallar çerçevesinde gizli tutulur; tek istisna ciddi bir güvenlik riskidir ve bu sınır ilk görüşmede anlatılır.'),
  ('Ergen çocuğumuz görüşmeye gelmek istemiyor, ne yapabiliriz?', 'Ebeveyn görüşmeleriyle başlanabilir; gencin hazır hissettiğinde katılması için nasıl yaklaşılacağı birlikte planlanır.'),
  ('İlk görüşmeyi online yapabilir miyim?', 'Evet. İsteyenler ilk görüşmeyi online yapıp sonra yüz yüze devam edebilir.'),
  ('Randevu almak için ne yapmalıyım?', "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ],
})

# 28 Ara 2026 – semt + çocuk psikoloğu (Konutkent)
LANDINGS.append({'mod': '2026-12-28', 'path': '/konutkent-cocuk-psikologu/', 'kw': 'Konutkent çocuk psikoloğu', 'h1': 'Konutkent Çocuk Psikoloğu: Aynı Semtte Çocuk ve Ebeveyn Desteği', 'title': 'Konutkent Çocuk Psikoloğu | Oyun Terapisi ve Ebeveyn Görüşmesi', 'desc': "Konutkent'te çocuk psikoloğu: okul uyumu, kaygı, öfke ve ebeveyn görüşmeleri; aynı semtte ofis, ücretsiz otopark, her gün 09–22. Randevu: 0552 418 79 73.", 'lead': "Konutkent'teki aileler için çocuk görüşmeleri aynı semtteki ofisimizde yapılıyor. Bu sayfada sürecin nasıl başladığını, neler beklemeniz gerektiğini ve ilk adımı anlattık.", 'body': '<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC"><p style="margin:0 0 6px;font-weight:700">Kısa cevap: Konutkent\'te çocuğum için psikolog görüşmesi nasıl başlar?</p><ul style="margin:0;padding-left:20px;line-height:1.7"><li>Ofisimiz Konutkent\'in içinde, Dumlupınar Bulvarı No:399\'dadır; Konutkent\'ten gelen aileler için yol en kısa olanıdır ve binada ücretsiz otopark bulunur.</li><li>İlk görüşme çocuk olmadan, yalnızca ebeveynlerle yapılır; çocuğunuzu ne zaman ve nasıl getireceğinizi birlikte planlarız.</li><li>Randevular pazar dahil her gün 09:00–22:00 arasında, okul çıkışı ve hafta sonu saatlerinde de planlanabilir.</li></ul><p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; aramanız sizi randevuya bağlamaz, uygun günü birlikte belirleyelim.</p><div class="btn-row" data-cta-area="semt_kutu_konutkent_cocuk"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a><a class="btn btn-wa" href="https://wa.me/905524187973?text=Merhaba%%2C%%20Konutkent%%27ten%%20yaz%%C4%%B1yorum%%2C%%20%%C3%%A7ocu%%C4%%9Fum%%20i%%C3%%A7in%%20randevu%%20bilgisi%%20almak%%20istiyorum." target="_blank" rel="noopener">WhatsApp\'tan yazın</a></div></div>\n<h2>Konutkent\'teki aileler çocukları için neden başvuruyor?</h2>\n<p>Konutkent\'te büyüyen çocukların günü çoğu zaman site, okul servisi ve kurs arasında geçer. Bu düzen çocuğa güvenli bir alan sağlar; ama bazen küçük işaretler de bu yoğun akışın içinde gözden kaçar. Ebeveynler genellikle şöyle cümlelerle arar: "Eskiden severek gittiği okula artık ağlayarak gidiyor", "Kardeşi doğduğundan beri bambaşka bir çocuk oldu", "Ödev saati her akşam kavgaya dönüşüyor".</p>\n<p>Bu cümlelerin ortak noktası, çocuğun bir şeyi kelimelerle değil davranışla anlatmasıdır. Çocuk psikoloğuyla çalışmanın amacı, bu davranışın arkasındaki ihtiyacı birlikte görmek ve evde uygulanabilir küçük adımlar bulmaktır.</p>\n<ul class="topic-grid">\n<li><b>Okula uyum:</b> okula başlama, yeni okul, sabah gerginliği</li>\n<li><b>Kardeş ve aile:</b> yeni kardeş, kıskançlık, ebeveyn ayrılığı</li>\n<li><b>Duygular:</b> korkular, kaygı, ani öfke patlamaları</li>\n<li><b>Ders ve dikkat:</b> ödev çatışmaları, odaklanma güçlüğü</li>\n<li><b>Sosyal ilişkiler:</b> site içinde ya da okulda arkadaş edinememe</li>\n<li><b>Gece düzeni:</b> yalnız uyuyamama, kâbuslar, gece uyanmaları</li>\n</ul>\n<h2>Aynı semtte olmanın avantajı: düzenli görüşme</h2>\n<p>Çocuklarla yapılan çalışmalarda en belirleyici şeylerden biri sürekliliktir. Haftalık görüşmeler uzun bir trafik yolculuğuna dönüştüğünde aileler zamanla randevuları seyreltmek zorunda kalabiliyor. Konutkent\'ten gelen ailelerin büyük kısmı için ofise geliş kısa sürüyor; bu da görüşmelerin okul çıkışına sıkıştırılabilmesini ve çocuğun yorgun düşmeden gelmesini kolaylaştırıyor.</p>\n<p>Okul servisinden indikten sonra kısa bir mola verip görüşmeye gelmek, akşam yemeği ve uyku düzenini bozmadan sürecin devam etmesini sağlar. Binadaki ücretsiz otopark, küçük kardeşle birlikte gelen ebeveynler için de işi kolaylaştırır.</p>\n%(cta)s\n<h2>Süreç nasıl ilerler?</h2>\n<p><b>1. Ebeveyn görüşmesi:</b> Çocuğunuzun gelişim öyküsü, sizi kaygılandıran durumun ne zaman başladığı, evde ve okulda neler gözlemlediğiniz konuşulur. Bu görüşmede çocuğunuz yanınızda olmaz; böylece her şeyi rahatça anlatabilirsiniz.</p>\n<p><b>2. Çocukla tanışma:</b> Çocuğunuzla yaşına uygun bir biçimde tanışılır. Küçük çocuklarda bu tanışma çoğunlukla oyun ve resim üzerinden olur; okul çağındaki çocuklarla sohbet ve oyun birlikte kullanılır.</p>\n<p><b>3. Birlikte plan:</b> Gözlemler size aktarılır ve görüşmelerin sıklığı, hedefleri ve evde neler yapılabileceği birlikte belirlenir. Gerekirse ailenin onayıyla okuldan da bilgi alınır.</p>\n<p><b>4. Düzenli değerlendirme:</b> Belirli aralıklarla ebeveyn görüşmesi yapılır; neler değişti, neler zorlamaya devam ediyor birlikte bakılır.</p>\n<h2>Uzmandan gözlem: "Bir şey yok ama bir şey var"</h2>\n<p>Ailelerin sık anlattığı bir durum, çocuğun sorulduğunda "bir şeyim yok" demesi ama davranışlarının farklı bir şey söylemesidir. Okul öncesi ve ilkokul çağındaki çocuklar hissettiklerini çoğu zaman adlandıramaz; karın ağrısı, uykuya geçememe ya da evde küçük şeylere verilen büyük tepkiler bu yüzden önemli ipuçlarıdır. Bu dönemde çocuğu "anlatması" için zorlamak yerine, oyun içinde ifade etmesine alan açmak çoğu zaman daha çok şey gösterir. Ebeveynin de bu sürecin içinde olması, değişikliğin evde kalıcı hâle gelmesini sağlar.</p>\n<h2>Ebeveynler için küçük bir hazırlık listesi</h2>\n<ul>\n<li>Durumun ne zaman başladığını ve o dönemde ailede neler değiştiğini not edin.</li>\n<li>Zorluğun hangi saatlerde ve hangi ortamlarda arttığına bakın.</li>\n<li>Öğretmenin gözlemlerini, sizin için uygunsa, kısaca yazıya geçirin.</li>\n<li>Çocuğunuza görüşmeyi "sorunlu olduğun için" değil, "duygularla ilgili konuşmayı ve oynamayı bilen biriyle tanışacağız" diye anlatın.</li>\n</ul>\n<p>Daha geniş bilgi için <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk ve ergen psikoloğu</a> sayfamıza; Konutkent\'te yetişkin ve çift görüşmeleri için <a href="/konutkent-psikolog/">Konutkent psikolog</a> sayfamıza bakabilirsiniz. Komşu semtlerden gelen aileler için <a href="/umitkoy-cocuk-psikologu/">Ümitköy çocuk psikoloğu</a> ve <a href="/yasamkent-cocuk-psikologu/">Yaşamkent çocuk psikoloğu</a> sayfalarımız da var.</p>\n<h2>Online görüşme çocuklar için uygun mu?</h2>\n<p>Küçük çocuklarla yapılan çalışmada yüz yüze görüşme genellikle daha verimlidir; oyun malzemeleri ve odanın kendisi sürecin bir parçasıdır. Bununla birlikte ebeveyn görüşmeleri, yoğun haftalarda ya da şehir dışındayken online da yapılabilir. Ergenlik çağındaki gençlerle ise bazı görüşmelerin online yürütülmesi mümkündür. Hangi düzenin çocuğunuz için uygun olduğuna ilk ebeveyn görüşmesinde birlikte karar veriyoruz.</p>\n<h2>Ne zaman destek almalı?</h2>\n<p>Zorluk birkaç haftadır sürüyorsa, okul, uyku ya da arkadaşlık ilişkilerini belirgin biçimde etkiliyorsa veya siz ebeveyn olarak tükenmiş hissediyorsanız destek almak için uygun bir zamandır. Çocuğunuzun kendine ya da başkasına zarar verme riski olduğunu düşündüğünüz acil bir durumda beklemeden 112\'yi arayın.</p>\n', 'faqs': [("Konutkent'te çocuk görüşmeleri nerede yapılıyor?", "Görüşmeler Konutkent'teki ofisimizde, Dumlupınar Bulvarı No:399 Kat:28'de yapılır; binada ücretsiz otopark vardır."), ('İlk görüşmeye çocuğumu getirmeli miyim?', 'Hayır. İlk görüşme yalnızca ebeveynlerle yapılır; çocukla tanışma görüşmesi bu görüşmeden sonra birlikte planlanır.'), ('Hangi yaştaki çocuklarla çalışıyorsunuz?', 'Okul öncesi dönemden itibaren çocuklarla çalışılır; küçük yaşlarda görüşmeler oyun ve ebeveyn görüşmeleri ağırlıklı yürür. Ergenlik dönemindeki gençlerle de görüşme yapılır.'), ('Görüşmeler okul saatleriyle çakışır mı?', 'Randevular pazar dahil her gün 09:00–22:00 arasında planlanabildiği için okul çıkışı ve hafta sonu saatleri tercih edilebilir.'), ("Konutkent'ten randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz. Kısa bir telefon görüşmesiyle uygun günü birlikte belirleriz; aramanız sizi randevuya bağlamaz.")]})

# ---------------------------------------------------------------- 28 Ara 2026 (akşam): son girişler — ergen, pedagog (bilgilendirme), Bağlıca
def _wa_link(msg):
    from urllib.parse import quote
    return 'https://wa.me/905524187973?text=' + quote(msg, safe='')

def _kutu(soru, maddeler, alan, wa_msg):
    lis = ''.join('<li>%s</li>' % m for m in maddeler)
    return ('<div class="rn-answer" style="margin:6px 0 22px;padding:16px 18px;border-radius:14px;background:#F2F7F4;border:1px solid #D6E6DC">'
            '<p style="margin:0 0 6px;font-weight:700">Kısa cevap: %s</p><ul style="margin:0;padding-left:20px;line-height:1.7">%s</ul>'
            '<p style="margin:10px 0 8px">İlk adım kısa bir telefon görüşmesi; aramanız sizi randevuya bağlamaz, uygun günü birlikte belirleyelim.</p>'
            '<div class="btn-row" data-cta-area="%s"><a class="btn btn-call" href="tel:+905524187973">📞 Hemen arayın · 0552 418 79 73</a>'
            '<a class="btn btn-wa" href="%s" target="_blank" rel="noopener">WhatsApp\'tan yazın</a></div></div>\n') % (soru, lis, alan, _wa_link(wa_msg))

def _sayfa(path, kw, h1, title, desc, lead, kutu, govde, faqs):
    body = (kutu + govde).replace('%', '%%').replace('%%(cta)s', '%(cta)s')
    LANDINGS.append({'mod': '2026-12-28', 'path': path, 'kw': kw, 'h1': h1, 'title': title, 'desc': desc, 'lead': lead, 'body': body, 'faqs': faqs})

# ---- Çayyolu ergen terapisti
_sayfa('/cayyolu-ergen-terapisti/', 'Çayyolu ergen terapisti', 'Çayyolu Ergen Terapisti',
       'Çayyolu Ergen Terapisti | Ergen Danışmanlığı – RN Psikoloji',
       "Çayyolu'nda ergen terapisti: okul isteksizliği, sınav kaygısı, ekran, arkadaşlık ve aile çatışması; mahremiyete saygılı görüşme. Randevu: 0552 418 79 73",
       "Ergenlik, gencin ve ailenin yeniden tanıştığı bir dönem. Yaşamkent ofisimizde ergen görüşmelerinin nasıl başladığını ve mahremiyetin nasıl korunduğunu anlattık.",
       _kutu('Çayyolu\'nda ergen çocuğum için terapi nasıl başlar?',
             ['Önce ebeveynlerle kısa bir ön görüşme yapılır; gencin ne kadar istekli olduğu, okul ve ev düzeni konuşulur.',
              'Ardından gençle kendi görüşmesi planlanır; konuşulanların gizliliği ve hangi durumlarda aileyle paylaşım yapılacağı en başta açıkça anlatılır.',
              'Görüşmeler Yaşamkent ofisimizde (Konutkent, Dumlupınar Blv. No:399) pazar dahil her gün 09:00–22:00 arasında; binada ücretsiz otopark var.'],
             'semt_kutu_cayyolu_ergen', 'Merhaba, Çayyolu\'nda ergen çocuğum için görüşme hakkında bilgi almak istiyorum.'),
       """<h2>Ergenlik döneminde aileler en çok neyle başvuruyor?</h2>
<p>Çayyolu, Ümitköy ve Yaşamkent'ten gelen ailelerin anlattıkları birbirine benziyor: "Odasından çıkmıyor", "Sorduğumuz her soruya tek kelimeyle cevap veriyor", "Ders çalışmıyor ama telefonu elinden düşmüyor", "Sınav yaklaştıkça uyuyamıyor". Bu cümlelerin bir kısmı ergenliğin olağan parçasıdır; bir kısmı ise gencin tek başına taşıyamadığı bir yükün işaretidir. Aradaki farkı görmek her zaman kolay değildir; ebeveynin kaygısı da bu belirsizlikten beslenir.</p>
<ul class="topic-grid">
<li><b>Okul isteksizliği:</b> sabah kalkamama, devamsızlık, okul değişikliği sonrası uyum</li>
<li><b>Sınav kaygısı:</b> LGS ve YKS dönemi baskısı, deneme sonuçlarına aşırı tepki</li>
<li><b>Arkadaşlık:</b> dışlanma, akran zorbalığı, yakın arkadaş kaybı</li>
<li><b>Ekran ve internet:</b> oyun ve sosyal medya süresi, uyku düzeninin bozulması</li>
<li><b>Aile çatışması:</b> sınırlar, harçlık, dışarı çıkma saatleri, kardeş gerilimi</li>
<li><b>Duygular:</b> içe kapanma, öfke patlamaları, kendini değersiz hissetme</li>
</ul>
<h2>Ergenle terapi, çocukla terapiden nasıl ayrılır?</h2>
<p>Küçük çocuklarla yapılan çalışmada oyun ön plandadır ve ebeveyn sürecin merkezindedir. Ergenlik çağında ise gencin kendi sesi öne çıkar. On üç yaşından sonra pek çok genç, görüşme odasında konuşulanların anne babasına aktarılıp aktarılmayacağını ilk seansta sorar; bu soru çok yerindedir. Bu nedenle ergen görüşmelerinde ilk iş, gizlilik çerçevesini gençle ve aileyle birlikte netleştirmektir: Gencin anlattıkları kendisinde kalır; yalnızca gencin ya da bir başkasının güvenliğini tehdit eden bir durum olduğunda aile bilgilendirilir ve bu da gençle konuşularak yapılır.</p>
<p>Çocuklar için hazırladığımız <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> sayfası okul öncesi ve ilkokul çağına odaklanır; bu sayfa ise 12–18 yaş arasındaki gençler ve aileleri içindir.</p>
%(cta)s
<h2>Ebeveyn ön görüşmesi neden önemli?</h2>
<p>Ergen terapisi çoğu zaman bir ebeveyn telefonuyla başlar ve ilk görüşme de genellikle gençsiz yapılır. Bu görüşmede durumun ne zamandır sürdüğü, okulun ve evin nasıl etkilendiği, gencin terapiye bakışı ve ailenin beklentisi konuşulur. Ebeveynin kendi kaygısını rahatça anlatabileceği bir alan olması, sonraki süreçte gence daha sakin yaklaşabilmesini sağlar.</p>
<p>Genç görüşmeye gelmek istemiyorsa bu da konuşulabilir bir konudur. Zorla getirilen bir gençle güven kurmak zordur; bu nedenle önce gencin itirazlarını ciddiye alan bir dil bulmaya çalışırız. Bu konuda <a href="/ergen-psikologa-gitmek-istemiyor/">ergen psikoloğa gitmek istemiyorsa</a> yazımızda ailelere yönelik öneriler var.</p>
<h2>Görüşmeleri kim yürütüyor?</h2>
<p>Yaşamkent ofisimizde ergenlerle görüşmeleri uzmanlarımızdan <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> yürütür; çalışma alanları arasında ergenlerde okul, sınav kaygısı, özgüven ve aile içi iletişim yer alır. Ailenin birlikte çalışması gerektiğinde aile görüşmeleri de planlanır; bu konuda <a href="/cayyolu-aile-terapisi/">Çayyolu aile terapisi</a> sayfamıza bakabilirsiniz. Hangi uzmanla ve hangi düzende başlamanın uygun olacağını ilk telefon görüşmesinde birlikte değerlendiririz.</p>
<h2>Süreç nasıl ilerler?</h2>
<p><b>1. Telefon ve ön görüşme:</b> Selda Hanım konuyu kısaca dinler, uygun bir gün ve saat önerir. İlk görüşme ebeveynlerle yapılır.</p>
<p><b>2. Gençle tanışma:</b> Genç kendi görüşmesine gelir. Bu görüşmede sorun anlatmak zorunlu değildir; tanışmak, odayı ve uzmanı görmek de bir başlangıçtır.</p>
<p><b>3. Ortak hedefler:</b> Gencin kendi istediği değişiklikler ile ailenin beklentileri yan yana konur. Hedefler gerçekçi ve küçük tutulur: "her şey düzelsin" yerine "sabahları kavga etmeden evden çıkabilelim" gibi.</p>
<p><b>4. Düzenli ebeveyn bilgilendirmesi:</b> Gencin mahremiyeti korunarak belirli aralıklarla ebeveyn görüşmesi yapılır; evde neyin değiştiğine birlikte bakılır.</p>
<h2>Uzmandan gözlem: "Telefon" çoğu zaman asıl konu değildir</h2>
<p>Ergenlerle çalışırken sık karşılaşılan bir durum, ailenin şikâyetinin ekran süresi olması ama görüşmelerde başka bir şeyin ortaya çıkmasıdır: arkadaş grubunda yaşanan bir kırgınlık, okulda konuşulamayan bir utanç ya da sınav sonuçlarıyla gelen değersizlik hissi. Telefon bazen bu duygulardan kaçmanın en kolay yoludur. Ekran kurallarını konuşmak elbette önemlidir; ama yalnızca kural koymak, altta yatan duygu fark edilmediğinde çoğu zaman yeni bir çatışmaya dönüşür. Genç anlaşıldığını hissettiğinde sınırları kabul etmesi de kolaylaşır.</p>
<h2>Ebeveynler için kısa notlar</h2>
<ul>
<li>Görüşmeyi bir ceza ya da "sorunlu olduğun için" yapılan bir şey gibi sunmayın; "seni zorlayan şeyleri ailen dışında biriyle konuşabileceğin bir yer" gibi anlatın.</li>
<li>Gençten görüşme sonrası ne konuşulduğunu anlatmasını beklemeyin; anlatmak isterse dinleyin.</li>
<li>Okuldaki değişiklikleri (not düşüşü, devamsızlık, öğretmen geri bildirimi) kısaca not alın; ön görüşmede işe yarar.</li>
<li>Kendinizi tükenmiş hissediyorsanız bunu da söyleyin; ebeveynin desteklenmesi sürecin parçasıdır.</li>
</ul>
<h2>Online görüşme ergenler için uygun mu?</h2>
<p>Ergenlik çağındaki gençlerle bazı görüşmeler online yürütülebilir; özellikle sınav dönemlerinde ya da yoğun haftalarda bu esneklik işe yarar. Bununla birlikte ilk görüşmelerin yüz yüze yapılması güven ilişkisinin kurulmasını kolaylaştırır. Ayrıntılar için <a href="/online-terapi/">online terapi</a> sayfamıza bakabilirsiniz.</p>
<h2>Ne zaman beklememeli?</h2>
<p>Genç kendine zarar verdiğinden, intiharla ilgili konuştuğundan ya da yazdığından endişe ediyorsanız bunu ertelemeyin; acil bir durumda hemen 112'yi arayın. Uyku ve yemek düzeninin haftalardır belirgin biçimde bozulması, okula tamamen gidememe ya da arkadaşlardan bütünüyle çekilme de bir uzmanla konuşmak için yeterli nedenlerdir.</p>
<p>Ücretleri belirleyen etkenler için <a href="/cayyolu-psikolog-fiyatlari/">Çayyolu psikolog fiyatları</a> sayfamıza, randevu için <a href="/iletisim/">iletişim</a> sayfamıza bakabilirsiniz.</p>
<h2>Okul ve dershane temposunda görüşme planı</h2>
<p>Lise ve ortaokul öğrencilerinin haftası çoğu zaman okul, kurs, ödev ve deneme sınavları arasında sıkışır. Bu yoğunlukta haftalık bir görüşme "bir yük daha" gibi algılanabilir. Bu nedenle görüşme saatini gencin kendisiyle birlikte belirlemeye özen gösteriyoruz: okul çıkışı, hafta sonu sabahı ya da sınav haftalarında online bir görüşme gibi. Genç, saatin kendisine sorulduğunu gördüğünde sürece katılımı da artar. Sınav dönemlerinde görüşmeler kısa aralarla sürdürülebilir; amaç gencin ritmini bozmak değil, o ritmi taşıyabilmesine yardım etmektir.</p>
<h2>Evde işe yarayan küçük adımlar</h2>
<ul>
<li>Konuşmak için doğru anı kollayın: arabada, yemek hazırlarken ya da yürürken yapılan sohbetler, karşılıklı oturup "konuşalım" demekten çoğu zaman daha kolay açılır.</li>
<li>Çözüm önermeden önce dinleyin: "Bunu yaşamak zor olmalı" gibi bir cümle, öğütten daha çok kapı açar.</li>
<li>Ekran kurallarını birlikte belirleyin ve sizin için de geçerli olsun; tek taraflı yasaklar çoğu zaman gizlemeye yol açar.</li>
<li>Gencin iyi giden yanlarını da konuşun; her sohbet bir sorun üzerine kurulduğunda genç konuşmaktan kaçınmaya başlar.</li>
</ul>
<h2>Kaynaklar</h2>
<ul>
<li><a href="https://www.who.int/news-room/fact-sheets/detail/adolescent-mental-health" target="_blank" rel="noopener">Dünya Sağlık Örgütü (WHO). Adolescent mental health — bilgi notu</a></li>
<li><a href="https://www.aacap.org/AACAP/Families_and_Youth/Facts_for_Families/Layout/FFF_Guide-01.aspx" target="_blank" rel="noopener">American Academy of Child and Adolescent Psychiatry (AACAP). Facts for Families</a></li>
</ul>
""",
       [('Ergen çocuğum terapiye gelmek istemiyor, ne yapmalıyım?', 'İlk görüşmeyi gençsiz, ebeveynlerle yapabiliriz. Bu görüşmede gencin itirazlarını nasıl konuşabileceğinizi birlikte planlarız; gencin kendi görüşmesi, hazır olduğunda başlar.'),
        ('Görüşmede konuşulanlar bize anlatılır mı?', 'Gencin anlattıkları kendisinde kalır. Yalnızca gencin ya da bir başkasının güvenliğini tehdit eden bir durum olduğunda aile bilgilendirilir; bu da gençle konuşularak yapılır. Ebeveynlerle düzenli bilgilendirme görüşmeleri ayrıca planlanır.'),
        ('Ergen görüşmelerini kim yürütüyor?', 'Yaşamkent ofisimizde ergen görüşmelerini Psikolog Elif Erdoğan yürütür. Aile görüşmesi gerektiğinde bu da ayrıca planlanır.'),
        ('Sınav döneminde görüşmeler zaman kaybı olmaz mı?', 'Görüşmeler pazar dahil her gün 09:00–22:00 arasında planlanabildiği için okul ve dershane saatleriyle çakışmadan ayarlanabilir. Sınav kaygısıyla çalışmak çoğu zaman çalışma verimini de olumlu etkiler.'),
        ('Hangi yaş aralığıyla çalışıyorsunuz?', 'Bu sayfa 12–18 yaş arasındaki gençler içindir. Daha küçük çocuklar için Çayyolu çocuk psikoloğu sayfamıza bakabilirsiniz.'),
        ('Randevu almak için ne yapmalıyım?', "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz. Kısa bir telefon görüşmesiyle uygun günü birlikte belirleriz; aramanız sizi randevuya bağlamaz.")])

# ---- Çayyolu pedagog mu çocuk psikoloğu mu (bilgilendirme)
_sayfa('/cayyolu-pedagog/', 'Çayyolu pedagog', "Çayyolu'nda Pedagog mu, Çocuk Psikoloğu mu?",
       'Çayyolu Pedagog mu Çocuk Psikoloğu mu? | RN Psikoloji',
       "Çayyolu'nda pedagog mu çocuk psikoloğu mu arıyorsunuz? Farkları, hangi durumda kime başvurulur ve RN Psikoloji'de kim görüşür. Randevu: 0552 418 79 73",
       "Pedagog ile çocuk psikoloğu arasındaki farkı ve hangi durumda kime başvurulacağını Çayyolu'ndaki aileler için kısaca anlattık.",
       _kutu('Çayyolu\'nda pedagog mu, çocuk psikoloğu mu aramalıyım?',
             ['RN Psikoloji\'de pedagog unvanıyla hizmet vermiyoruz; çocuk ve ergen görüşmelerini psikologlarımız yürütür.',
              'Çocuğunuzun duyguları, davranışları, korkuları, öfkesi ya da uyum sorunları için başvurulacak uzman çocuk ve ergenlerle çalışan bir psikologdur.',
              'Ders çalışma yöntemi, okul seçimi ya da öğrenme planı gibi eğitim odaklı konularda öğretmen, okul rehber öğretmeni veya eğitim uzmanları da yol gösterebilir.'],
             'semt_kutu_cayyolu_pedagog', 'Merhaba, Çayyolu\'nda çocuğum için psikolog görüşmesi hakkında bilgi almak istiyorum.'),
       """<p>Açıkça belirtelim: <b>RN Psikoloji'de pedagog unvanıyla hizmet vermiyoruz; çocuk ve ergen görüşmelerini psikologlarımız yürütür.</b> Bu sayfayı, aynı soruyu bize telefonda sıkça soran ailelere net bir cevap vermek için hazırladık.</p>
<h2>"Pedagog" kelimesi neyi anlatıyor?</h2>
<p>Pedagoji, çocukların nasıl öğrendiğini ve eğitimin nasıl planlanacağını inceleyen bir alandır. Günlük dilde "pedagog" kelimesi çoğu zaman çocuklarla ilgilenen her uzman için kullanılıyor; oysa kelimenin kökü eğitim ve öğretimle ilgilidir. Türkiye'de "pedagog" adıyla tanımlanmış yaygın bir lisans programı ya da tek bir meslek unvanı bulunmadığı için bu kelimeyi kullanan kişilerin eğitim geçmişi birbirinden çok farklı olabilir. Bu yüzden bir uzmana başvurmadan önce hangi bölümden mezun olduğunu ve çocuklarla hangi alanda çalıştığını sormak en sağlıklı yoldur.</p>
<h2>Çocuk psikoloğu ne yapar?</h2>
<p>Çocuklarla çalışan bir psikolog; duygular, davranışlar, ilişkiler ve gelişim üzerine çalışır. Korkular, kaygı, öfke patlamaları, uyku düzeni, kardeş kıskançlığı, okula uyum, ayrılık kaygısı ve aile içindeki değişikliklerin çocuğa etkisi bu çalışmanın tipik konularıdır. Küçük yaşlarda görüşmelerde oyun önemli bir araçtır; ebeveyn görüşmeleri de sürecin ayrılmaz bir parçasıdır. Tanı ve ilaç gerektirebilecek durumlarda çocuk ve ergen psikiyatristine yönlendirme yapılır.</p>
<h2>Kısaca fark: hangi konuda kime?</h2>
<ul class="topic-grid">
<li><b>Duygu ve davranış:</b> korku, kaygı, öfke, içe kapanma → çocuk ve ergenlerle çalışan psikolog</li>
<li><b>Aile içi değişiklikler:</b> yeni kardeş, taşınma, ayrılık → psikolog ve ebeveyn görüşmeleri</li>
<li><b>Okula uyum ve okul isteksizliği:</b> önce psikolog; gerekirse okulla iş birliği</li>
<li><b>Ders çalışma alışkanlığı ve öğrenme planı:</b> öğretmen ve okul rehberlik servisi; duygusal bir zorlanma eşlik ediyorsa psikolog</li>
<li><b>Tanı ve ilaç değerlendirmesi:</b> çocuk ve ergen psikiyatristi</li>
</ul>
%(cta)s
<h2>RN Psikoloji Çayyolu'nda çocuk ve ergen görüşmeleri</h2>
<p>Yaşamkent ofisimizde çocuk ve ergenlerle görüşmeleri psikologlarımız yürütür. <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> ergenlerle görüşmeler yapar ve çocuklarla oyun terapisi yaklaşımıyla çalışır; kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog ve Aile Danışmanı Rojin Nazik</a> yetişkin, çift ve aile görüşmeleri yürütür. Ekibimizin tamamını <a href="/uzmanlarimiz/">uzmanlarımız</a> sayfasında görebilirsiniz.</p>
<p>Çocukla çalışma çoğunlukla ebeveyn görüşmesiyle başlar: çocuğunuzun gelişim öyküsü, sizi kaygılandıran durumun ne zaman başladığı ve evde neler gözlemlediğiniz konuşulur. Ardından çocuğunuzla yaşına uygun bir biçimde tanışılır. Ayrıntılı bilgi için <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> sayfamıza, küçük çocuklarda oyunun nasıl kullanıldığı için <a href="/oyun-terapisi-ankara/">oyun terapisi</a> sayfamıza bakabilirsiniz.</p>
<h2>Uzmandan gözlem: Asıl soru unvan değil, ihtiyaç</h2>
<p>Telefonda "pedagog arıyorum" diyen ailelerle konuştuğumuzda çoğu zaman ihtiyacın bir unvandan çok bir dertle ilgili olduğunu görüyoruz: çocuk okula gitmek istemiyor, geceleri ağlayarak uyanıyor ya da kardeşi doğduktan sonra öfkesi artmış. Bu noktada en işe yarayan şey, durumu birkaç cümleyle anlatmak ve bunun hangi uzmanın alanına girdiğini birlikte netleştirmek. Bazen kısa bir ebeveyn görüşmesi bile, ailenin nereden başlayacağını görmesi için yeterli oluyor.</p>
<h2>Başvurmadan önce sorabileceğiniz sorular</h2>
<ul>
<li>Uzman hangi bölümden mezun, çocuklarla hangi alanda çalışıyor?</li>
<li>İlk görüşme çocukla mı, yalnızca ebeveynlerle mi yapılıyor?</li>
<li>Ebeveynler sürece nasıl dahil ediliyor, ne sıklıkla bilgilendirme yapılıyor?</li>
<li>Gerektiğinde psikiyatriste ya da okula yönlendirme nasıl yapılıyor?</li>
</ul>
<p>Bu soruları bize de sorabilirsiniz; telefonda kısa bir görüşmeyle durumunuza hangi uzmanın uygun olduğunu birlikte değerlendiririz. Ücretleri belirleyen etkenler için <a href="/cayyolu-psikolog-fiyatlari/">Çayyolu psikolog fiyatları</a> sayfamıza bakabilirsiniz.</p>
<h2>Okul rehberlik servisi ile psikolog arasındaki fark</h2>
<p>Okullardaki rehberlik servisi, öğrencilerin okul içindeki uyumunu, ders ve meslek yönelimlerini ve okul ortamındaki sorunları takip eder; pek çok aile için ilk ve çok değerli bir başvuru noktasıdır. Rehber öğretmen sınıf içindeki gözlemleri, arkadaş ilişkilerini ve okul düzenini yakından bilen kişidir. Okul dışında çocukla ve aileyle düzenli, uzun soluklu bir çalışma gerektiğinde ise çocuk ve ergenlerle çalışan bir psikologla görüşmek gündeme gelir. İkisi birbirinin alternatifi değil, tamamlayıcısıdır: Ailenin onayıyla psikolog ile okul arasında bilgi alışverişi yapılması, çocuğun hem evde hem okulda desteklenmesini kolaylaştırır.</p>
<h2>Çocuğunuza görüşmeyi nasıl anlatabilirsiniz?</h2>
<p>Çocuklar psikologla görüşmeyi çoğu zaman merakla karşılar; kaygıyı daha çok yetişkinlerin tonundan alırlar. Görüşmeyi bir ceza ya da "sorunlu olduğu için" gidilen bir yer gibi değil, "duygular hakkında konuşmayı ve oynamayı bilen biriyle tanışacağız" diye anlatmak yeterlidir. Okul çağındaki çocuklara görüşmenin ne kadar süreceğini ve sizin de yakında olacağınızı söylemek güven verir. İlk görüşmeyi ebeveynlerle yaptığımız için, çocuğunuzu nasıl hazırlayacağınızı o görüşmede birlikte de konuşabiliriz.</p>
<p>Son olarak: Hangi unvanla arama yaptığınız değil, çocuğunuzun neye ihtiyaç duyduğu önemlidir. Durumu kısaca anlattığınızda, size doğru kişiye ulaşmanız için yol göstermeye çalışırız; bu uzman bizim ekibimizde değilse bunu da açıkça söyleriz.</p>
<h2>Kaynaklar</h2>
<ul>
<li><a href="https://www.apa.org/topics/children" target="_blank" rel="noopener">American Psychological Association (APA). Children, youth and families — psikologların çocuklarla çalışması</a></li>
<li><a href="https://www.aacap.org/AACAP/Families_and_Youth/Facts_for_Families/Layout/FFF_Guide-01.aspx" target="_blank" rel="noopener">American Academy of Child and Adolescent Psychiatry (AACAP). Facts for Families</a></li>
</ul>
""",
       [('RN Psikoloji\'de pedagog var mı?', 'Hayır. RN Psikoloji\'de pedagog unvanıyla hizmet vermiyoruz; çocuk ve ergen görüşmelerini psikologlarımız yürütür.'),
        ('Çocuğum için pedagoga mı, psikoloğa mı gitmeliyim?', 'Duygu, davranış, korku, öfke ya da uyum sorunlarında çocuk ve ergenlerle çalışan bir psikolog uygun başlangıçtır. Ders çalışma yöntemi gibi eğitim odaklı konularda öğretmen ve okul rehberlik servisi de yol gösterebilir.'),
        ('Çocuk görüşmelerinde ilk görüşme nasıl olur?', 'İlk görüşme genellikle yalnızca ebeveynlerle yapılır. Çocuğunuzla tanışma bu görüşmeden sonra yaşına uygun biçimde planlanır.'),
        ('Psikolog tanı koyar mı, ilaç yazar mı?', 'Hayır. Tanı ve ilaç değerlendirmesi gerektiren durumlarda çocuk ve ergen psikiyatristine yönlendirme yapılır.'),
        ('Randevu almak için ne yapmalıyım?', "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz. Kısa bir telefon görüşmesiyle uygun günü birlikte belirleriz; aramanız sizi randevuya bağlamaz.")])

# ---- Bağlıca psikolog
_sayfa('/baglica-psikolog/', 'Bağlıca psikolog', 'Bağlıca Psikolog',
       "Bağlıca Psikolog | Yaşamkent'teki Ofisimiz – RN Psikoloji",
       "Bağlıca'dan gelen yetişkin, çift, çocuk ve ergenler için Yaşamkent ofisimizde yüz yüze ya da online görüşme; ücretsiz otopark. Randevu: 0552 418 79 73",
       "Bağlıca'da yaşayan aileler, yetişkinler ve gençler için görüşmelerimizi Yaşamkent'teki ofisimizde ve online olarak yürütüyoruz. Bu sayfada nasıl başlayabileceğinizi ve hangi seçeneklerin size uygun olabileceğini anlattık.",
       _kutu('Bağlıca\'dan psikolog görüşmesi nasıl başlar?',
             ['Bağlıca\'ya en yakın ofisimiz Yaşamkent\'tedir: Konutkent, Dumlupınar Bulvarı No:399 Kat:28; binada ücretsiz otopark vardır.',
              'Gelmenin zor olduğu haftalarda görüşmeler online da yapılabilir; yetişkin ve çift görüşmelerinin bir kısmı tamamen online yürütülebilir.',
              'Randevular pazar dahil her gün 09:00–22:00 arasında, iş çıkışı ve hafta sonu saatlerinde de planlanabilir.'],
             'semt_kutu_baglica', "Merhaba, Bağlıca'dan yazıyorum, randevu bilgisi almak istiyorum."),
       """<h2>Bağlıca'dan kimler başvuruyor?</h2>
<p>Bağlıca, Etimesgut'a bağlı, son yıllarda yeni sitelerle hızla büyüyen bir semt. Danışanlarımızın anlattıkları da bu büyümeyle ilişkili: yeni bir eve ve çevreye uyum, şehrin öbür ucundaki işe gidip gelmenin yorgunluğu, küçük çocuklu ailelerde ebeveynlerin kendine zaman ayıramaması ve okul değişikliğiyle zorlanan çocuklar. Bağlıca'dan gelen danışanlarımızın başvurdukları konular kabaca şöyle:</p>
<ul class="topic-grid">
<li><b>Yetişkinler:</b> kaygı, stres, tükenmişlik, uyku sorunları, özgüven</li>
<li><b>Çiftler:</b> iletişim sorunları, tekrarlayan tartışmalar, ebeveynlik sonrası ilişki</li>
<li><b>Çocuklar:</b> okula uyum, korkular, öfke, kardeş kıskançlığı</li>
<li><b>Ergenler:</b> sınav kaygısı, ekran süresi, arkadaşlık ve aile çatışması</li>
<li><b>Aileler:</b> taşınma ve yeni düzene uyum, ebeveynler arası farklı yaklaşımlar</li>
</ul>
<h2>Yaşamkent ofisimize ulaşım</h2>
<div class="route-box"><ul>
<li>Adres: Konutkent, Dumlupınar Bulvarı No:399 Kat:28 D:121, 06810 Çankaya/Ankara.</li>
<li>Binada ücretsiz otopark bulunur; araçla gelen danışanlarımız park yeri aramak zorunda kalmaz.</li>
<li>Toplu taşıma ve araçla en güncel yol için aşağıdaki Google Haritalar yol tarifini kullanabilirsiniz; süre trafik saatine göre değişir.</li>
</ul></div>
<p>Bağlıca'dan ofise geliş süresi saatine ve trafiğe göre değiştiği için burada dakika vermiyoruz. Haftalık görüşmeleri sürdürmek zor geldiğinde online görüşme iyi bir tamamlayıcıdır; ilk görüşmeyi yüz yüze yapıp sonrakileri dönüşümlü ya da online sürdüren danışanlarımız var.</p>
%(cta)s
<h2>Online seçenek: Bağlıca'dan evden görüşme</h2>
<p>Yetişkin bireysel görüşmeleri ve çift görüşmelerinin önemli bir kısmı online olarak da yürütülebilir. Görüntülü görüşme için sessiz ve kimsenin sizi duymayacağı bir oda, iyi bir internet bağlantısı ve kulaklık yeterlidir. Küçük çocuklarla yapılan çalışmalarda ise oyun malzemeleri sürecin parçası olduğu için yüz yüze görüşme genellikle daha verimlidir; ebeveyn görüşmeleri online yapılabilir. Ayrıntılar için <a href="/online-terapi/">online terapi</a> sayfamıza bakabilirsiniz.</p>
<h2>Hangi hizmet size uygun?</h2>
<ul>
<li>Çocuğunuz için: <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> ve küçük yaşlar için <a href="/oyun-terapisi-ankara/">oyun terapisi</a></li>
<li>Ergen için: <a href="/cayyolu-ergen-terapisti/">Çayyolu ergen terapisti</a></li>
<li>Eşinizle birlikte: <a href="/cayyolu-cift-terapisi/">Çayyolu çift terapisi</a></li>
<li>Aile olarak: <a href="/cayyolu-aile-terapisi/">Çayyolu aile terapisi</a></li>
</ul>
<p>Batı yakasında Bağlıca'ya komşu semtlerden gelen danışanlar için <a href="/eryaman-psikolog/">Eryaman ve Etimesgut psikolog</a> ile <a href="/yasamkent-psikolog/">Yaşamkent psikolog</a> sayfalarımız da var.</p>
<h2>Süreç nasıl başlar?</h2>
<p><b>1. Telefon:</b> 0552 418 79 73'ü aradığınızda telefonu Selda Hanım açar; konunuzu kısaca dinler, uygun uzmanı ve saati birlikte belirlersiniz.</p>
<p><b>2. İlk görüşme:</b> Başvuru nedeniniz, beklentileriniz ve görüşmelerin nasıl ilerleyeceği konuşulur. Çocuklar için ilk görüşme ebeveynlerle yapılır.</p>
<p><b>3. Plan:</b> Görüşme sıklığı ve biçimi (yüz yüze, online ya da dönüşümlü) birlikte kararlaştırılır.</p>
<h2>Uzmandan gözlem: Uzak görünen yol, düzenli görüşmeyle kısalır</h2>
<p>Yeni gelişen semtlerde yaşayan danışanların sık söylediği bir şey var: "Destek almayı çok düşündüm ama gelip gitmek gözümde büyüdü." Bu kaygı çok anlaşılır; özellikle küçük çocuklu ailelerde haftada bir saat bile zor bulunur. Deneyimimiz, görüşme saatini gün içinde zaten yapılan bir rutine (iş çıkışı, okul servisi sonrası) bağlamanın ve gerektiğinde online görüşmeyle esneklik sağlamanın, sürecin yarıda kalmasını belirgin biçimde azalttığı yönünde. Önemli olan mükemmel düzen değil, sürdürülebilir bir düzen.</p>
<h2>Ne zaman destek almalı?</h2>
<p>Zorlandığınız durum birkaç haftadır sürüyorsa, işinizi, uykunuzu, ilişkilerinizi ya da çocuğunuzun okulunu etkiliyorsa bir uzmanla konuşmak için uygun bir zamandır. Kendinize ya da bir başkasına zarar verme düşüncesi gibi acil bir durumda beklemeden 112'yi arayın.</p>
<p>Ücretleri belirleyen etkenler için <a href="/cayyolu-psikolog-fiyatlari/">Çayyolu psikolog fiyatları</a> sayfamıza, randevu için <a href="/iletisim/">iletişim</a> sayfamıza bakabilirsiniz.</p>
<h2>Yeni taşınan aileler: uyum dönemi</h2>
<p>Bağlıca'ya son yıllarda taşınan pek çok aile için yeni ev, yeni okul ve yeni bir çevre aynı anda gelir. Yetişkinler işe gidip gelme düzenine alışmaya çalışırken çocuklar eski arkadaşlarını özleyebilir, okul değişikliği sonrası içe kapanabilir ya da öfkeyle tepki verebilir. Bu dönemde ailenin her bireyinin farklı hızda uyum sağlaması çok doğaldır. Görüşmelerde değişimin her bir aile üyesini nasıl etkilediğine bakar, evde uyumu kolaylaştıracak küçük düzenlemeler üzerinde birlikte çalışırız.</p>
<h2>Çalışan yetişkinler için akşam ve hafta sonu saatleri</h2>
<p>Bağlıca'dan şehrin farklı noktalarına işe gidenler için gün içinde görüşmeye zaman ayırmak zor olabilir. Randevular pazar dahil her gün 09:00–22:00 arasında planlandığı için iş çıkışı akşam saatleri ve hafta sonları sık tercih ediliyor. Yorucu bir iş gününün ardından yola çıkmak istemediğiniz haftalarda görüşmeyi online yapabilirsiniz. Düzenli bir saat belirlemek, görüşmelerin gündelik hayatın bir parçası hâline gelmesini kolaylaştırır.</p>
<h2>Çiftler için: ebeveynlikle değişen ilişki</h2>
<p>Bağlıca'dan gelen çiftlerin önemli bir kısmı küçük çocuklu aileler. Çocuk doğduktan sonra eşler çoğu zaman birbirini yalnızca "işleri bölüşen iki kişi" olarak görmeye başlar; konuşmalar okul servisi, alışveriş ve faturalar etrafında döner, ikisinin de ihtiyaç duyduğu yakınlık geri plana düşer. Bu durum bir başarısızlık değil, yoğun bir dönemin doğal sonucudur. Çift görüşmelerinde tartışmaların altındaki ihtiyaçları görmeye, birbirinize yeniden zaman ayırmanın yollarını bulmaya ve ebeveynlik kararlarında ortak bir dil kurmaya çalışırız. Ayrıntılar için <a href="/cayyolu-cift-terapisi/">Çayyolu çift terapisi</a> sayfamıza bakabilirsiniz.</p>
<h2>Kaynaklar</h2>
<ul>
<li><a href="https://www.apa.org/topics/psychotherapy/understanding" target="_blank" rel="noopener">American Psychological Association (APA). Understanding psychotherapy and how it works</a></li>
<li><a href="https://www.who.int/news-room/fact-sheets/detail/mental-health-strengthening-our-response" target="_blank" rel="noopener">Dünya Sağlık Örgütü (WHO). Mental health: strengthening our response — bilgi notu</a></li>
</ul>
""",
       [("Bağlıca'ya en yakın ofisiniz hangisi?", "Bağlıca'ya en yakın ofisimiz Yaşamkent'tedir: Konutkent, Dumlupınar Bulvarı No:399 Kat:28. Binada ücretsiz otopark vardır."),
        ("Bağlıca'dan online görüşme yapabilir miyim?", 'Evet. Yetişkin bireysel ve çift görüşmelerinin önemli bir kısmı online yapılabilir. Küçük çocuklarla çalışmada yüz yüze görüşme genellikle daha verimlidir; ebeveyn görüşmeleri online olabilir.'),
        ('Çocuğum ve kendim için ayrı ayrı görüşme alabilir miyim?', 'Evet. Çocuk, ergen, yetişkin ve çift görüşmeleri ayrı ayrı planlanabilir; hangi uzmanla başlamanın uygun olduğunu ilk telefon görüşmesinde birlikte değerlendiririz.'),
        ('Hafta sonu randevu var mı?', 'Evet. Görüşmeler pazar dahil her gün 09:00–22:00 arasında planlanabilir.'),
        ("Bağlıca'dan randevu almak için ne yapmalıyım?", "0552 418 79 73 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz. Kısa bir telefon görüşmesiyle uygun günü birlikte belirleriz; aramanız sizi randevuya bağlamaz.")])
