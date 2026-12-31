"""Sayfa güçlendirme: uzman onaylı ek bölümler mevcut sayfanın metninin sonuna eklenir (yeni adres açılmaz).
Biçim: EKLER = {'/adres/': {'tarih': 'YYYY-AA-GG', 'html': '<h2>…</h2><p>…</p>', 'sss': [('soru', 'cevap'), …]}}
'sss' isteğe bağlıdır; sorular sayfanın SSS listesine ve FAQPage verisine eklenir.
Hem semt/hizmet (landing.py) hem içerik (icerik.json, makaleler.py) sayfalarında çalışır; sayfanın
güncelleme tarihi 'tarih' olur."""
EKLER = {'/alacaatli-psikolog/': {'html': "<h2>Alacaatlı'da çocukların okul ve arkadaşlık uyumu</h2>\n"
                                  '<p>Okul çağındaki çocuklar için yeni bir okul, sınıf değişikliği ya da arkadaş grubundaki değişimler zorlayıcı olabilir. Okula gitmek istememe, sabahları karın '
                                  'ağrısı gibi bedensel yakınmalar, arkadaş edinmekte zorlanma ya da evde öfke patlamaları bu zorlanmanın işaretleri olabilir. Çocukla ilgili görüşmelerde önce '
                                  'ebeveynlerle bir ön görüşme yapılır, gerekirse okulla iş birliği de planlanır. Çocuğun duygularını anlamak, davranışı değiştirmeye çalışmaktan önce gelir.</p>\n'
                                  "<h2>Alacaatlı'da yaşayan aileler için</h2>\n"
                                  "<p>Alacaatlı'da yaşayan danışanlarımızın önemli bir kısmı aile yaşamıyla ilgili konularla başvuruyor. Evin düzenini sürdürmeye çalışan bir ebeveynin kendi "
                                  'ihtiyaçlarını uzun süre ertelemesi, eşlerin çocuk yetiştirme konusunda farklı düşünmesi, yeni bir eve ve çevreye uyum sağlamak bu konuların başında geliyor. Bu '
                                  'zorluklar konuşulmadığında zamanla yorgunluğa, kırgınlığa ve yalnızlık duygusuna dönüşebiliyor.</p>\n'
                                  '<h2>Ebeveynler aynı dili konuşamadığında</h2>\n'
                                  '<p>Anne ve babanın her konuda aynı düşünmemesi çok doğaldır. Sorun, farklılıkların konuşulamaması ve çocuğun bu iki farklı yaklaşım arasında kalmasıyla başlar. '
                                  'Ebeveyn görüşmelerinde amaç kimin haklı olduğunu bulmak değil, iki ebeveynin de kabul edebileceği ortak bir zemin oluşturmaktır. Bu çalışma, çocuğun evde daha '
                                  'tutarlı bir ortamda büyümesine katkı sağlar.</p>\n'
                                  '<ul>\n'
                                  '<li>Ev kuralları ve sınırlar konusunda ortak bir dil geliştirmek</li>\n'
                                  '<li>Çocuğun önünde tartışmamak ve anlaşmazlıkları baş başa konuşmak</li>\n'
                                  '<li>Her ebeveynin güçlü yanlarını fark etmek ve paylaşmak</li>\n'
                                  '</ul>\n'
                                  '<h2>Kendinize ayıracak zamanı planlamak</h2>\n'
                                  '<p>Aile sorumlulukları yoğunken kendinize bir saat ayırmak bile zor görünebilir. Görüşmeler Pazartesi – Pazar 09:00 – 22:00 arasında yapılır; çocukların okulda '
                                  'olduğu saatler ya da cumartesi randevuları sık tercih ediliyor. Ofisimizde ücretsiz otopark bulunur. Gelmenin zor olduğu haftalarda görüşmeyi online '
                                  'yapabilirsiniz.</p>\n'
                                  '<h2>Aile görüşmesi mi, bireysel görüşme mi?</h2>\n'
                                  '<p>Hangi görüşme biçiminin size uygun olduğuna ilk görüşmede birlikte karar verilir. Bazen bir ebeveynin kendi duygularını konuşabileceği bireysel görüşmeler, '
                                  'bazen eşlerin birlikte katıldığı görüşmeler, bazen de çocuğun da dahil olduğu aile görüşmeleri daha uygundur. Süreç ihtiyaçlarınıza göre zaman içinde '
                                  'değişebilir.</p>',
                          'sss': [('Eşimle çocuk yetiştirme konusunda anlaşamıyoruz, birlikte gelebilir miyiz?',
                                   'Evet. Ebeveyn olarak birlikte yapılan görüşmelerde ortak bir yaklaşım geliştirmek üzerine çalışılır.'),
                                  ('Çocuklar okuldayken gündüz randevu alabilir miyim?', 'Evet. Görüşmeler hafta içi gündüz saatlerinde de planlanabilir.'),
                                  ('Önce bireysel mi, aile görüşmesi mi başlamalıyım?', 'Bunu ilk görüşmede birlikte değerlendiririz; başvuru nedeninize göre size uygun görüşme biçimi önerilir.')],
                          'tarih': '2026-10-27'},
 '/beysukent-psikolog/': {'html': "<h2>Beysukent'te yalnızlık ve sosyal çevre</h2>\n"
                                  '<p>Yeni bir şehirde ya da yeni bir ortamda kendine ait bir çevre kurmak zaman alır. Bazı gençler kalabalık bir kampüste bile yalnız hissettiklerini, arkadaşlık '
                                  'ilişkilerinde kabul görmekte zorlandıklarını söylüyor. Bu duygu çoğu zaman utançla birlikte yaşandığı için kimseye anlatılmıyor. Görüşmelerde sosyal ilişkilerde '
                                  'sizi neyin zorladığını, kendinizi nasıl ifade ettiğinizi ve küçük adımlarla nasıl bağ kurabileceğinizi birlikte konuşuruz. Yalnızlık hissi bir eksiklik değil, '
                                  'bağlantı ihtiyacının işaretidir.</p>\n'
                                  "<h2>Beysukent'te yaşayan gençler ve aileleri</h2>\n"
                                  "<p>Beysukent'te üniversite öğrencileri, genç yetişkinler ve aileler bir arada yaşıyor. Genç danışanlarımız çoğu zaman akademik baskı, gelecek belirsizliği, "
                                  'yalnızlık ve ilişkilerde zorlanma gibi konularla başvuruyor. Aileler ise çocuklarının ergenlik dönemi, okul başarısı ve ev içindeki iletişim konusunda destek '
                                  'arıyor.</p>\n'
                                  '<h2>Ders programı ile görüşmeleri dengelemek</h2>\n'
                                  '<p>Öğrenciler için en büyük zorluklardan biri, değişken ders ve sınav programı içinde görüşmeleri düzenli sürdürmek. Bu yüzden görüşme saatini dönem başında '
                                  'birlikte planlamak, sınav haftalarında ise esnek davranmak işe yarar. Görüşmeler Pazartesi – Pazar 09:00 – 22:00 arasında yapılır; cumartesi saatleri '
                                  'öğrenciler için çoğu zaman uygun bir seçenektir.</p>\n'
                                  '<ul>\n'
                                  '<li><b>Dönem başında planlayın:</b> Ders programınızı bildiğinizde sabit bir görüşme saati seçmek kolaylaşır.</li>\n'
                                  '<li><b>Sınav dönemlerini önceden konuşun:</b> Yoğun haftalarda randevuyu birlikte yeniden düzenleyebiliriz.</li>\n'
                                  '<li><b>Tatillerde online devam edin:</b> Şehir dışında olduğunuz dönemlerde görüşmeler online sürebilir.</li>\n'
                                  '</ul>\n'
                                  '<h2>İlk kez kendi başına başvuran genç yetişkinler</h2>\n'
                                  '<p>Pek çok genç yetişkin, psikolojik destek almaya ilk kez kendi kararıyla başvuruyor. Bu adım bazen ailenin bilgisi olmadan atılıyor ve "Ailem öğrenir mi?" sorusu '
                                  'akla geliyor. Reşit danışanlarla yapılan görüşmeler gizlidir; ne paylaşacağınıza siz karar verirsiniz. Ailenizle ilgili konuları konuşmak, onların görüşmelere '
                                  'katılacağı anlamına gelmez.</p>\n'
                                  '<h2>Ergen çocuğu olan aileler için</h2>\n'
                                  '<p>Ergenlik, çocuğun kendine ait bir alan istediği ve aileden uzaklaşıyormuş gibi göründüğü bir dönemdir. Ebeveynler bu dönemde çoğu zaman nasıl yaklaşacaklarını '
                                  'bilemediklerini söylüyor. Ergen görüşmelerinde önce ebeveynle bir ön görüşme yapılır; ardından gençle görüşmeler planlanır ve gencin mahremiyeti ile ailenin '
                                  'bilgilendirilmesi arasındaki denge en baştan konuşulur.</p>',
                          'sss': [('Öğrenciyim, sınav haftalarında görüşmelere ara verebilir miyim?',
                                   'Evet. Yoğun dönemlerde randevuları birlikte yeniden planlayabilir ya da görüşmeyi online yapabilirsiniz.'),
                                  ('Ailemin bilgisi olmadan görüşmeye başlayabilir miyim?', 'Reşitseniz evet. Görüşmeleriniz gizlidir ve ailenizle neyi paylaşacağınıza siz karar verirsiniz.'),
                                  ('Ergen çocuğumla ilgili görüşmelerde neler bana aktarılır?',
                                   'Gencin mahremiyetine saygı gösterilir; ailenin bilmesi gereken genel bilgiler ve güvenlikle ilgili durumlar en baştan konuşulan çerçevede paylaşılır.')],
                          'tarih': '2026-10-27'},
 '/bilkent-psikolog/': {'html': "<h2>Bilkent'te mezuniyet ve gelecek kararları</h2>\n"
                                '<p>Son sınıfa yaklaşırken kariyer seçimi, yüksek lisans, yurt dışı ya da iş başvuruları gibi kararlar ağırlaşabilir. Herkesin bir planı varmış gibi görünürken kendi '
                                'yolunuzu belirleyememek kaygıyı artırabilir. Ailenin beklentileri ile kendi istekleriniz arasında kalmak da bu dönemin sık konuşulan konularındandır. Görüşmelerde '
                                'seçeneklerinizi, değerlerinizi ve karar vermenizi zorlaştıran duyguları birlikte ele alırız; doğru kararı sizin yerinize vermek değil, kendi kararınızı daha net '
                                'görebilmenize yardım etmek amaçlanır.</p>\n'
                                "<h2>Bilkent'te okuyan öğrenciler için destek</h2>\n"
                                "<p>Bilkent'te okuyan öğrenciler, yoğun bir akademik ortamda hem derslerle hem de sosyal hayatla aynı anda başa çıkmaya çalışıyor. Başka bir şehirden gelen öğrenciler "
                                'için aileden uzak olmak, yeni bir çevreye uyum sağlamak ve yalnızlık da bu yüke ekleniyor. Danışanlarımızla en sık konuştuğumuz konular arasında sınav kaygısı, '
                                'mükemmeliyetçilik, motivasyon kaybı, ilişkiler ve gelecek belirsizliği var.</p>\n'
                                '<h2>Kampüs desteği ve dışarıdan bir psikolog</h2>\n'
                                '<p>Üniversitelerin öğrencilere sunduğu psikolojik danışmanlık hizmetleri değerli bir kaynaktır ve kullanmanızı öneririz. Bazı öğrenciler ise kampüs dışında, daha '
                                'uzun soluklu ya da daha esnek saatlerde bir destek arıyor. Aynı konu için iki ayrı destek sürecini aynı anda yürütmek çoğu zaman karışıklık yaratır; bu yüzden '
                                'kampüste bir süreciniz varsa bunu ilk görüşmede paylaşmanız iyi olur.</p>\n'
                                '<h2>Yüksek beklentiler ve kendinize yüklediğiniz baskı</h2>\n'
                                '<p>Başarılı öğrenciler arasında "yeterince iyi olamama" duygusu sanıldığından yaygındır. Not ortalaması, burslar, staj ve iş başvuruları sürekli bir karşılaştırma '
                                'ortamı yaratabilir. Bu baskı bazen ertelemeye, uykusuzluğa ya da hiçbir şeyden keyif alamamaya dönüşebilir. Görüşmelerde bu beklentilerin nereden geldiğini anlamak '
                                've kendinize daha gerçekçi hedefler koymak üzerine çalışılır.</p>\n'
                                '<h2>Görüşmeleri akademik takvime göre planlamak</h2>\n'
                                '<p>Görüşmeler Pazartesi – Pazar 09:00 – 22:00 arasında yapılabilir; ders programınıza göre sabit bir saat seçmek süreci kolaylaştırır. Sınav dönemlerinde ve '
                                'tatillerde görüşmeler online sürdürülebilir. İlk görüşmede derslerinizi, sınav takviminizi ve sizi en çok zorlayan durumları paylaşmanız planlamayı '
                                'kolaylaştırır.</p>',
                        'sss': [('Kampüsteki psikolojik danışmanlık hizmetine gidiyorum, sizinle de görüşebilir miyim?',
                                 'Aynı konu için iki ayrı süreci aynı anda yürütmek çoğu zaman önerilmez. Kampüsteki süreciniz bittiyse ya da farklı bir ihtiyaç varsa durumunuzu ilk görüşmede '
                                 'birlikte değerlendiririz.'),
                                ('Sınav döneminde kaygım çok artıyor, ne zaman başvurmalıyım?',
                                 'Sınav dönemi gelmeden başlamak daha rahat çalışma imkânı verir; ancak kaygı yoğunlaştığında da başvurabilirsiniz.'),
                                ('Akşam saatlerinde görüşme yapılabiliyor mu?', "Evet. Görüşmeler 22:00'ye kadar planlanabilir; ders programınıza uygun saati birlikte seçeriz.")],
                        'tarih': '2026-10-27'},
 '/bireysel-danismanlik/': {'html': '<h2>İlk randevudan önce bilmeniz gerekenler</h2>\n'
                                    '<p>Bireysel görüşmeye başlamak için hazır bir sorun tanımı getirmeniz gerekmez. Randevu alırken yalnızca kısaca neden destek almak istediğinizi paylaşmanız '
                                    "yeterlidir; bu bilgi, başvuru konunuza uygun uzmanla eşleşmenizi kolaylaştırır. Görüşmeler Konutkent'teki ofisimizde, Dumlupınar Bulvarı No:399 adresinde yüz "
                                    'yüze ya da online olarak yapılabilir. Binada ücretsiz otopark bulunduğu için iş çıkışı arabayla gelenler park yeri aramak zorunda kalmaz.</p>\n'
                                    '<ul>\n'
                                    '<li><b>Yanınızda getirebilecekleriniz:</b> Daha önce aldığınız psikolojik ya da psikiyatrik destek varsa bunun kısa bir özeti, kullandığınız ilaçların adları '
                                    '(yalnızca bilgi amaçlı) ve aklınızdaki sorular.</li>\n'
                                    '<li><b>Not almak isteyenler için:</b> Son haftalarda sizi en çok zorlayan üç durumu kısaca yazmak, ilk görüşmede neyi anlatacağınızı düşünme yükünü '
                                    'hafifletir.</li>\n'
                                    '<li><b>Zamanlama:</b> Görüşmeye birkaç dakika erken gelmek, nefeslenip hazır hissederek başlamanıza yardım eder.</li>\n'
                                    '</ul>\n'
                                    '<h2>Görüşme sıklığı ve düzen</h2>\n'
                                    '<p>Bireysel görüşmeler çoğunlukla haftada bir yapılır; süreç ilerledikçe aralık iki haftaya açılabilir. Burada önemli olan, görüşmelerin düzenli olmasıdır. Aynı '
                                    'gün ve saatte devam eden görüşmeler, hem sizin için bir rutin oluşturur hem de bir görüşmede konuşulanın bir sonrakine taşınmasını kolaylaştırır. Görüşmeler '
                                    'pazartesiden pazara 09:00 – 22:00 arasında planlanabildiği için çalışan danışanlarımız çoğu zaman akşam ya da cumartesi saatlerini tercih ediyor.</p>\n'
                                    '<p>Bir dönem şehir dışında olacaksanız ya da gelmeniz zorlaşırsa, aynı uzmanla online görüşmeye geçebilirsiniz. Yüz yüze ve online görüşmeler arasında geçiş '
                                    'yapmak süreci bozmaz; önemli olan sürekliliğin korunmasıdır.</p>\n'
                                    '<h2>Süreç boyunca birlikte değerlendirme</h2>\n'
                                    '<p>Belirli aralıklarla, görüşmelerin size nasıl geldiğini birlikte konuşuruz: Başlangıçta belirlediğiniz hedeflere ne kadar yaklaştınız, hangi konular öne çıktı, '
                                    'neyin değişmesini istiyorsunuz? Bu değerlendirmeler, sürecin sizin ihtiyacınıza göre yeniden şekillenmesini sağlar. Bir görüşmede rahatsız olduğunuz ya da '
                                    'anlaşılmadığınızı hissettiğiniz bir an olursa bunu söylemeniz de sürecin bir parçasıdır; bu tür geri bildirimler çalışmayı derinleştirir.</p>\n'
                                    '<p>Görüşmeleri sonlandırma kararı da birlikte verilir. Genellikle bir anda bitirmek yerine aralıklar seyreltilerek kapanış yapılır; böylece öğrendiklerinizi '
                                    'günlük hayatta denemek için zaman kalır.</p>\n'
                                    '<h2>Size uygun uzmanla eşleşme</h2>\n'
                                    '<p>Ofisimizde farklı yaş grupları ve konularda deneyimli psikologlar görüşme yürütür. Randevu sırasında paylaştığınız kısa bilgi, başvuru konunuza ve tercihinize '
                                    'göre sizi uygun uzmanla eşleştirmemize yardım eder. Örneğin yetişkin bireysel görüşmeler ve ilişki konuları ile gençlik dönemine özgü konular farklı uzmanlarla '
                                    'planlanabilir. İlk görüşmelerden sonra uzmanla çalışmanın size iyi gelmediğini düşünürseniz bunu açıkça söyleyebilirsiniz; başka bir uzmanla devam etmek de bir '
                                    'seçenektir. Terapötik ilişkide kendinizi rahat hissetmeniz, sürecin verimli ilerlemesi için önemlidir.</p>\n'
                                    '<p>Bireysel danışmanlığın kapsamı, hangi konularda çalışıldığı ve terapist seçerken dikkat edilecekler için ayrıntılı bir rehber: <a '
                                    'href="https://www.psikologrojinnazik.com/bireysel-danismanlik/">Bireysel danışmanlık nedir, süreç nasıl ilerler?</a></p>',
                            'sss': [('İlk görüşmeden sonra devam etmek zorunda mıyım?',
                                     'Hayır. İlk görüşme bir tanışma ve değerlendirme görüşmesidir; sonrasında devam edip etmeme kararını siz verirsiniz.'),
                                    ('Görüşmelerde konuştuklarım kimseyle paylaşılır mı?',
                                     'Görüşmelerde konuşulanlar meslek etiği gereği gizli tutulur. Gizliliğin sınırları, örneğin can güvenliği riski gibi durumlar, ilk görüşmede açıkça konuşulur.'),
                                    ('Yüz yüze başlayıp online devam edebilir miyim?',
                                     'Evet. Aynı uzmanla yüz yüze ve online görüşmeler arasında geçiş yapabilirsiniz; sürecin düzenli devam etmesi daha önemlidir.')],
                            'tarih': '2026-10-27'},
 '/bosanma-sonrasi-danismanlik/': {'html': '<h2>Boşanma sürecinin hangi aşamasında başvurulabilir?</h2>\n'
                                           '<p>Boşanma sonrası danışmanlık için boşanmanın resmen tamamlanmasını beklemeniz gerekmez. Başvuranların bir kısmı karar aşamasında, bir kısmı dava '
                                           'sürerken, bir kısmı ise boşanmadan aylar ya da yıllar sonra gelir. Her aşamanın kendine özgü zorlukları vardır: Karar aşamasında belirsizlik ve suçluluk, '
                                           'süreç sırasında yorgunluk ve öfke, sonrasında ise yalnızlık ve yeni bir düzen kurmanın ağırlığı öne çıkabilir.</p>\n'
                                           "<p>Görüşmeler Konutkent'teki ofisimizde yüz yüze ya da online yapılabilir. Çocukların bakımı nedeniyle programı yoğun olan ebeveynler için akşam ve "
                                           'cumartesi saatleri ya da online görüşme süreci sürdürmeyi kolaylaştırır.</p>\n'
                                           '<h2>Psikolojik destek ve hukuki süreç</h2>\n'
                                           '<p>Boşanma sürecinde psikolojik destek ile hukuki süreç birbirinden ayrıdır. Görüşmelerde velayet, mal paylaşımı gibi hukuki konularda yönlendirme '
                                           'yapılmaz; bu konular için avukatınızla çalışmanız gerekir. Görüşmelerin odağı, bu sürecin sizde yarattığı duygular, kararlarınızı daha sakin bir zihinle '
                                           'verebilmeniz ve çocuklarınız varsa onlarla iletişiminizdir.</p>\n'
                                           '<p>Görüşmelerde konuşulanlar meslek etiği gereği gizlidir. Danışmanlık sürecinin bir dava sürecinde nasıl ele alınabileceğine ilişkin sorularınızı ilk '
                                           'görüşmede açıkça sorabilirsiniz.</p>\n'
                                           '<h2>Çocuklar için ayrı destek</h2>\n'
                                           '<p>Boşanma, çocuklar için de büyük bir değişimdir. Ebeveynlerin kendi süreçleri için destek alması, çocuklarına daha sakin bir ortam sunmalarına yardım '
                                           'eder. Bunun yanında, çocukta uzun süren uyku sorunları, okulda belirgin düşüş, içe kapanma ya da öfke patlamaları gibi değişiklikler görülürse, çocuğun '
                                           'ayrıca bir çocuk ve ergen görüşmesine başlaması değerlendirilebilir. Bu görüşmeler farklı bir uzmanla yürütülür; böylece ebeveynin ve çocuğun süreçleri '
                                           'birbirine karışmaz.</p>\n'
                                           '<h2>Boşanma sonrası sık yaşanan duygular</h2>\n'
                                           '<p>Boşanmayı kendisi isteyen kişi de, istemeden boşanan kişi de bu süreçte birbirine karışan duygular yaşayabilir. Rahatlama ile hüzün, öfke ile özlem, '
                                           'özgürlük hissi ile yalnızlık aynı gün içinde birbirini izleyebilir. Ortak arkadaş çevresinin değişmesi, bayram ve özel günlerin yeni bir düzende '
                                           'geçirilmesi, çocuklarla geçirilen zamanın paylaşılması gibi pratik değişiklikler de duygusal yükü artırabilir. Bu duyguların olağan olduğunu bilmek ve '
                                           'onları yargılamadan konuşabileceğiniz bir alan bulmak, yeni düzene uyumu kolaylaştırır.</p>\n'
                                           '<p>Ebeveynlerin çocuğa nasıl anlatacağına dair sorular sık gelir; bu konuda ilk adımlar için <a '
                                           'href="https://www.psikologrojinnazik.com/bosanmayi-cocuga-anlatmak/">boşanmayı çocuğa anlatmak</a> rehberine göz atabilirsiniz.</p>\n'
                                           '<p>Boşanma sonrası danışmanlıkta ele alınan konular için ayrıntılı rehber: <a '
                                           'href="https://www.psikologrojinnazik.com/bosanma-sonrasi-danismanlik/">Boşanma sonrası danışmanlık ve süreç</a></p>',
                                   'sss': [('Boşanma davası sürerken görüşmelere başlayabilir miyim?',
                                            'Evet. Görüşmeler sürecin her aşamasında başlayabilir; hukuki konularda ise avukatınızla çalışmanız gerekir.'),
                                           ('Eski eşimle birlikte görüşmeye gelebilir miyiz?',
                                            'Çocuklarla ilgili ortak kararlar için ebeveynlerin birlikte katıldığı görüşmeler planlanabilir; bu, ilk görüşmede durumunuza göre değerlendirilir.'),
                                           ('Çocuğum için de destek alabilir miyim?', 'Evet. Çocuğunuz için ayrı bir uzmanla çocuk ve ergen görüşmeleri planlanabilir.')],
                                   'tarih': '2026-10-27'},
 '/cayyolu-aile-terapisi/': {'html': '<h2>Aile görüşmesinde bir oturum nasıl geçer?</h2>\n'
                                     '<p>Aile görüşmelerinde amaç, bir kişiyi "sorunlu" ilan etmek değil, aile içindeki ilişkileri ve iletişim biçimlerini birlikte anlamaktır. Görüşmede her aile '
                                     'üyesinin söz almasına özen gösterilir; özellikle çocukların ve gençlerin kendilerini ifade edebilmesi için kurallar baştan konuşulur: Kimse sözü kesilmeden '
                                     'dinlenir, kimse alay edilmez, herkes kendi deneyimini anlatır.</p>\n'
                                     '<p>Oturumlarda aile içinde tekrar eden durumlar somut örnekler üzerinden ele alınır: Akşam yemeğinde başlayan tartışmalar, ödev saatleri, ekran kuralları ya da '
                                     'kardeşler arası çatışmalar gibi. Bu örnekler üzerinden ailenin kendine özgü döngüleri görünür hâle gelir ve değişim için küçük adımlar belirlenir.</p>\n'
                                     '<h2>Hangi durumlarda aile görüşmesi düşünülebilir?</h2>\n'
                                     '<ul>\n'
                                     '<li><b>Sürekli gerginlik:</b> Evde sık sık tartışma çıkıyor ve kimse kendini anlaşılmış hissetmiyorsa.</li>\n'
                                     '<li><b>Yaşam değişiklikleri:</b> Taşınma, yeni bir kardeşin doğumu, boşanma ya da yeniden evlilik gibi dönemlerde.</li>\n'
                                     '<li><b>Kayıp ve yas:</b> Aile bir yakınını kaybettiğinde ve herkes yasını farklı yaşadığında.</li>\n'
                                     '<li><b>Ergenlik dönemi:</b> Genç ile ebeveynler arasında iletişim kopma noktasına geldiğinde.</li>\n'
                                     '<li><b>Ebeveynler arasında farklı tutumlar:</b> Anne ile babanın çocuk yetiştirme konusunda anlaşamadığı durumlarda.</li>\n'
                                     '</ul>\n'
                                     '<h2>Aile görüşmesine nasıl hazırlanabilirsiniz?</h2>\n'
                                     '<p>Görüşmeden önce aile olarak neden destek almak istediğinizi kısaca konuşmanız faydalı olur. Çocuklara ve gençlere, görüşmenin kimseyi suçlamak için değil, '
                                     'evde herkesin daha iyi hissetmesi için yapıldığını açıklayabilirsiniz. Görüşmeye gelmek istemeyen bir aile üyesi varsa onu zorlamak yerine, görüşmeye '
                                     'katılanlarla başlamak da bir seçenektir; değişim çoğu zaman ailenin tamamına yansır.</p>\n'
                                     '<h2>Gizlilik ve bireysel görüşmeler</h2>\n'
                                     '<p>Aile çalışması sırasında gerekirse aile üyeleriyle bireysel görüşmeler de planlanabilir. Bu görüşmelerde paylaşılanların aile görüşmelerine nasıl taşınacağı '
                                     'baştan konuşulur. Görüşmeler meslek etiği çerçevesinde gizli tutulur; ancak bir aile üyesinin güvenliğini tehdit eden bir durum varsa bu bilgi ilgili kişilerle '
                                     "paylaşılır. Görüşmeler Konutkent'teki ofisimizde yüz yüze ya da uygun durumlarda online yapılabilir.</p>\n"
                                     '<h2>Aile içinde küçük değişimlerle başlamak</h2>\n'
                                     '<p>Aile görüşmelerinde büyük değişiklikler hedeflemek yerine, günlük hayatta uygulanabilir küçük adımlarla başlamak çoğu zaman daha işe yarar. Haftada bir '
                                     'ekranların kapalı olduğu bir aile yemeği, sabah hazırlığında tekrar eden tartışmalar için birlikte belirlenen bir düzen ya da her çocukla kısa bir baş başa '
                                     'zaman gibi adımlar, ailedeki havayı fark edilir biçimde değiştirebilir. Bu adımların evde nasıl gittiği bir sonraki görüşmede konuşulur; işe yaramayan noktalar '
                                     'birlikte yeniden düzenlenir. Böylece değişim, ailenin kendi ritmine uygun biçimde yerleşir.</p><h2>Aile terapisi ile ebeveyn danışmanlığı arasındaki fark</h2>\n'
                                     '<p>Aile terapisinde odak, ailenin bütünü ve aile üyelerinin birbiriyle kurduğu ilişkidir; görüşmelere çoğu zaman birden fazla aile üyesi katılır. Ebeveyn '
                                     'danışmanlığında ise anne ve baba (ya da çocuğa bakım veren yetişkinler) tek başına gelir; çocuğun davranışlarını anlamak, sınır koymak ve evdeki iletişimi '
                                     'düzenlemek üzerine çalışılır. Hangisiyle başlanacağı ilk görüşmede birlikte belirlenir; süreç içinde birinden diğerine geçmek de mümkündür.</p>\n'
                                     '<h2>Birleşik ailelerde ve yeni aile düzeninde uyum</h2>\n'
                                     '<p>Boşanma sonrası yeniden evlilik, üvey kardeşler ya da iki evde yaşayan çocuklar, ailenin kurallarını ve rollerini yeniden düşünmeyi gerektirir. Kim hangi '
                                     'kararı verir, çocuk iki evdeki farklı kurallara nasıl uyum sağlar, yeni eşle ilişki nasıl kurulur gibi sorular bu dönemde sık konuşulur. Aile görüşmeleri, '
                                     'herkesin kendini duyulmuş hissettiği bir ortamda bu yeni düzeni birlikte kurmaya yardım eder.</p>\n'
                                     '<h2>Kuşaklar arası ilişkiler</h2>\n'
                                     '<p>Büyükanne ve büyükbabalarla aynı evde ya da çok yakında yaşamak, çocuk bakımında destek sağlarken ebeveynlik kararlarında görüş ayrılıklarına da yol '
                                     'açabilir. Yaşlanan anne babaya bakım sorumluluğunun kardeşler arasında nasıl paylaşılacağı da ailelerin sık getirdiği konulardandır. Görüşmelerde suçlu aramak '
                                     'yerine, herkesin ihtiyacını ve sınırını dile getirebileceği bir iletişim biçimi üzerinde çalışılır.</p>\n',
                             'sss': [('Aile görüşmeleri ne kadar sürer?',
                                      'Aile görüşmelerinin sayısı ve sıklığı ailenin ihtiyacına göre birlikte belirlenir. Düzenli aralıklarla süreç değerlendirilir ve plan buna göre güncellenir.'),
                                     ('Büyükanne ya da büyükbaba da görüşmeye katılabilir mi?',
                                      'Evet. Aile içinde önemli bir rol üstlenen büyükler, ihtiyaç olduğunda görüşmelere davet edilebilir. Kimlerin katılacağı ilk görüşmede birlikte planlanır.'),
                                     ('Çocuğumuz küçükse aile görüşmesine katılabilir mi?',
                                      'Küçük çocuklar da yaşlarına uygun biçimde, oyun ve çizim gibi etkinliklerle aile görüşmelerine katılabilir. Bazı konular ise yalnızca ebeveynlerle konuşulur.'),
                                     ('Ebeveynler birbiriyle anlaşamıyorsa önce kim gelmeli?',
                                      'İlk görüşmeye iki ebeveynin birlikte gelmesi çoğu zaman en verimli başlangıçtır. Bu mümkün değilse bir ebeveynle başlanabilir; süreç içinde diğer ebeveynin ve '
                                      'gerekirse çocuğun katılımı birlikte planlanır.'),
                                     ('Aile görüşmeleri online yapılabilir mi?',
                                      'Evet. Aile üyelerinin farklı şehirlerde ya da ülkelerde olduğu durumlarda görüşmeler online planlanabilir; uygun olduğunda yüz yüze ve online görüşmeler '
                                      'birlikte kullanılır.')],
                             'tarih': '2026-10-27'},
 '/cayyolu-cift-terapisi/': {'html': '<h2>İlk çift görüşmesinde neler olur?</h2>\n'
                                     '<p>İlk görüşme, ilişkinizin bugün nerede durduğunu birlikte anlamak için yapılır. Her iki partnerin de bakış açısını anlatabileceği bir alan açılır; kimin haklı '
                                     'olduğundan çok, ilişkide tekrar eden döngünün nasıl işlediği konuşulur. Bu görüşmede ilişkinin kısa öyküsü, şu anki zorluklar ve sizi görüşmeye getiren son '
                                     'gelişme ele alınır.</p>\n'
                                     '<p>Görüşmenin sonunda nasıl bir çalışma planı izleneceği, görüşmelerin sıklığı ve gerekirse bireysel görüşmelerin yapılıp yapılmayacağı birlikte belirlenir. İlk '
                                     'görüşmeden sonra her iki partnerin de sürece devam etmek isteyip istemediğine kendi başına karar vermesine alan tanınır.</p>\n'
                                     '<h2>Görüşmeler arasında ne yapabilirsiniz?</h2>\n'
                                     '<p>Çift görüşmelerinde konuşulanların gündelik hayata taşınması, sürecin en önemli parçalarından biridir. Bu nedenle görüşmeler arasında küçük ve uygulanabilir '
                                     'adımlar önerilebilir:</p>\n'
                                     '<ul>\n'
                                     '<li><b>Haftalık kısa bir konuşma zamanı:</b> Sorunların değil, haftanın nasıl geçtiğinin konuşulduğu, dikkatin dağılmadığı bir zaman ayırmak.</li>\n'
                                     '<li><b>Mola işareti:</b> Tartışma kontrolden çıkmaya başladığında iki tarafın da kullanabileceği, önceden kararlaştırılmış bir ara verme yolu.</li>\n'
                                     '<li><b>Ben dili:</b> "Sen hep…" yerine "Ben … olduğunda kırılıyorum" diye başlayan cümleler kurmayı denemek.</li>\n'
                                     '</ul>\n'
                                     '<p>Bu adımlar her zaman ilk denemede işe yaramaz; zorlandığınız noktalar bir sonraki görüşmede birlikte ele alınır.</p>\n'
                                     '<h2>Çift görüşmesi için ne zaman başvurmalı?</h2>\n'
                                     '<p>Birçok çift, sorunlar iyice yerleştikten sonra destek arar. Oysa daha erken başvurmak, birikmiş kırgınlıkların derinleşmesini önleyebilir. Şu durumlarda bir '
                                     'uzmanla görüşmeyi düşünebilirsiniz:</p>\n'
                                     '<ul>\n'
                                     '<li>Aynı konular üzerine tekrar tekrar tartışıyor ve bir yere varamıyorsanız</li>\n'
                                     '<li>Konuşmak yerine susmayı ya da birbirinizden kaçınmayı tercih eder hâle geldiyseniz</li>\n'
                                     '<li>Güveni sarsan bir olay yaşadıysanız</li>\n'
                                     '<li>Çocuk sahibi olmak, taşınmak ya da iş değişikliği gibi büyük bir geçiş döneminden geçiyorsanız</li>\n'
                                     '</ul>\n'
                                     '<h2>Gizlilik ve güvenli bir alan</h2>\n'
                                     '<p>Çift görüşmelerinde konuşulanlar meslek etiği çerçevesinde gizli tutulur. Bireysel görüşme yapılması gerektiğinde, bu görüşmelerde paylaşılanların ortak '
                                     'görüşmelere nasıl yansıyacağı baştan konuşulur; böylece iki partner de neyin paylaşılacağını bilir. İlişkide fiziksel şiddet ya da güvenliği tehdit eden bir '
                                     'durum varsa öncelik her zaman güvenliktir; acil durumlarda 112 aranmalıdır.</p>\n'
                                     '<h2>Partnerlerden biri tereddüt ediyorsa</h2>\n'
                                     '<p>Çift görüşmelerine başvuran birçok çiftte partnerlerden biri daha istekli, diğeri daha temkinlidir. Bu durum oldukça olağandır. Tereddüt eden partnerin '
                                     'kaygıları çoğu zaman suçlanmak, yargılanmak ya da özel konuların konuşulmak zorunda kalınması üzerinedir. İlk görüşmede bu kaygılar açıkça konuşulabilir; hangi '
                                     'konuların, ne zaman ve hangi hızda ele alınacağına birlikte karar verilir. Tek bir tanışma görüşmesiyle başlamak ve sonra devam edip etmemeye birlikte karar '
                                     'vermek, tereddüt eden partner için ilk adımı kolaylaştırır.</p><p>Evlilikte tekrar eden tartışmalar üzerine: <a href="/evlilikte-iletisim-sorunlari/">Evlilikte '
                                     'iletişim sorunları</a>.</p>',
                             'sss': [('Çift görüşmesi online yapılabilir mi?',
                                      'Evet. Partnerlerden biri farklı bir şehirdeyse ya da yoğun çalışma saatleri nedeniyle ofise gelmek zorsa görüşmeler online da yapılabilir. Her iki partnerin de '
                                      'rahat konuşabileceği sessiz bir ortam önemlidir.'),
                                     ('Çift terapisinde ayrılma kararı da konuşulur mu?',
                                      'Evet. Çift görüşmelerinin amacı her durumda ilişkiyi sürdürmek değildir; bazen çiftler ayrılık kararını daha sakin ve saygılı biçimde vermek için de destek '
                                      'alır.'),
                                     ('Görüşmelere çocuğumuzu da getirmeli miyiz?',
                                      'Çift görüşmeleri genellikle yalnızca partnerlerle yapılır. Çocuklarla ilgili bir konu ele alınacaksa ebeveyn görüşmesi ya da aile görüşmesi ayrıca '
                                      'planlanabilir.')],
                             'tarih': '2026-10-27'},
 '/cayyolu-cocuk-psikologu/': {'html': '<h2>İlk görüşmeye çocuğunuzu nasıl hazırlayabilirsiniz?</h2>\n'
                                       '<p>Çocuklar yeni bir ortama gitmeden önce ne olacağını bilmek ister. Görüşmeden bir iki gün önce, sakin bir anda, kısa ve dürüst bir açıklama yapmanız '
                                       'yeterlidir. "Duyguları anlamaya yardım eden biriyle tanışacağız; birlikte oyun oynayıp konuşacaksınız" gibi bir cümle çoğu çocuk için anlaşılırdır.</p>\n'
                                       '<ul>\n'
                                       '<li><b>Ceza gibi sunmayın:</b> "Yaramazlık yaptığın için gidiyoruz" demek, çocuğun görüşmeye kaygıyla gelmesine yol açar.</li>\n'
                                       '<li><b>Söz vermeyin, sözünüzü tutun:</b> Görüşmede ne olacağını bilmediğiniz konularda tahmin yürütmek yerine "Gidince birlikte göreceğiz" '
                                       'diyebilirsiniz.</li>\n'
                                       '<li><b>Sorularını ciddiye alın:</b> Çocuğunuz merak ettiklerini sorarsa kısa ve sakin yanıtlar verin.</li>\n'
                                       '</ul>\n'
                                       '<h2>Çocukla görüşmelerde ebeveynin rolü</h2>\n'
                                       '<p>Çocukla yapılan çalışmanın etkili olması, büyük ölçüde evde neler olduğuna bağlıdır. Bu nedenle süreç yalnızca çocukla yapılan görüşmelerden oluşmaz; '
                                       'belirli aralıklarla ebeveynlerle de görüşülür. Bu görüşmelerde çocuğun gelişimi hakkındaki gözlemler paylaşılır, evde uygulanabilecek küçük ve somut adımlar '
                                       'birlikte belirlenir.</p>\n'
                                       '<p>Anne ve babanın aynı görüşmeye katılabilmesi çoğu zaman sürece katkı sağlar. Ebeveynlerin ayrı yaşadığı durumlarda da her iki ebeveynin süreçten haberdar '
                                       'olması ve mümkünse sürece dahil olması önemlidir. Çocuğun kendine ait bir alanı olduğunu hissetmesi için görüşmelerde konuşulanların ayrıntısı paylaşılmaz; '
                                       'ancak çocuğun güvenliğini ilgilendiren bir durum olduğunda ebeveynler mutlaka bilgilendirilir.</p>\n'
                                       '<h2>Okul ve öğretmenle iş birliği</h2>\n'
                                       '<p>Bazı zorluklar en çok okulda görünür: derse katılmamak, arkadaş ilişkilerinde sorunlar, öğretmenin dikkat çektiği davranışlar. Böyle durumlarda öğretmenin '
                                       'gözlemleri değerli bir bilgi kaynağıdır. Ebeveynlerin onayıyla, okulla paylaşılabilecek genel öneriler üzerine konuşulabilir. Okul rehberlik servisiyle uyumlu '
                                       'bir yaklaşım, çocuğun evde ve okulda benzer bir tutumla karşılaşmasını sağlar.</p>\n'
                                       '<h2>Görüşmeler ne sıklıkta ve nasıl planlanır?</h2>\n'
                                       '<p>Çocuk görüşmeleri genellikle haftada bir yapılır ve düzenli bir gün ile saatte sürdürülmesi önerilir; bu öngörülebilirlik çocuğun kendini güvende '
                                       'hissetmesine yardım eder. Okul saatleri göz önünde bulundurularak hafta içi akşamüstü ya da cumartesi saatleri planlanabilir. Ofisimiz Dumlupınar Bulvarı '
                                       'No:399, Konutkent adresindedir ve ücretsiz otopark vardır; bu da okul çıkışı gelen aileler için ulaşımı kolaylaştırır. Sürecin ne kadar süreceği, çocuğun '
                                       'ihtiyaçlarına ve ilerleyişe göre ebeveynlerle birlikte değerlendirilir.</p>\n'
                                       '<h2>Çocuğunuzun ihtiyaçlarını gözlemlerken nelere dikkat edebilirsiniz?</h2>\n'
                                       '<p>Görüşmeye başlamadan önce ya da süreç boyunca kısa notlar tutmak, hem sizin hem de uzmanın çocuğunuzu daha iyi anlamasına yardım eder. Zorlanılan '
                                       'durumların hangi saatlerde, hangi ortamlarda ve kimlerle birlikteyken ortaya çıktığını yazmanız yeterlidir. Örneğin öfke nöbetleri daha çok yorgunken mi, okul '
                                       'çıkışında mı, yoksa ekran süresi bittiğinde mi görülüyor? Uyku, iştah ve oyun düzenindeki değişiklikleri de not edebilirsiniz. Bu gözlemler, görüşmelerde '
                                       'somut örnekler üzerinden çalışmayı kolaylaştırır ve küçük ilerlemelerin fark edilmesini sağlar.</p><p>Okullar için: <a href="/okul-veli-seminerleri/">veli ve '
                                       'öğretmen seminerleri</a>.</p>',
                               'sss': [('Çocuğum görüşmede hiç konuşmazsa ne olur?',
                                        'İlk görüşmelerde çocukların sessiz kalması çok olağandır. Oyun, çizim ve etkinlikler çocuğun kendini konuşmadan da ifade etmesine alan açar; güven zamanla '
                                        'oluşur.'),
                                       ('Görüşmeye kardeşini de getirebilir miyim?',
                                        'Görüşme odasına yalnızca görüşmeye gelen çocuk ve gerektiğinde ebeveyn alınır. Kardeşin bekleme alanında bir yetişkinle kalması gerekir; mümkünse görüşme '
                                        'saatini buna göre planlamanızı öneririz.'),
                                       ('Okul tatilinde görüşmelere ara vermeli miyiz?',
                                        'Tatiller planlanabilir; ancak uzun aralar sürecin ritmini bozabilir. Tatil dönemini önceden konuşarak görüşme sıklığını birlikte ayarlayabiliriz.')],
                               'tarih': '2026-10-27'},
 '/cayyolu-psikolog-fiyatlari/': {'html': '<h2>Seans süresi ve görüşme sıklığı nasıl planlanır?</h2>\n'
                                          '<p>Bir görüşmenin toplam maliyetini belirleyen şey yalnızca tek bir seansın ücreti değildir; görüşmelerin ne sıklıkla ve ne kadar süreyle yapılacağı da '
                                          'önemlidir. Bireysel görüşmeler genellikle haftada bir ya da iki haftada bir planlanır. Süreç ilerledikçe ve ihtiyaçlar değiştikçe görüşme aralıkları '
                                          'birlikte gözden geçirilir.</p>\n'
                                          '<p>Başlangıçta kaç görüşme yapılacağını net olarak söylemek çoğu zaman mümkün değildir; çünkü bu, başvuru nedeninize, hedeflerinize ve sürecin nasıl '
                                          'ilerlediğine bağlıdır. Ancak ilk görüşmelerden sonra nasıl bir yol izleneceği ve görüşmelerin ne sıklıkla sürdürüleceği sizinle açıkça konuşulur. Böylece '
                                          'bütçenizi önceden planlayabilirsiniz.</p>\n'
                                          '<h2>Ücrete neler dahildir?</h2>\n'
                                          '<ul>\n'
                                          '<li><b>Görüşmenin kendisi:</b> Uzmanla yapılan görüşme süresinin tamamı.</li>\n'
                                          '<li><b>Ebeveyn görüşmeleri:</b> Çocuk ve ergen çalışmalarında ebeveynlerle yapılan bilgilendirme görüşmelerinin nasıl ücretlendirileceği baştan '
                                          'açıklanır.</li>\n'
                                          '<li><b>Psikolojik testler:</b> Bir test ya da değerlendirme gerekirse, kapsamı ve ücreti uygulanmadan önce ayrıca paylaşılır.</li>\n'
                                          "<li><b>Ofis olanakları:</b> Konutkent'teki ofisimizde ücretsiz otopark vardır; ulaşım için ek bir otopark masrafınız olmaz.</li>\n"
                                          '</ul>\n'
                                          '<h2>Ücret sorarken hangi bilgileri paylaşmalısınız?</h2>\n'
                                          '<p>Size doğru bilgi verebilmemiz için ücret sorarken birkaç bilgiyi paylaşmanız yeterlidir:</p>\n'
                                          '<ul>\n'
                                          '<li>Görüşmenin kimin için olduğu (kendiniz, çiftiniz, çocuğunuz ya da aileniz)</li>\n'
                                          '<li>Yüz yüze mi, online mı görüşmek istediğiniz</li>\n'
                                          '<li>Tercih ettiğiniz bir uzman varsa adı</li>\n'
                                          '<li>Size uygun gün ve saat aralıkları</li>\n'
                                          '</ul>\n'
                                          "<p>Bu bilgilerle size uygun uzmanı, saati ve güncel ücreti aynı konuşmada öğrenebilirsiniz. Telefonu açamadığımız saatlerde WhatsApp'tan mesaj "
                                          'bırakabilirsiniz; size dönüş yapılır.</p>\n'
                                          '<h2>Ücret karşılaştırırken dikkat edilmesi gerekenler</h2>\n'
                                          '<p>Psikolojik destek alırken yalnızca ücreti karşılaştırmak yanıltıcı olabilir. Görüşmeyi yürüten kişinin psikoloji eğitimi almış bir uzman olup '
                                          'olmadığını, hangi alanlarda deneyim sahibi olduğunu ve etik ilkelere bağlı çalışıp çalışmadığını sorgulamanızı öneririz. Çok düşük ücretli ya da sonucu '
                                          'önceden vaat eden hizmetlere karşı dikkatli olun. Görüşme süresi, iptal koşulları ve ödeme biçimi gibi konuları randevu almadan önce açıkça sormaktan '
                                          'çekinmeyin.</p>\n'
                                          '<h2>Bütçenize uygun bir plan yapmak</h2>\n'
                                          '<p>Psikolojik destek, çoğu zaman tek bir görüşmeyle sınırlı kalmayan bir süreçtir. Bu nedenle bütçenizi düşünerek bir plan yapmak isterseniz bunu ilk '
                                          'görüşmede açıkça konuşabilirsiniz. Görüşme sıklığı, sürecin farklı aşamalarında ihtiyaca göre değişebilir; örneğin başlangıçta daha sık, ilerleyen dönemde '
                                          'daha seyrek görüşmeler planlanabilir. Ücret konusunu konuşmak sürecin doğal bir parçasıdır; bu konudaki sorularınızı rahatlıkla sorabilirsiniz.</p>',
                                  'sss': [('Görüşme ücretini görüşmeden önce mi, sonra mı ödüyorum?',
                                           'Ödeme biçimi ve zamanı randevu oluşturulurken size açıkça bildirilir. Aklınıza takılan her konuyu bu aşamada sorabilirsiniz.'),
                                          ('Randevumu iptal edersem ücret alınır mı?',
                                           'İptal ve randevu değişikliği koşulları randevu oluşturulurken paylaşılır. Gelemeyeceğiniz durumlarda mümkün olduğunca erken haber vermeniz önemlidir.')],
                                  'tarih': '2026-10-27'},
 '/cayyolu-psikolojik-danismanlik-merkezi/': {'html': '<h2>Başvurudan ilk görüşmeye adım adım süreç</h2>\n'
                                                      '<ul>\n'
                                                      "<li><b>1. İlk temas:</b> Telefonla ya da WhatsApp'tan bize ulaşırsınız. Kısaca hangi konuda destek almak istediğinizi ve kimin için "
                                                      'başvurduğunuzu paylaşmanız yeterlidir; ayrıntıya girmeniz gerekmez.</li>\n'
                                                      '<li><b>2. Uygun uzman ve saat:</b> Başvuru nedeninize ve görüşme türüne göre size uygun uzman ve saat birlikte belirlenir. Ücret ve iptal '
                                                      'koşulları bu aşamada açıkça paylaşılır.</li>\n'
                                                      '<li><b>3. İlk görüşme:</b> Sizi neyin getirdiği, ne zamandır sürdüğü ve beklentileriniz konuşulur. Görüşmenin sonunda nasıl bir yol izleneceği '
                                                      'birlikte planlanır.</li>\n'
                                                      '<li><b>4. Düzenli görüşmeler:</b> Görüşmeler genellikle haftalık ya da iki haftalık aralıklarla sürdürülür ve süreç belirli aralıklarla '
                                                      'birlikte değerlendirilir.</li>\n'
                                                      '</ul>\n'
                                                      '<h2>Gizlilik ve etik ilkeler</h2>\n'
                                                      '<p>Merkezimizde yapılan tüm görüşmeler meslek etiği çerçevesinde gizli tutulur. Görüşmelerde paylaştıklarınız, sizin izniniz olmadan kimseyle '
                                                      'paylaşılmaz. Yalnızca sizin ya da bir başkasının hayatını tehdit eden durumlar gibi yasal ve etik olarak zorunlu hâllerde bu ilkenin sınırları '
                                                      'vardır; bu sınırlar ilk görüşmede açıkça konuşulur. Çocuk ve ergenlerle yapılan çalışmalarda ebeveynlerle neyin, nasıl paylaşılacağı da baştan '
                                                      'netleştirilir.</p>\n'
                                                      '<h2>Yüz yüze ve online görüşme bir arada</h2>\n'
                                                      '<p>Görüşmeler Dumlupınar Bulvarı No:399, Konutkent adresindeki ofisimizde yüz yüze yapılır; binada ücretsiz otopark vardır. Pazartesi – '
                                                      'Pazar 09:00 – 22:00 arasında randevu verilir. Seyahat, hastalık ya da yoğun dönemler nedeniyle ofise gelemediğiniz haftalarda aynı uzmanla '
                                                      'online görüşmeye geçebilirsiniz. Böylece görüşmelerin sürekliliği bozulmaz.</p>\n'
                                                      '<h2>Bir uzmana başvurmanın zamanı geldiğini gösteren işaretler</h2>\n'
                                                      '<p>Psikolojik destek almak için sorunun çok büyümesini beklemek gerekmez. Şu durumlardan biri sizin için tanıdıksa bir uzmanla görüşmek iyi '
                                                      'gelebilir:</p>\n'
                                                      '<ul>\n'
                                                      '<li>Uzun süredir kendinizi yorgun, gergin ya da isteksiz hissediyorsanız</li>\n'
                                                      '<li>Uyku, iştah ya da odaklanma düzeniniz belirgin biçimde değiştiyse</li>\n'
                                                      '<li>İlişkilerinizde ya da ailenizde aynı sorunlar tekrar ediyorsa</li>\n'
                                                      '<li>Çocuğunuzun davranışlarında sizi düşündüren bir değişiklik fark ettiyseniz</li>\n'
                                                      '<li>Bir kayıp, ayrılık ya da büyük bir değişimin ardından toparlanmakta zorlanıyorsanız</li>\n'
                                                      '</ul>\n'
                                                      "<p>Kendinize ya da bir başkasına zarar verme düşünceleri varsa beklemeden 112'yi arayın.</p>\n"
                                                      '<h2>Size uygun görüşme türünü nasıl seçersiniz?</h2>\n'
                                                      '<p>Başvuru sırasında hangi görüşme türünün size uygun olduğunu bilmeniz gerekmez. Kendi duygularınız, ilişkileriniz ya da yaşam '
                                                      'değişiklikleriyle ilgili bir konuda destek arıyorsanız bireysel görüşme; partnerinizle yaşadığınız sorunlar için çift görüşmesi; çocuğunuzun '
                                                      'davranışları ya da duyguları sizi düşündürüyorsa çocuk ve ebeveyn görüşmeleri; evde herkesin etkilendiği bir durum varsa aile görüşmesi uygun '
                                                      'olabilir. Kararsız kaldığınızda bunu randevu sırasında söylemeniz yeterlidir; başvuru nedeninize göre en uygun başlangıç birlikte '
                                                      "belirlenir.</p><h2>Çayyolu'nun tüm mahallelerinden ulaşım</h2>\n"
                                                      "<p>Koru, Ahmet Taner Kışlalı, Alacaatlı ve Çayyolu'nun diğer mahallelerinden gelenler için ofisimiz Dumlupınar Bulvarı üzerinde, "
                                                      "Konutkent'tedir. Binada ücretsiz otopark bulunur; sayfadaki yol tarifi düğmesi bulunduğunuz yerden güncel tarifi Google Haritalar'da açar. Yüz "
                                                      'yüze görüşmelerin yanında online görüşme seçeneği de vardır.</p>\n',
                                              'sss': [('İlk görüşmeden önce bir form doldurmam gerekiyor mu?',
                                                       'Hayır. Randevu sırasında yalnızca iletişim bilgileriniz ve kısaca başvuru nedeniniz alınır; gerisi ilk görüşmede konuşulur.'),
                                                      ('Görüşmelerim sırasında uzman değiştirmek mümkün mü?',
                                                       'Evet. Görüşmelerin işe yaraması için uzmanla aranızda güven olması önemlidir. Kendinizi rahat hissetmezseniz bunu açıkça söyleyebilir, başka '
                                                       'bir uzmanla devam etmeyi konuşabilirsiniz.'),
                                                      ('Bekleme alanında başka danışanlarla karşılaşır mıyım?',
                                                       'Randevular, danışanların birbirleriyle karşılaşmasını en aza indirecek biçimde planlanır. Mahremiyetiniz konusunda bir isteğiniz varsa randevu '
                                                       'alırken belirtebilirsiniz.')],
                                              'tarih': '2026-10-28'},
 '/cift-iliski-terapisi/': {'html': '<h2>Çift olarak randevu almak: pratik adımlar</h2>\n'
                                    '<p>Çift görüşmesi için randevuyu iki taraftan biri alabilir. Randevu sırasında kısaca neden başvurduğunuzu ve iki tarafın da gelmeye istekli olup olmadığını '
                                    'paylaşmanız, görüşmenin planlanmasını kolaylaştırır. Çiftlerin ortak boş zamanı bulmak çoğu zaman zor olduğu için akşam ve cumartesi saatleri sık tercih '
                                    'ediliyor; görüşmeler pazartesiden pazara 09:00 – 22:00 arasında planlanabilir.</p>\n'
                                    '<ul>\n'
                                    "<li><b>Ayrı yerlerden gelmek:</b> İş çıkışı farklı yerlerden gelecekseniz, ofisimizin Konutkent'te Dumlupınar Bulvarı üzerinde olması ve binadaki ücretsiz "
                                    'otopark işinizi kolaylaştırır.</li>\n'
                                    '<li><b>Biri şehir dışındaysa:</b> Çok zorunlu durumlarda görüşmeler online yapılabilir. Ancak çift görüşmelerinde iki tarafın aynı ortamda olması genellikle '
                                    'tercih edilir; bu konu birlikte değerlendirilir.</li>\n'
                                    '</ul>\n'
                                    '<h2>Görüşme öncesinde ve sonrasında evde</h2>\n'
                                    '<p>Çiftler bazen görüşmeye gelirken yolda tartışmaya başladıklarını ya da görüşme sonrası eve dönünce konuşmaya devam edip yeniden gerildiklerini anlatır. Bu çok '
                                    'sık görülen bir durumdur. Görüşmede açılan konuları evde hemen "bitirmeye" çalışmak yerine, bir sonraki görüşmeye taşımak çoğu zaman daha sağlıklıdır. '
                                    'Görüşmelerde, ev için küçük ve uygulanabilir adımlar birlikte belirlenir; örneğin haftada bir kez telefonsuz kısa bir sohbet zamanı ya da tartışma büyüdüğünde '
                                    'ara vermenin ortak bir işareti.</p>\n'
                                    '<h2>Bireysel görüşmelerin yeri</h2>\n'
                                    '<p>Çift çalışması sürerken zaman zaman taraflarla ayrı ayrı görüşmek gerekebilir. Bu görüşmeler, her birinin kendi duygusunu daha rahat ifade etmesine yardım '
                                    'eder. Burada önemli bir ilke vardır: Çift çalışmasında psikolog taraflardan birinin sırrını saklayan kişi konumuna geçmez; bireysel görüşmelerde konuşulanların '
                                    'çift sürecine nasıl yansıyacağı baştan açıkça konuşulur.</p>\n'
                                    '<p>Taraflardan biri bir süre sonra kendi konularına daha derinlemesine bakmak isterse, bireysel görüşmelerin ayrı bir uzmanla yürütülmesi önerilebilir. Böylece '
                                    'çift sürecinin tarafsızlığı korunur.</p>\n'
                                    '<h2>Hangi çiftler başvuruyor?</h2>\n'
                                    '<p>Çift görüşmelerine yalnızca evlilikte kriz yaşayan çiftler başvurmaz. Uzun süredir birlikte olup birbirinden uzaklaştığını hisseden çiftler, ilk çocuktan '
                                    'sonra ilişkisi değişen eşler, aile büyükleriyle sınır konusunda zorlanan çiftler, güven sarsıntısı yaşayanlar ya da ayrılık kararını sakin bir zeminde konuşmak '
                                    'isteyenler de başvurur. Bazı çiftler ise ortada büyük bir sorun yokken, tekrar eden küçük tartışmaların büyümemesi için gelir. Görüşmelerin amacı her zaman '
                                    'ilişkiyi sürdürmek değildir; amaç, iki tarafın da ne istediğini netleştirip kararlarını daha sağlıklı biçimde verebilmesidir.</p>\n'
                                    '<p>Çift terapisinin nasıl ilerlediği, hangi durumlarda başvurulduğu ve sık sorulan sorular için ayrıntılı rehber: <a '
                                    'href="https://www.psikologrojinnazik.com/cift-iliski-terapisi/">Çift ve ilişki terapisi hakkında bilmeniz gerekenler</a></p>',
                            'sss': [('Randevuyu ikimizden biri alabilir mi?', 'Evet. Randevuyu taraflardan biri alabilir; görüşmeye iki tarafın da katılması planlanır.'),
                                    ('Görüşme sırasında tartışırsak ne olur?',
                                     'Görüşmelerde gerginlik yaşanması olağandır. Psikolog konuşmanın güvenli kalmasına yardım eder ve tartışmanın altındaki ihtiyaçları anlamaya odaklanır.'),
                                    ('Çift görüşmeleri ne sıklıkla yapılır?',
                                     'Genellikle haftada bir ya da iki haftada bir yapılır; sıklık çiftin ihtiyacına ve programına göre birlikte belirlenir.')],
                            'tarih': '2026-10-27'},
 '/cocuk-ergen-danismanligi/': {'html': '<h2>Çocuğunuz için randevu: ilk adım ebeveyn görüşmesi</h2>\n'
                                        '<p>Çocuk ve ergen görüşmelerinde süreç genellikle ebeveynlerle yapılan bir ön görüşmeyle başlar. Bu görüşmede çocuğunuzun gelişim öyküsü, sizi kaygılandıran '
                                        'durumun ne zamandır sürdüğü, evde ve okulda nasıl göründüğü konuşulur. Ön görüşmeye mümkünse iki ebeveynin birlikte katılması önerilir; bu mümkün değilse '
                                        'diğer ebeveynle ayrıca görüşme planlanabilir. Ardından çocuğunuzla tanışma görüşmeleri yapılır.</p>\n'
                                        '<ul>\n'
                                        '<li><b>Okul saatleriyle çakışmaması için:</b> Görüşmeler pazartesiden pazara 09:00 – 22:00 arasında planlanabildiğinden, okul sonrası ve cumartesi '
                                        'saatleri ailelerin sık tercih ettiği zamanlardır.</li>\n'
                                        "<li><b>Ulaşım:</b> Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399 adresindedir; binada ücretsiz otopark vardır.</li>\n"
                                        '</ul>\n'
                                        '<h2>Ofise ilk gelişte çocuğun rahat etmesi</h2>\n'
                                        '<p>Küçük çocuklar için yeni bir yere gelmek ve tanımadığı bir yetişkinle konuşmak heyecan verici ya da ürkütücü olabilir. Görüşmeye birkaç dakika erken '
                                        'gelmek, çocuğun ortama alışmasına zaman tanır. İlk görüşmelerde bir süre ebeveynin de odada bulunması gerekebilir; çocuk hazır hissettiğinde ebeveyn bekleme '
                                        'alanına geçer. Ergenlerde ise görüşmenin büyük kısmı gencin kendisiyle yapılır ve gencin özel alanına saygı sürecin temelidir.</p>\n'
                                        '<p>Çocuğa neden gideceğini anlatırken "cezalandırılma" çağrışımı yapan ifadelerden kaçınmak, onun görüşmelere daha rahat başlamasına yardım eder.</p>\n'
                                        '<h2>Süreç boyunca ebeveynlerle iletişim</h2>\n'
                                        '<p>Çocukla yapılan görüşmelerin yanında, belirli aralıklarla ebeveyn görüşmeleri de yapılır. Bu görüşmelerde çocuğun genel gidişatı paylaşılır ve evde neyin '
                                        'işe yarayabileceği birlikte konuşulur. Çocuğun ya da gencin görüşmede anlattığı her ayrıntı ebeveynle paylaşılmaz; ancak güvenliğini ilgilendiren bir durum '
                                        'varsa aile mutlaka bilgilendirilir. Bu denge ilk görüşmede hem aileye hem çocuğa açıkça anlatılır.</p>\n'
                                        '<p>Okulla iş birliği gerektiğinde, bunun hangi bilgilerle ve nasıl yapılacağı önce aileyle konuşulur; aile onayı olmadan okulla bilgi paylaşılmaz.</p>\n'
                                        '<h2>Hangi durumlarda başvuruluyor?</h2>\n'
                                        '<p>Ailelerin bizi aradığı durumlar çok çeşitlidir: Okula başlama ya da okul değişikliğinde uyum güçlüğü, kardeş doğumu sonrası değişen davranışlar, öfke '
                                        'nöbetleri, uyku ve ayrılma sorunları, sınav dönemlerinde yoğun kaygı, ekran kullanımı üzerine çatışmalar ya da ergenin aileyle iletişimi kesmesi. Bazen tek '
                                        'bir belirgin sorun yoktur; ebeveyn yalnızca çocuğundaki bir değişikliğin nedenini anlamak ister. Emin olamadığınız durumlarda bir ebeveyn görüşmesi, '
                                        'çocuğunuzun görüşmelere ihtiyacı olup olmadığını değerlendirmek için iyi bir başlangıçtır.</p>\n'
                                        '<p>Çocuk ve ergen danışmanlığının hangi durumlarda gerektiği ve kullanılan yöntemler için ayrıntılı rehber: <a '
                                        'href="https://www.psikologrojinnazik.com/cocuk-ergen-danismanligi/">Çocuk ve ergen danışmanlığı rehberi</a></p><p>Ailede bir kayıp yaşandıysa: <a '
                                        'href="/cocuklarda-yas-ve-kayip/">Çocuklarda yas ve kayıp: ebeveynler için rehber</a>.</p><p>Okullar için: <a href="/okul-veli-seminerleri/">veli ve öğretmen '
                                        'seminerleri</a>.</p>',
                                'sss': [('İlk görüşmeye çocuğumu da getirmeli miyim?',
                                         'Genellikle ilk görüşme yalnızca ebeveynlerle yapılır; çocukla tanışma görüşmeleri bundan sonra planlanır. Ergenlerde bu sıra durumun özelliğine göre '
                                         'değişebilir.'),
                                        ('Görüşme sırasında ben nerede beklerim?',
                                         'Çocuk hazır hissettiğinde ebeveyn bekleme alanında bekler. İlk görüşmelerde çocuğun rahat etmesi için bir süre odada kalmanız istenebilir.'),
                                        ('Ergen çocuğum gelmek istemiyorsa ne yapabilirim?',
                                         'Önce ebeveyn olarak siz görüşmeye başlayabilirsiniz. Gencin görüşmeye nasıl davet edileceği bu görüşmelerde birlikte planlanır.')],
                                'tarih': '2026-10-27'},
 '/cocuklarda-kaygi-ebeveyn-rehberi/': {'html': '<h2>Yaşa göre kaygı nasıl görünür?</h2>\n'
                                                '<ul>\n'
                                                '<li><b>Okul öncesi dönem:</b> Anne babadan ayrılırken ağlama, yabancılardan çekinme, karanlık ya da hayvan korkuları sık görülür.</li>\n'
                                                '<li><b>İlkokul dönemi:</b> Okulda başarısız olma, arkadaşlar tarafından dışlanma, ailesine bir şey olacağı ya da hastalanma endişeleri öne çıkabilir. '
                                                'Karın ağrısı ve baş ağrısı gibi bedensel yakınmalar kaygının dili olabilir.</li>\n'
                                                '<li><b>Ergenlik:</b> Sosyal kabul, görünüş, sınavlar ve gelecekle ilgili kaygılar artar. Ergen kaygısını öfke ya da geri çekilmeyle '
                                                'gösterebilir.</li>\n'
                                                '</ul>\n'
                                                '<h2>Güven vermek ile kaygıyı beslemek arasındaki ince çizgi</h2>\n'
                                                '<p>Kaygılı bir çocuğu rahatlatmak istemek çok doğaldır. Ancak çocuk aynı soruyu sürekli sorduğunda ve her seferinde uzun güvencelerle '
                                                'karşılaştığında, kaygı geçici olarak azalır ama kısa sürede geri gelir. Zamanla çocuk rahatlamak için ebeveynin güvencesine daha çok ihtiyaç duyar. '
                                                'Bunun yerine çocuğun duygusunu kabul eden kısa bir yanıt verip onu kendi baş etme yollarını denemeye teşvik etmek daha yararlıdır: "Endişelendiğini '
                                                'görüyorum. Geçen sefer ne yapmıştın, hatırlıyor musun?"</p>\n'
                                                '<h2>Kendi kaygınızın çocuğa yansıması</h2>\n'
                                                '<p>Çocuklar, ebeveynlerinin belirsiz durumlara nasıl tepki verdiğini yakından izler. Sık sık "dikkat et, düşersin" ya da "ya bir şey olursa" diyen '
                                                'bir ebeveyn, farkında olmadan dünyayı tehlikeli bir yer olarak tanımlayabilir. Kendi kaygılarınızı fark etmek ve çocuğunuzun yanında sakin bir model '
                                                'olmaya çalışmak, onun kaygısını yönetmesine de yardım eder. Kendi kaygınız sizi zorluyorsa bu konuda destek almak, çocuğunuza da dolaylı olarak iyi '
                                                'gelir.</p>\n'
                                                '<h2>Görüşmelerde neler yapılır?</h2>\n'
                                                '<p>İlk görüşme genellikle ebeveynlerle yapılır; kaygının ne zaman başladığı, hangi durumlarda arttığı ve ailenin nasıl tepki verdiği konuşulur. '
                                                'Ardından çocukla yaşına uygun oyun, çizim ya da sohbetle tanışma görüşmeleri yapılır. Çocuğa kaygısını tanımayı ve küçük adımlarla korktuğu '
                                                'durumlarla yüzleşmeyi öğreten çalışmalar planlanır; ebeveynlere de evde tutarlı biçimde uygulayabilecekleri öneriler verilir.</p>\n'
                                                '<h2>Okulla iş birliği</h2>\n'
                                                '<p>Kaygı çoğu zaman okulda da kendini gösterir: Sabah okula gitmek istememek, sınıfta söz almaktan kaçınmak, teneffüste yalnız kalmak ya da sık sık '
                                                'revire gitmek gibi. Öğretmenle ve okul rehberlik servisiyle iletişim kurmak, çocuğunuzun okulda nasıl göründüğünü anlamanıza ve evde yaptığınız '
                                                'çalışmaların okulda da desteklenmesine yardım eder.</p>\n'
                                                '<p>Okulla birlikte küçük ve ulaşılabilir hedefler belirlemek işe yarayabilir: Örneğin sınıfta haftada bir kez söz almak ya da teneffüste bir '
                                                'arkadaşla oyuna katılmak. Kaygılı çocuğu tamamen korumak yerine, desteklenerek zorlandığı durumlarla yüzleşmesine fırsat tanımak kaygıyla baş etme '
                                                'becerisini güçlendirir.</p><p>Ailede bir kayıp yaşandıysa: <a href="/cocuklarda-yas-ve-kayip/">Çocuklarda yas ve kayıp: ebeveynler için '
                                                'rehber</a>.</p>',
                                        'sss': [('Çocuğum her akşam aynı endişeyi soruyor, ne cevap vermeliyim?',
                                                 'Duygusunu kabul eden kısa ve sakin bir yanıt verin, ardından ona kendi baş etme yollarını hatırlatın. Her seferinde uzun açıklamalar yapmak, '
                                                 'kaygının döngüsünü güçlendirebilir.'),
                                                ('Kaygılı çocuğu okul gezisine göndermeli miyim?',
                                                 'Mümkünse göndermeniz önerilir. Önceden ne olacağını konuşmak, küçük bir plan yapmak ve çocuğu desteklemek, kaygıyla baş edebildiğini deneyimlemesine '
                                                 'yardım eder.')],
                                        'tarih': '2026-10-27'},
 '/cocuklarda-uyku-sorunlari/': {'html': '<h2>Yaşa göre uyku: neler beklenir?</h2>\n'
                                         '<p>Çocukların uyku ihtiyacı ve uyku alışkanlıkları yaşla birlikte değişir. Bu değişimi bilmek, neyin olağan neyin destek gerektiren bir durum olduğunu ayırt '
                                         'etmeyi kolaylaştırır.</p>\n'
                                         '<ul>\n'
                                         '<li><b>Okul öncesi dönem:</b> Gece uyanmaları, karanlık korkusu ve ebeveynin yanında uyuma isteği bu yaşlarda sık görülür. Hayal gücünün geliştiği bu '
                                         'dönemde canavar ya da hırsız korkuları da uykuya geçişi zorlaştırabilir.</li>\n'
                                         '<li><b>İlkokul dönemi:</b> Okul, arkadaş ilişkileri ve ödevle ilgili kaygılar yatma saatinde daha çok konuşulur. Çocuk gün içinde bastırdığı endişeleri '
                                         'yatakta dile getirebilir.</li>\n'
                                         '<li><b>Ergenlik:</b> Biyolojik saat doğal olarak geç saatlere kayar. Erken kalkma zorunluluğu, ekran kullanımı ve sınav temposu birleştiğinde kronik '
                                         'uykusuzluk oluşabilir.</li>\n'
                                         '</ul>\n'
                                         '<h2>Yatma saatindeki pazarlıklarla baş etmek</h2>\n'
                                         '<p>"Bir su daha", "bir masal daha" ya da "biraz daha kalsana" istekleri birçok evde her akşam tekrar eder. Bu istekler çoğu zaman ayrılmanın zorluğunu ya da '
                                         'günün sonunda ebeveynle daha fazla zaman geçirme ihtiyacını gösterir.</p>\n'
                                         '<ul>\n'
                                         '<li>Yatma rutinini önceden birlikte belirleyin ve sırasını resimli bir listeyle görünür kılın.</li>\n'
                                         '<li>Rutinin sonunda kısa ve öngörülebilir bir veda cümlesi kullanın; her akşam aynı olması güven verir.</li>\n'
                                         '<li>Gün içinde çocuğunuzla baş başa kısa bir zaman ayırmak, akşam bu ihtiyacın yatma saatine taşınmasını azaltabilir.</li>\n'
                                         '<li>Sınırı koruduğunuzda sakin ve kararlı kalın; öfkeli bir tartışma uykuya geçişi daha da zorlaştırır.</li>\n'
                                         '</ul>\n'
                                         '<h2>Uyku sorunu ailenin tamamını etkilediğinde</h2>\n'
                                         '<p>Uzun süren uyku sorunları yalnızca çocuğu değil, ebeveynlerin uykusunu, sabrını ve eşler arasındaki ilişkiyi de etkiler. Yorgun bir ebeveynin tutarlı '
                                         'kalması zorlaşır; bu da sorunun sürmesine katkıda bulunabilir. Ebeveynlerin dönüşümlü olarak sorumluluk alması ve kendi dinlenmelerine de alan açması bu '
                                         'nedenle önemlidir.</p>\n'
                                         '<h2>Uyku sorunuyla başvurduğunuzda görüşmeler nasıl ilerler?</h2>\n'
                                         '<p>İlk görüşmede çocuğunuzun uyku düzeni, akşam rutini, gün içindeki yaşantısı ve son dönemde ailede yaşanan değişiklikler konuşulur. Birkaç hafta boyunca '
                                         'tutulan basit bir uyku günlüğü örüntüleri görmeyi kolaylaştırır. Ardından aileye uygun, küçük ve uygulanabilir adımlar planlanır; çocuğun yaşına göre oyun '
                                         'ya da çizim yoluyla duyguları anlamaya yönelik görüşmeler de yapılabilir. Horlama, nefes durması ya da sık bedensel yakınmalar varsa önce bir çocuk '
                                         'doktoruna başvurmanız önerilir.</p>\n'
                                         '<h2>Gündüz düzeninin geceye etkisi</h2>\n'
                                         '<p>Gece uykusu, gün içinde olanlardan bağımsız değildir. Gün boyunca yeterince hareket etmeyen, dışarıda vakit geçirmeyen ya da öğleden sonra geç saatte '
                                         'uzun uyuyan çocuk akşam uykuya dalmakta zorlanabilir. Akşam yemeğinin çok geç ya da çok ağır olması, yatmadan hemen önce heyecanlı oyunlar ve kafeinli '
                                         'içecekler de uykuya geçişi geciktirir. Hafta sonları kalkış saatinin hafta içine göre çok kaymaması, pazartesi sabahlarının daha kolay geçmesini '
                                         'sağlar.</p>\n'
                                         '<p>Okul döneminin başlangıcı, tatil dönüşleri ve saat değişiklikleri gibi geçiş zamanlarında uyku düzeni bozulabilir. Bu dönemlerde yatma saatini birkaç gün '
                                         'içinde azar azar öne almak, ani değişikliklere göre çocuğun uyum sağlamasını kolaylaştırır.</p>',
                                 'sss': [('Çocuğum gece sık sık bizim yatağımıza geliyor, ne yapmalıyım?',
                                          'Önce bunun yeni başlayan bir durum mu, yoksa uzun süredir mi devam ettiğine bakın. Çocuğunuzu sakin bir şekilde kendi yatağına geri götürmek ve bunu '
                                          'tutarlı biçimde tekrarlamak çoğu zaman işe yarar; ailede yakın zamanda bir değişiklik olduysa bunu da konuşmak gerekir.'),
                                         ('Ergen çocuğum gece geç saate kadar uyumuyor, normal mi?',
                                          'Ergenlikte biyolojik saatin geç saatlere kayması olağandır. Yine de okul performansı, ruh hâli ya da günlük işlevler etkileniyorsa ekran kullanımı ve akşam '
                                          'düzeni birlikte gözden geçirilmeli, gerekirse destek alınmalıdır.'),
                                         ('Uyku günlüğünde neleri not etmeliyim?',
                                          'Yatma ve uykuya dalma saatini, gece uyanmaları, sabah kalkış saatini, gündüz uykularını ve o gün yaşanan dikkat çekici olayları kısaca not etmeniz '
                                          'yeterlidir.')],
                                 'tarih': '2026-10-27'},
 '/cocuklarda-yas-ve-kayip/': {'html': '<h2>Yaşa göre çocukların ölümü anlaması</h2>\n'
                                       '<p>Çocukların ölümü nasıl anladığı yaşlarına göre değişir. Bunu bilmek, sorularına uygun yanıtlar vermenize yardımcı olur.</p>\n'
                                       '<ul>\n'
                                       '<li><b>Okul öncesi dönem:</b> Ölümün kalıcı olduğunu kavramak zordur. "Dedem ne zaman geri gelecek?" sorusu birçok kez sorulabilir. Sabırla ve aynı sade '
                                       'cümlelerle yanıt vermek önemlidir.</li>\n'
                                       '<li><b>İlkokul dönemi:</b> Ölümün kalıcı olduğu anlaşılmaya başlar; çocuk ayrıntılar hakkında sorular sorabilir ve kendisinin ya da anne babasının ölümünden '
                                       'korkabilir.</li>\n'
                                       '<li><b>Ergenlik:</b> Kaybı yetişkine yakın biçimde anlar ama duygularını aileyle değil, arkadaşlarıyla paylaşmayı tercih edebilir. Öfke, geri çekilme ya da '
                                       'her şey yolundaymış gibi davranma görülebilir.</li>\n'
                                       '</ul>\n'
                                       '<h2>Evcil hayvan kaybı ve diğer kayıplar</h2>\n'
                                       '<p>Çocuklar için kayıp yalnızca bir yakının ölümü değildir. Bir evcil hayvanın ölümü, taşınma, okul değiştirme, yakın bir arkadaşın uzağa gitmesi ya da '
                                       'ebeveynlerin ayrılığı da yas tepkilerine yol açabilir. Evcil hayvan kaybı çoğu zaman çocuğun ölümle ilk karşılaşmasıdır; bu kaybı küçümsemeden konuşmak, '
                                       'ileride yaşanacak kayıplarla baş etmeyi de kolaylaştırır.</p>\n'
                                       '<h2>Okul ve öğretmenle iş birliği</h2>\n'
                                       '<p>Yas, çocuğun okuldaki dikkatini, arkadaş ilişkilerini ve ders başarısını geçici olarak etkileyebilir. Öğretmeni bilgilendirmek, çocuğun okulda zorlandığı '
                                       'anlarda anlayışla karşılanmasını sağlar. Çocuğunuzla birlikte, sınıfta ne kadarının bilinmesini istediğine karar verebilirsiniz. Özel günler, anneler ya da '
                                       'babalar günü gibi etkinlikler öncesinde öğretmenle konuşmak da zor anların önceden düşünülmesine yardım eder.</p>\n'
                                       '<h2>Ebeveyn de yas tutarken</h2>\n'
                                       '<p>Çocuğunuzun yasına eşlik ederken siz de aynı kaybın yasını tutuyor olabilirsiniz. Çocuğun yanında hiç ağlamamaya çalışmak gerekmez; duygularınızı sade bir '
                                       'dille paylaşmak, çocuğa üzülmenin doğal olduğunu gösterir. Ancak kendi yasınız sizi çok zorluyorsa yakınlarınızdan ya da bir uzmandan destek almak, çocuğunuza '
                                       'eşlik edebilmeniz için de önemlidir. Çocukla yapılan görüşmelerde yaşa göre oyun, çizim ve hikâyeler kullanılır; ebeveynlerle ayrıca görüşülerek evde nasıl '
                                       'destek olunabileceği birlikte planlanır.</p>\n'
                                       '<h2>Yasın ilk haftalarında ev düzeni</h2>\n'
                                       '<p>Kayıptan sonra evdeki düzen çoğu zaman altüst olur: Misafirler gelir, ritüeller yapılır, yetişkinler yorgun ve üzgündür. Çocuklar için bu belirsizlik '
                                       'dönemi ayrıca zorlayıcıdır. Yatma saati, okul ve yemek düzeni gibi gündelik rutinleri olabildiğince korumak, çocuğa hayatın devam ettiği ve güvende olduğu '
                                       'duygusunu verir.</p>\n'
                                       '<p>Çocuğa kaybedilen kişiyle ilgili bir anı kutusu hazırlamak, fotoğraflara birlikte bakmak, bir resim çizmek ya da mektup yazmak duygularını ifade etmesine '
                                       'yardım edebilir. Çocuğun oyunlarında ölümü ya da cenazeyi canlandırması da yası anlamlandırmanın bir yolu olabilir; bu oyunlar genellikle endişe verici '
                                       'değildir.</p>',
                               'sss': [('Çocuğum kaybı hiç sormuyor, bu iyi bir işaret mi?',
                                        'Her zaman değil. Bazı çocuklar ailenin üzülmesini istemediği için sormaz. Ara ara konuyu nazikçe açmak ve sorularına açık olduğunuzu göstermek, duygularını '
                                        'paylaşmasını kolaylaştırır.'),
                                       ('Evcil hayvanımız öldü, yeni bir hayvan almalı mıyız?',
                                        'Hemen yeni bir hayvan almak, kaybın yasını yaşamayı zorlaştırabilir. Önce çocuğun üzüntüsünü konuşmasına zaman tanımak, kararı daha sonra birlikte vermek '
                                        'genellikle daha uygundur.'),
                                       ('Öğretmene kaybı anlatmalı mıyım?',
                                        'Evet, kısaca bilgi vermeniz önerilir. Böylece öğretmen çocuktaki dikkat dağınıklığı ya da duygusal değişiklikleri anlayışla karşılayabilir.')],
                               'tarih': '2026-10-27'},
 '/eryaman-psikolog/': {'html': "<h2>Yetişkinlerle bireysel görüşmeler</h2>\n"
                                '<p>Kaygı, stres, uyku sorunları, kendine güvensizlik ya da yaşamda bir dönüm noktasında hissedilen belirsizlik, bireysel görüşmelerde sık konuşulan konulardır. '
                                'Düzenli görüşmeler, neyin sizi zorladığını anlamanıza ve günlük hayatta işe yarayacak yeni yollar denemenize alan açar. Bireysel görüşmeler yüz yüze ya da online '
                                'yapılabilir; ilk görüşmede size uygun düzeni birlikte belirleriz.</p>\n'
                                '<p>Görüşmelere başlamak için yaşadığınız zorluğun "yeterince büyük" olmasını beklemeniz gerekmez.</p>\n'
                                "<h2>Düzenli görüşme planlamak</h2>\n"
                                "<p>Eryaman'dan gelen danışanlarımız için en önemli konu, görüşmeleri günlük düzene uygun ve sürdürülebilir biçimde planlamak. Terapide düzenlilik önemli olduğu için "
                                'ilk görüşmede size en uygun gün ve saati birlikte belirliyoruz. Görüşmeler Pazartesi – Pazar 09:00 – 22:00 arasında yapılır ve ofisimizde ücretsiz otopark '
                                'bulunur.</p>\n'
                                '<ul>\n'
                                '<li><b>Yüz yüze ve online görüşmeyi birleştirin:</b> Bazı haftalar yüz yüze, bazı haftalar online görüşmek mümkündür.</li>\n'
                                '<li><b>Cumartesi saatlerini değerlendirin:</b> Hafta içi yoğun çalışanlar için cumartesi randevuları uygun olabilir.</li>\n'
                                '<li><b>Ön görüşmeyi online yapın:</b> Özellikle ebeveyn ön görüşmeleri online planlanabilir.</li>\n'
                                '</ul>\n'
                                "<h2>Ailelerin sık sorduğu konular</h2>\n"
                                "<p>Eryaman'dan başvuran aileler çoğu zaman ergenlik dönemindeki iletişim sorunları, okul motivasyonu, ekran kullanımı ve kardeş ilişkileri hakkında destek arıyor. "
                                'Çiftler ise günlük sorumluluklar arasında birbirine zaman ayıramamaktan ve ilişkinin yalnızca yapılacak işler etrafında dönmesinden söz ediyor. Bu konular, küçük '
                                'adımlarla ve düzenli görüşmelerle ele alınabilir.</p>\n'
                                '<h2>Ergenle konuşmak zorlaştığında</h2>\n'
                                '<p>Ergenlik döneminde gencin kendi odasına çekilmesi, az konuşması ya da aileyle tartışması sık görülür. Bu davranışlar her zaman bir sorun işareti değildir; ancak '
                                'uzun süren içe kapanma, okuldan uzaklaşma ya da belirgin duygu değişiklikleri destek almayı gerektirebilir. Ergen görüşmelerinde önce ebeveynle bir ön görüşme '
                                'yapılır, ardından gençle ayrı görüşmeler planlanır.</p>\n'
                                '<h2>Çiftler için ortak zaman</h2>\n'
                                '<p>Aynı evde yaşamak, birlikte vakit geçirmekle aynı şey değildir. Çift görüşmelerinde iletişimi yeniden kurmak, ihtiyaçları suçlamadan ifade etmek ve ilişkiye küçük '
                                'ama düzenli zaman ayırmak üzerine çalışılır. Çift görüşmeleri genellikle yüz yüze yapılır; ihtiyaca göre online görüşme de planlanabilir.</p>',
                        'sss': [("Eryaman'dan haftalık görüşmeye gelmek zor olursa ne yapabilirim?",
                                 'Görüşmelerin bir kısmını online yapabilir ya da sıklığı ihtiyacınıza göre birlikte düzenleyebiliriz.'),
                                ('Ergen çocuğum gelmek istemiyor, önce ben gelebilir miyim?', 'Evet. Ebeveynle yapılan ön görüşme, gence nasıl yaklaşılacağını planlamak için iyi bir başlangıçtır.'),
                                ('Çift görüşmeleri online yapılabilir mi?', 'Genellikle yüz yüze tercih edilir; ancak gerektiğinde çift görüşmeleri online da planlanabilir.')],
                        'tarih': '2026-10-27'},
 '/evlilik-oncesi-danismanlik/': {'html': '<h2>Evlilik öncesi görüşmelere ne zaman başlamalı?</h2>\n'
                                          '<p>Evlilik öncesi görüşmeler için ideal zaman, düğün telaşının en yoğun olduğu son haftalar değil, karar verilmiş ama hazırlıkların henüz başladığı '
                                          'dönemdir. Bu dönemde çiftler hem birbirlerinin beklentilerini konuşmaya daha açık olur hem de konuşulanları günlük hayatta denemek için zaman bulur. '
                                          'Nişanlılık süreci kısa olan çiftler için de birkaç görüşme, önemli konuları masaya yatırmak için değerli bir fırsattır.</p>\n'
                                          "<p>Görüşmeler Konutkent'teki ofisimizde, iki tarafın birlikte katılımıyla yapılır. Çalışan çiftlerin ortak zamanı sınırlı olduğu için akşam ve cumartesi "
                                          'saatleri sık tercih edilir; görüşmeler pazartesiden pazara 09:00 – 22:00 arasında planlanabilir. Taraflardan biri farklı bir şehirdeyse görüşmeler '
                                          'online da yapılabilir.</p>\n'
                                          '<h2>Görüşmelere hazırlanırken konuşabileceğiniz sorular</h2>\n'
                                          '<p>Görüşmeler için bir hazırlık zorunlu değildir; yine de çiftlerin kendi aralarında düşünmeye başlayabileceği bazı sorular süreci verimli kılar:</p>\n'
                                          '<ul>\n'
                                          '<li>Evlilikten en çok ne bekliyorum, en çok neyden endişe ediyorum?</li>\n'
                                          '<li>Kendi ailemde tartışmalar nasıl çözülürdü ve ben bundan neyi sürdürmek, neyi değiştirmek isterim?</li>\n'
                                          '<li>Ev işleri, para ve aileyle geçirilecek zaman konusunda kafamdaki tablo ne?</li>\n'
                                          '<li>Kırıldığımda ne yaparım: susar mıyım, uzaklaşır mıyım, hemen konuşmak mı isterim?</li>\n'
                                          '</ul>\n'
                                          '<p>Bu soruların doğru ya da yanlış cevabı yoktur. Amaç, farklılıkları erken fark edip onları konuşulabilir hâle getirmektir.</p>\n'
                                          '<h2>Görüşmeler sırasında ve sonrasında</h2>\n'
                                          '<p>Evlilik öncesi görüşmeler bir "uygunluk sınavı" değildir; kimse not almaz, kimse haklı ya da haksız ilan edilmez. Görüşmelerde zaman zaman çiftlerin hiç '
                                          'konuşmadığı bir konunun açıldığını görürüz; bu bir sorun işareti değil, tam da bu görüşmelerin amacıdır. Görüşmeler sona erdikten sonra evliliğin ilk '
                                          'yılında bir ya da birkaç izleme görüşmesi yapmak da isteyen çiftler için bir seçenektir.</p>\n'
                                          '<h2>Farklı durumlardaki çiftler için</h2>\n'
                                          '<p>Evlilik öncesi görüşmelere başvuran çiftlerin durumu birbirinden farklıdır. Uzun süredir birlikte olup evlilik kararı alan çiftler, kısa bir '
                                          'tanışıklığın ardından evlenmeye karar verenler, ikinci evliliğini yapacak ve çocuklu bir aile kuracak olanlar, farklı şehir ya da kültürlerden gelen '
                                          'çiftler ve evlilikten sonra başka bir şehre ya da ülkeye taşınacak olanlar bunlardan bazılarıdır. Her durumda konuşulması gereken başlıklar farklılaşır; '
                                          'görüşmeler çiftin kendi gündemine göre şekillenir.</p>\n'
                                          '<p>Evlilik öncesi danışmanlıkta ele alınan konular ve sürecin ayrıntıları için rehber: <a '
                                          'href="https://www.psikologrojinnazik.com/evlilik-oncesi-danismanlik/">Evlilik öncesi danışmanlık hakkında bilmeniz gerekenler</a></p>',
                                  'sss': [('Evlilik öncesi danışmanlık kaç görüşme sürer?', 'Görüşme sayısı çiftin ihtiyacına göre değişir ve ilk görüşmede birlikte planlanır.'),
                                          ('Aramızda ciddi bir sorun yok, yine de gelmemiz anlamlı mı?',
                                           'Evet. Bu görüşmeler sorun çözmekten çok, beklentileri ve iletişim biçimlerini evlilik başlamadan konuşmak için yapılır.'),
                                          ('Partnerim başka bir şehirde yaşıyor, nasıl görüşebiliriz?',
                                           'Görüşmeler online da yapılabilir; mümkün olduğunda bazı görüşmelerin yüz yüze yapılması da planlanabilir.')],
                                  'tarih': '2026-10-27'},
 '/evlilikte-iletisim-sorunlari/': {'html': '<h2>Tartışmalar neden hep aynı yere çıkar?</h2>\n'
                                            '<p>Birçok çift farklı konularda tartıştıklarını düşünür; oysa yakından bakıldığında tartışmaların çoğu aynı döngüyü izler. Biri eleştirir ya da ısrar '
                                            'eder, diğeri savunmaya geçer ya da susup uzaklaşır. Israr eden taraf duyulmadığını hissettikçe sesini yükseltir, uzaklaşan taraf baskı hissettikçe daha '
                                            'da geri çekilir. Bu döngüyü fark etmek, "kim haklı?" sorusundan "bu döngüden nasıl çıkarız?" sorusuna geçmenin ilk adımıdır.</p>\n'
                                            '<h2>Gündelik hayatta iletişimi yıpratan küçük alışkanlıklar</h2>\n'
                                            '<ul>\n'
                                            '<li><b>Konuşurken telefona bakmak:</b> Karşı tarafa önemsenmediği mesajını verir.</li>\n'
                                            '<li><b>"Sen hep…", "Sen hiç…" cümleleri:</b> Tek bir davranışı kişiliğe genelleştirir ve savunmayı artırır.</li>\n'
                                            '<li><b>Konuyu geçmişe taşımak:</b> Bugünkü sorun yerine eski kırgınlıkların hesabı yapılır.</li>\n'
                                            '<li><b>Yalnızca sorun olduğunda konuşmak:</b> İletişim zamanla yalnızca görev ve şikâyetten ibaret hâle gelir.</li>\n'
                                            '<li><b>Mesajla tartışmak:</b> Ses tonu ve yüz ifadesi olmadan yanlış anlaşılma kolaylaşır.</li>\n'
                                            '</ul>\n'
                                            '<h2>Zor bir konuyu açmadan önce</h2>\n'
                                            '<p>Önemli konular yorgunken, aç karnına, çocukların yanında ya da kapıdan çıkarken açıldığında tartışmaya dönüşme olasılığı artar. Eşinize "Seninle bir '
                                            'konuyu konuşmak istiyorum, ne zaman uygun olur?" diye sormak, konuşmaya hazırlıklı başlamanızı sağlar. Konuşmaya bir eleştiriyle değil, kendi duygunuz ve '
                                            'ihtiyacınızla başlamak, karşı tarafın dinleme olasılığını artırır. Tartışma kontrolden çıkıyorsa bir mola vermek ve belirli bir süre sonra konuşmaya geri '
                                            'dönmek üzere anlaşmak işe yarayabilir.</p>\n'
                                            '<h2>Çift görüşmeleri nasıl ilerler?</h2>\n'
                                            '<p>İlk görüşmede ilişkinin geçmişi, sorunların ne zaman başladığı ve iki tarafın beklentileri dinlenir. Gerekirse eşlerle ayrı ayrı da görüşülür. Sonraki '
                                            'görüşmelerde tartışma döngüleri birlikte incelenir; seans aralarında denenecek küçük iletişim adımları belirlenir. Amaç bir tarafı haklı çıkarmak değil, '
                                            'iki kişinin birbirini daha iyi anlayabileceği bir dil bulmaktır. İlişkide fiziksel ya da yoğun psikolojik şiddet varsa önce güvenliğin sağlanması '
                                            "gerekir; acil durumlarda 112'yi arayın.</p>\n"
                                            '<h2>Onarım girişimlerini fark etmek</h2>\n'
                                            '<p>Her çift tartışır; ilişkiyi koruyan şey tartışmanın hiç olmaması değil, tartışmadan sonra yeniden yakınlaşabilmektir. Bir şaka yapmak, "haklısın, '
                                            'burada abarttım" demek, bir çay koymak ya da elini tutmak gibi küçük hareketler onarım girişimleridir. Bu girişimler fark edilip karşılık bulduğunda '
                                            'kırgınlık birikmez.</p>\n'
                                            '<p>Uzun süredir zorlanan çiftlerde bu girişimler çoğu zaman görülmez ya da reddedilir. Eşinizin barışmak için yaptığı küçük adımları fark etmeye çalışmak '
                                            've onlara karşılık vermek, ilişkideki havayı zamanla değiştirebilir. Günlük hayatta birbirinize küçük ilgiler göstermek ve olumlu şeyleri de dile '
                                            'getirmek, zor konuşmaların daha güvenli bir zeminde yapılmasını sağlar.</p>',
                                    'sss': [('Her tartışmada eşim susup odadan çıkıyor, ne yapmalıyım?',
                                             'Geri çekilme çoğu zaman yoğun duygudan korunma yoludur. Sakin bir zamanda bunu konuşup tartışma sırasında mola vermek ve belirli bir süre sonra geri '
                                             'dönmek üzere anlaşmak, iki taraf için de daha güvenli bir yol olabilir.'),
                                            ('Çocuklarımızın önünde tartışmak onlara zarar verir mi?',
                                             'Sakin biçimde yürütülen ve çözümle biten fikir ayrılıkları çocuklar için öğretici bile olabilir. Ancak bağırma, aşağılama ve çözümsüz kalan sık '
                                             'tartışmalar çocukları olumsuz etkiler; bu konuşmaları çocukların olmadığı bir zamana bırakmak daha uygundur.'),
                                            ('Çift görüşmeleri ne sıklıkla yapılır?',
                                             'Görüşme sıklığı çiftin ihtiyacına göre belirlenir; başlangıçta genellikle düzenli aralıklarla planlanır ve ilerleyen süreçte aralar açılabilir.')],
                                    'tarih': '2026-10-27'},
 '/ilk-terapi-seansi-rehberi/': {'html': '<h2>İlk seanstan önceki gece: kaygı normaldir</h2>\n'
                                         '<p>İlk görüşmeden önce gergin hissetmek, ne anlatacağınızı düşünüp durmak ya da randevuyu iptal etmeyi aklınızdan geçirmek çok yaygındır. Bu kaygı, yeni ve '
                                         'kişisel bir adım attığınızı gösterir. Görüşmeye "doğru" bir şekilde hazırlanmanız gerekmez; gergin olduğunuzu söylemek de görüşmenin doğal bir başlangıcı '
                                         'olabilir.</p>\n'
                                         '<h2>İlk seansta sorabileceğiniz sorular</h2>\n'
                                         '<p>İlk görüşme yalnızca psikoloğun sizi tanıdığı bir görüşme değildir; sizin de psikoloğunuzu ve çalışma biçimini tanımanız için bir fırsattır. Şu soruları '
                                         'sormakta özgürsünüz:</p>\n'
                                         '<ul>\n'
                                         '<li>Benim yaşadıklarıma benzer konularda nasıl çalışıyorsunuz?</li>\n'
                                         '<li>Görüşmeler hangi sıklıkta ve ne kadar süre planlanır?</li>\n'
                                         '<li>Seans aralarında yapmam gereken çalışmalar olacak mı?</li>\n'
                                         '<li>Gizlilik hangi durumlarda sınırlanabilir?</li>\n'
                                         '<li>İlerlemeyi birlikte nasıl değerlendireceğiz?</li>\n'
                                         '</ul>\n'
                                         '<h2>İlk seanstan sonra neler hissedebilirsiniz?</h2>\n'
                                         '<p>İlk görüşmenin ardından bazı kişiler hafiflemiş hisseder, bazıları ise yorgun ya da duygusal olarak hassas hissedebilir. Uzun süredir konuşulmayan '
                                         'konuların dile getirilmesi bu tepkileri doğurabilir. Görüşmeden sonra kendinize biraz zaman ayırmak, hemen yoğun bir işe geçmemek iyi gelebilir. Aklınıza '
                                         'takılan düşünceleri not alıp bir sonraki görüşmeye taşıyabilirsiniz.</p>\n'
                                         '<h2>Psikoloğunuzla uyum sağlayamadığınızı hissederseniz</h2>\n'
                                         '<p>Terapötik ilişkide kendinizi rahat hissetmeniz önemlidir. İlk birkaç görüşmeden sonra anlaşılmadığınızı ya da rahat edemediğinizi düşünüyorsanız bunu '
                                         'psikoloğunuzla açıkça konuşabilirsiniz. Bu konuşma çoğu zaman süreci güçlendirir; gerekirse farklı bir yaklaşım ya da farklı bir uzman birlikte '
                                         'değerlendirilebilir. Bunu dile getirmek kaba ya da saygısız bir davranış değildir.</p>\n'
                                         '<h2>Terapiden ne beklememelisiniz?</h2>\n'
                                         '<p>Terapiyle ilgili bazı beklentiler sürecin yanlış anlaşılmasına yol açabilir. Psikolog size ne yapmanız gerektiğini söyleyen biri değildir; birlikte '
                                         'düşünür, farklı bakış açıları sunar ve kararlarınızı kendiniz vermenize yardım eder. Değişim genellikle tek bir görüşmede değil, zaman içinde ve küçük '
                                         'adımlarla gerçekleşir.</p>\n'
                                         '<p>Bazı görüşmelerden sonra kendinizi daha iyi, bazılarından sonra ise daha düşünceli ya da duygusal hissedebilirsiniz. Bu dalgalanma sürecin olağan bir '
                                         'parçasıdır. Görüşmelerden neler beklediğinizi ve süreçte nasıl hissettiğinizi psikoloğunuzla düzenli olarak konuşmak, çalışmanın size uygun ilerlemesini '
                                         'sağlar.</p>',
                                 'sss': [('İlk seansta ağlarsam ne olur?',
                                          'Ağlamak görüşmelerde çok sık yaşanan, tamamen doğal bir tepkidir. Kendinizi tutmak zorunda değilsiniz; bu duyguların güvenli bir ortamda ifade edilmesi '
                                          'görüşmenin bir parçasıdır.'),
                                         ('İlk seanstan sonra devam edip etmeyeceğime nasıl karar veririm?',
                                          'Kendinizi ne kadar rahat hissettiğinize, anlaşıldığınızı düşünüp düşünmediğinize ve önerilen yol haritasının size uygun gelip gelmediğine bakabilirsiniz. '
                                          'Bu kararı vermek için birkaç görüşmeye ihtiyaç duymanız da olağandır.')],
                                 'tarih': '2026-10-27'},
 '/incek-psikolog/': {'html': "<h2>İncek'te taşınma sonrası uyum</h2>\n"
                              "<p>İncek'e yeni taşınan aileler için ilk aylar hem heyecan hem de yorgunluk getirebilir. Çocuklar için yeni okul, yeni arkadaşlar ve değişen ev düzeni; yetişkinler "
                              'için ise uzayan yollar, yeni komşuluk ilişkileri ve değişen günlük rutinler uyum gerektirir. Bu süreçte çocuklarda geçici uyku sorunları, huzursuzluk ya da içe kapanma '
                              'görülebilir. Çoğu zaman bu tepkiler zamanla azalır; uzun sürdüğünde ise aileyle birlikte değerlendirmek faydalı olur.</p>\n'
                              "<h2>İncek'te çocuklu aileler için destek</h2>\n"
                              "<p>İncek'te yaşayan ailelerin önemli bir kısmı küçük ve okul çağındaki çocuklarla birlikte yaşıyor. Bu dönemde ebeveynlerin en sık sorduğu sorular; çocuğun okula ve "
                              'yeni çevreye uyumu, uyku ve yeme düzeni, öfke nöbetleri, kardeş kıskançlığı ve ekran kullanımı etrafında şekilleniyor. Çocuğun davranışlarındaki değişim, çoğu zaman '
                              'yaşamındaki bir değişimin dışa yansıması olabilir.</p>\n'
                              '<p>Çocukla çalışırken aile her zaman sürecin bir parçasıdır. Ebeveynlerle yapılan görüşmeler, evde neyin işe yaradığını ve neyin zorlandığını birlikte anlamaya yardım '
                              'eder.</p>\n'
                              '<h2>Uzak hissettiğinizde düzenli görüşmeyi sürdürmek</h2>\n'
                              "<p>İncek'ten gelen aileler için görüşme günlerini okul ve kurs programlarıyla uyumlu planlamak önemli. Görüşmeler Pazartesi – Pazar 09:00 – 22:00 arasında "
                              'yapılabildiği için hafta içi okul dönüşü ya da cumartesi saatleri sık tercih ediliyor. Ofisimizde ücretsiz otopark bulunur.</p>\n'
                              '<ul>\n'
                              '<li><b>Çocuk görüşmeleri:</b> Çocuğun yüz yüze gelmesi genellikle daha uygundur; oyun ve etkinlik temelli çalışmalar ofiste yapılır.</li>\n'
                              '<li><b>Ebeveyn görüşmeleri:</b> Ebeveynlerle yapılan bazı görüşmeler, gelmenin zor olduğu haftalarda online planlanabilir.</li>\n'
                              '</ul>\n'
                              '<h2>Çocuğunuzu ilk görüşmeye hazırlamak</h2>\n'
                              '<p>Çocuğa psikoloğa gideceğini anlatırken sakin ve dürüst olmak önemlidir. "Duyguları anlamaya yardım eden biriyle tanışacağız, oyun oynayıp konuşacağız" gibi basit '
                              'bir açıklama çoğu çocuk için yeterlidir. Görüşmeyi ceza ya da tehdit gibi sunmaktan kaçınmak, çocuğun sürece güvenle başlamasını kolaylaştırır.</p>\n'
                              '<h2>Ebeveynlerin kendi ihtiyaçları</h2>\n'
                              '<p>Çocukla ilgili bir zorluk yaşanırken ebeveynler de yorulabilir, kendini suçlayabilir ya da eşiyle farklı düşünebilir. Bu duyguları konuşmak, çocuğa yaklaşımı da '
                              'olumlu etkiler. Ebeveynler kendileri için de bireysel ya da çift görüşmesi alabilir.</p>',
                      'sss': [('Çocuğum görüşmeye gelmek istemezse ne yapmalıyım?',
                               'Önce ebeveyn olarak siz gelebilirsiniz. Çocuğun çekincelerini nasıl ele alacağınızı birlikte konuşur, ilk görüşmeyi ona uygun biçimde planlarız.'),
                              ("İncek'ten gelen aileler için ebeveyn görüşmeleri online olabilir mi?",
                               'Evet. Ebeveynlerle yapılan bazı görüşmeler online planlanabilir; çocukla yapılan görüşmelerin ise genellikle yüz yüze olması tercih edilir.'),
                              ('Kardeşler birlikte görüşmeye gelebilir mi?',
                               'İhtiyaca göre değişir. İlk görüşmede ailenin durumu değerlendirilir ve görüşmelerin kimlerle yapılacağı birlikte belirlenir.')],
                      'tarih': '2026-10-27'},
 '/is-stresi-ve-tukenmislik/': {'html': '<h2>İşten sonra kapanmayan zihin</h2>\n'
                                        '<p>Mesai bittiği hâlde e-postaları kontrol etmek, akşam yemeğinde yarınki toplantıyı düşünmek ya da gece uyanıp yapılacakları sıralamak, iş stresinin günlük '
                                        'hayata ne kadar sızdığını gösterir. Zihnin işten ayrılamaması, dinlenme zamanını da dinlendirici olmaktan çıkarır.</p>\n'
                                        '<ul>\n'
                                        '<li><b>Bir kapanış ritüeli belirleyin:</b> Günün sonunda ertesi günün listesini yazıp bilgisayarı kapatmak, zihne "bugün bitti" mesajı verir.</li>\n'
                                        '<li><b>Bildirimleri sınırlayın:</b> Mümkünse akşam saatlerinde iş uygulamalarının bildirimlerini kapatın.</li>\n'
                                        '<li><b>Geçiş zamanı yaratın:</b> Eve dönüş yolunu kısa bir yürüyüş ya da müzikle bir ara alan olarak kullanabilirsiniz.</li>\n'
                                        '</ul>\n'
                                        '<h2>Evden çalışanlarda tükenmişlik</h2>\n'
                                        '<p>Evden ya da karma düzende çalışmak esneklik sağlasa da işle ev arasındaki sınırları bulanıklaştırabilir. Mutfak masasının hem ofis hem yemek alanı olması, '
                                        'mesai saatlerinin uzaması ve iş arkadaşlarıyla yüz yüze temasın azalması yalnızlık ve yorgunluğu artırabilir. Ayrı bir çalışma köşesi belirlemek, sabah ve '
                                        'akşam için sabit başlangıç ve bitiş saatleri koymak ve gün içinde kısa aralar vermek bu yükü hafifletebilir.</p>\n'
                                        '<h2>İş yerinde sınır koymak</h2>\n'
                                        '<p>Tükenmişlik çoğu zaman yalnızca iş yükünden değil, sürekli "evet" demekten de beslenir. Her talebi kabul etmek kısa vadede sorunsuz görünse de zamanla '
                                        'öfke, yorgunluk ve değersizlik duygusuna dönüşebilir. Önceliklerinizi yöneticinizle netleştirmek, bir işi kabul etmeden önce zaman istemek ve gerçekçi teslim '
                                        'tarihleri önermek sınır koymanın pratik yollarıdır. Sınır koymakta zorlanıyorsanız bunun arkasındaki düşünceleri, örneğin "hayır dersem değersiz görülürüm" '
                                        'inancını görüşmelerde ele almak mümkündür.</p>\n'
                                        '<h2>Ailenizin fark edebileceği işaretler</h2>\n'
                                        '<p>Tükenmişlik bazen kişinin kendisinden önce yakınları tarafından fark edilir. Sürekli gergin olmak, eskiden keyif alınan şeylere ilgisizlik, küçük '
                                        'konularda öfkelenmek, hafta sonlarını yalnızca uyuyarak geçirmek ya da aileyle vakit geçirirken aklın hep işte olması dikkat edilmesi gereken işaretlerdir. '
                                        'Bu değişiklikleri suçlamadan, merak ederek konuşmak destek almanın ilk adımı olabilir.</p>\n'
                                        '<h2>Dinlenmeyi yeniden öğrenmek</h2>\n'
                                        '<p>Uzun süre yoğun tempoda çalışan kişiler için dinlenmek bile bir görev gibi gelebilir. Boş zamanda telefonda gezinmek ya da diziden diziye geçmek kısa '
                                        'süreli bir uyuşma sağlar ama gerçek bir dinlenme hissi vermeyebilir. Dinlendirici etkinlikler kişiden kişiye değişir: Doğada yürümek, bir arkadaşla sohbet '
                                        'etmek, el işiyle uğraşmak ya da müzik dinlemek gibi.</p>\n'
                                        '<p>Hafta içinde kısa da olsa iş dışı bir etkinliğe düzenli zaman ayırmak, hafta sonunu yalnızca yorgunluğu atmakla geçirmekten daha koruyucudur. Uyku '
                                        'düzenini korumak, düzenli yemek yemek ve gün içinde hareket etmek de stres karşısındaki dayanıklılığı destekler.</p>',
                                'sss': [('Tatile çıkmak tükenmişliği geçirir mi?',
                                         'Tatil kısa süreli bir rahatlama sağlayabilir; ancak tükenmişliğe yol açan iş düzeni değişmezse yorgunluk genellikle kısa sürede geri döner. Kalıcı '
                                         'değişiklik için gündelik alışkanlıkları ve sınırları da gözden geçirmek gerekir.'),
                                        ('İşimi değiştirmeden tükenmişlikle baş edebilir miyim?',
                                         'Birçok kişi iş düzeninde, sınırlarında ve dinlenme alışkanlıklarında yaptığı değişikliklerle rahatlayabilir. Görüşmelerde hangi değişikliklerin sizin '
                                         'durumunuzda mümkün olduğu birlikte değerlendirilir.')],
                                'tarih': '2026-10-27'},
 '/kaygi-sorunlari/': {'html': '<h2>Kaygı için başvurduğunuzda ilk görüşmeler</h2>\n'
                               '<p>Kaygı nedeniyle başvuran kişiler çoğu zaman ilk görüşmeye gelirken bile gergin hissettiklerini anlatır: "Ne soracaklar, doğru anlatabilecek miyim?" İlk görüşmede '
                               'sizden düzenli bir anlatım beklenmez. Kaygının hangi durumlarda arttığı, bedeninizde nasıl hissedildiği, uykunuzu, işinizi ve ilişkilerinizi nasıl etkilediği birlikte '
                               'konuşulur. Daha önce bir hekimle görüştüyseniz ve bedensel nedenler değerlendirildiyse bunu paylaşmanız da yardımcı olur.</p>\n'
                               "<p>Görüşmeler Konutkent'teki ofisimizde yüz yüze ya da online yapılabilir. Kalabalık ya da yeni ortamlarda zorlananlar için online başlamak bir seçenek olabilir; "
                               'ancak kaçınmanın kaygıyı beslediği durumlarda zamanla yüz yüze görüşmeye geçmek de çalışmanın parçası hâline gelebilir.</p>\n'
                               '<h2>Görüşmeler arasında neler yapılır?</h2>\n'
                               '<p>Kaygı üzerine yapılan çalışmalarda görüşme odasında konuşulanlar kadar, görüşmeler arasında yapılanlar da önemlidir. Bu çalışmalar kişiye göre belirlenir ve küçük '
                               'adımlarla ilerler:</p>\n'
                               '<ul>\n'
                               '<li><b>Gözlem:</b> Kaygının arttığı anları, o an aklınızdan geçenleri ve ne yaptığınızı kısaca not etmek.</li>\n'
                               '<li><b>Nefes ve beden:</b> Görüşmede öğrenilen sakinleşme yöntemlerini, kaygı yokken de düzenli olarak denemek.</li>\n'
                               '<li><b>Küçük yüzleşmeler:</b> Kaçındığınız bir duruma, sizin onayınız ve belirlediğiniz hızda, adım adım yaklaşmak.</li>\n'
                               '</ul>\n'
                               '<p>Bu adımlar zorlayıcı gelirse bunu görüşmede söylemeniz yeterlidir; plan sizin hızınıza göre yeniden düzenlenir.</p>\n'
                               '<h2>Kaygıyla birlikte yaşayan aile üyeleri</h2>\n'
                               '<p>Kaygı yaşayan kişinin yakınları da çoğu zaman nasıl yardım edeceğini bilemez. Sürekli güvence vermek ya da kişinin yerine işleri halletmek kısa vadede rahatlatsa '
                               'da kaygıyı sürdürebilir. Gerektiğinde, danışanın onayıyla, bir yakının da katıldığı bir görüşme planlanarak evde nasıl destek olunabileceği konuşulabilir.</p>\n'
                               '<h2>Kaygı günlük hayatta nasıl görünür?</h2>\n'
                               '<p>Kaygı her zaman yoğun bir korku olarak yaşanmaz. Çoğu zaman "ya olursa" diye başlayan bitmeyen düşünceler, sabaha karşı uyanıp bir türlü uyuyamamak, mesajlara '
                               'hemen cevap gelmediğinde huzursuzlanmak, toplantı öncesi midede düğüm, sürekli kontrol etme ihtiyacı ya da bazı yerlerden ve durumlardan sessizce kaçınmak şeklinde '
                               'görünür. Bu belirtiler zamanla kişinin yaşam alanını daraltabilir. Kaygının sizi ne kadar kısıtladığını fark etmek, destek almanın zamanının gelip gelmediğini '
                               'anlamanın önemli bir işaretidir.</p>\n'
                               '<p>Kendi kaygı düzeyinizi gözden geçirmek isterseniz kısa bir ön değerlendirme aracı olan <a href="/kaygi-testi/">kaygı testini</a> kullanabilirsiniz; sonuç tanı '
                               'değildir.</p>\n'
                               '<p>Kaygı ve anksiyete bozukluklarının belirtileri, nedenleri ve kullanılan yaklaşımlar için ayrıntılı rehber: <a '
                               'href="https://www.psikologrojinnazik.com/anksiyete-bozukluklari/">Anksiyete bozuklukları nedir?</a></p>',
                       'sss': [('Kaygım yüzünden dışarı çıkmakta zorlanıyorum; online başlayabilir miyim?',
                                'Evet. Online başlamak bir seçenektir; süreç ilerledikçe yüz yüze görüşmeye geçmek de birlikte planlanabilir.'),
                               ('Kaygı için görüşmeler ne sıklıkla yapılır?', 'Genellikle başlangıçta haftada bir yapılır; ilerleme oldukça aralık açılabilir.'),
                               ('Ailem de görüşmeye katılabilir mi?', 'Sizin onayınızla, yakınlarınızın evde nasıl destek olabileceğini konuşmak için ortak bir görüşme planlanabilir.')],
                       'tarih': '2026-10-27'},
 '/kaygili-kacingan-ve-fobik-kisilikler/': {'html': '<h2>Kaygılı ve kaçıngan örüntüler günlük hayatta nasıl görünür?</h2>\n'
                                                    '<p>Kaygılı ve kaçıngan örüntüler çoğu zaman "dikkatli", "çekingen" ya da "utangaç" olmak gibi masum görünen özelliklerin arkasına gizlenir. Bazı '
                                                    'örnekler:</p>\n'
                                                    '<ul>\n'
                                                    '<li>Yeni bir ortama girmeden önce günlerce olası senaryoları düşünmek.</li>\n'
                                                    '<li>Eleştirilme korkusuyla toplantılarda fikrini söylememek.</li>\n'
                                                    '<li>Başarısız olma ihtimali olan fırsatlardan, istense bile uzak durmak.</li>\n'
                                                    '<li>Telefon açmak, randevu almak gibi küçük adımları sürekli ertelemek.</li>\n'
                                                    '</ul>\n'
                                                    '<p>Kaçınmak kısa vadede rahatlatır; ancak zamanla yaşam alanını daraltır ve kişinin kendine güvenini daha da azaltır.</p>\n'
                                                    '<h2>İlişkilerde ve iş hayatında</h2>\n'
                                                    '<p>Kaygılı ve kaçıngan örüntüler ilişkilerde, yakınlık isteğiyle reddedilme korkusu arasında sıkışmak şeklinde yaşanabilir. Kişi bağ kurmak ister '
                                                    'ama yanlış anlaşılmaktan ya da yetersiz görülmekten korktuğu için geri çekilir. İş hayatında ise yetenekli olduğu hâlde kendini geri planda '
                                                    'tutmak, terfi ya da yeni sorumluluk fırsatlarını ertelemek sık görülür. Bu tablo, çevredekiler tarafından ilgisizlik olarak yanlış '
                                                    'okunabilir.</p>\n'
                                                    '<h2>Sık karşılaşılan yanılgılar</h2>\n'
                                                    '<ul>\n'
                                                    '<li><b>"Biraz cesaretle geçer."</b> Kaçınma çoğu zaman irade eksikliği değil, yıllar içinde öğrenilmiş bir korunma biçimidir.</li>\n'
                                                    '<li><b>"Utangaçlık bir kişilik özelliğidir, üzerinde çalışılmaz."</b> Kendinizi kısıtlanmış hissediyorsanız bu kalıplar üzerinde çalışmak '
                                                    'mümkündür.</li>\n'
                                                    '<li><b>"Zorlarsam korkum geçer."</b> Kendini zorla maruz bırakmak bazen kaygıyı artırabilir; değişim genellikle küçük, güvenli ve kademeli '
                                                    'adımlarla gelir.</li>\n'
                                                    '</ul>\n'
                                                    '<h2>Kaygıyla birlikte yaşarken günlük hayatta neler yapılabilir?</h2>\n'
                                                    '<p>Kaygılı ve kaçıngan örüntülerle baş ederken küçük ama düzenli adımlar büyük farklar yaratabilir:</p>\n'
                                                    '<ul>\n'
                                                    '<li><b>Kaçındığınız durumları sıralayın:</b> En az zorlayandan en çok zorlayana doğru bir liste yapmak, nereden başlayacağınızı görmenizi '
                                                    'sağlar.</li>\n'
                                                    '<li><b>Küçük deneyler yapın:</b> Toplantıda tek bir cümle söylemek ya da ertelediğiniz bir aramayı yapmak gibi küçük adımlar, korkunun gerçekte '
                                                    'ne kadar büyük olduğunu sınamanıza yardım eder.</li>\n'
                                                    '<li><b>Kendinizle konuşma biçiminize dikkat edin:</b> "Yine beceremeyeceğim" yerine "Deneyip göreceğim" demek, adım atmayı '
                                                    'kolaylaştırabilir.</li>\n'
                                                    '<li><b>Bedensel rahatlama yollarını keşfedin:</b> Yavaş nefes, kısa yürüyüşler ve düzenli uyku, kaygının şiddetini azaltmaya yardımcı '
                                                    'olabilir.</li>\n'
                                                    '</ul>\n'
                                                    '<h2>Görüşmelerde nasıl çalışılır?</h2>\n'
                                                    '<p>Bu örüntüler üzerine yapılan çalışmalarda önce kaygının nerede ve nasıl ortaya çıktığı birlikte anlaşılır. Terapist ile güvenli bir ilişki '
                                                    'kurmak, sürecin en önemli parçalarından biridir; çünkü kaygılı kişiler için yargılanmadan dinlenmek başlı başına yeni bir deneyimdir. Ardından, '
                                                    'kişinin kendi hızına uygun küçük adımlarla kaçınılan durumlara yaklaşması desteklenir. Süreç genellikle uzun soluklu ve iş birliğine '
                                                    'dayalıdır.</p>',
                                            'sss': [('Utangaçlık ile kaçıngan örüntüler arasındaki fark nedir?',
                                                     'Utangaçlık birçok kişide görülen ve hayatı belirgin biçimde kısıtlamayan bir özelliktir. Kaçınma, kişinin istediği ilişki, iş ya da fırsatlardan '
                                                     'sürekli uzak durmasına yol açıyorsa bir uzmanla konuşmak faydalı olabilir.'),
                                                    ('Kaygılı biri için ilk görüşmeye gelmek zor olabilir mi?',
                                                     'Evet, bu çok anlaşılır bir durumdur. İsterseniz ilk adımı yazılı mesajla atabilir, ilk görüşmede yaşadığınız tedirginliği de konuşabilirsiniz; '
                                                     'bu da sürecin bir parçasıdır.'),
                                                    ('Online görüşme kaçınmayı artırır mı?',
                                                     'Online görüşme, başlangıçta ilk adımı kolaylaştırabilir. Sürecin ilerleyen aşamalarında hangi görüşme biçiminin size daha uygun olduğu birlikte '
                                                     'değerlendirilir.')],
                                            'tarih': '2026-10-27'},
 '/kisilik-kavrami/': {'html': '<h2>Kişilik günlük hayatta nasıl görünür?</h2>\n'
                               '<p>Kişilik soyut bir kavram gibi görünse de her gün verdiğimiz küçük tepkilerde kendini gösterir. Eleştiri aldığınızda hemen savunmaya mı geçiyorsunuz, yoksa günlerce '
                               'kendinizi mi suçluyorsunuz? Bir plan bozulduğunda kolayca uyum sağlayabiliyor musunuz, yoksa bu sizi uzun süre huzursuz mu ediyor? Yakınlaşmak mı sizi rahatlatıyor, '
                               'yoksa bir mesafe korumak mı? Bu soruların cevapları, kişiliğinizin hangi yönlerinin öne çıktığına dair ipuçları verir.</p>\n'
                               '<p>Bu özelliklerin hiçbiri tek başına "iyi" ya da "kötü" değildir. Titiz olmak işte başarı getirirken ilişkide kontrolcü bir tutuma dönüşebilir; uyumlu olmak '
                               'sevilmeyi kolaylaştırırken kendi ihtiyaçlarınızı ertelemenize yol açabilir. Önemli olan, bir özelliğin farklı durumlarda ne kadar esnek kullanılabildiğidir.</p>\n'
                               '<h2>Kişilik ve ilişkiler</h2>\n'
                               '<p>Kişiliğimiz en çok yakın ilişkilerde belirginleşir. Benzer tartışmaların farklı partnerlerle tekrar etmesi, iş yerinde hep aynı tür insanlarla zorlanmak ya da '
                               'arkadaşlıklarda sürekli "veren taraf" olmak, çoğu zaman şans değil, tekrar eden bir örüntünün işaretidir. Bu örüntüyü fark etmek, kendinizi suçlamak için değil, '
                               'nelerin değişebileceğini görmek için önemlidir.</p>\n'
                               '<h2>Kişilik hakkında yaygın yanılgılar</h2>\n'
                               '<ul>\n'
                               '<li><b>"Ben böyleyim, değişmem."</b> Kişilik görece istikrarlıdır ama değişmez değildir; yaşam deneyimleri, ilişkiler ve terapi süreci zamanla belirgin farklar '
                               'yaratabilir.</li>\n'
                               '<li><b>"Kişilik özellikleri bir etikettir."</b> Kişilik, bir insanı tek kelimeyle tanımlamaya yaramaz; aynı kişi farklı ortamlarda çok farklı yönlerini '
                               'gösterebilir.</li>\n'
                               '<li><b>"Kişilik konuşmak için ciddi bir sorun yaşamak gerekir."</b> Kendini daha iyi tanımak isteyen herkes, kişilik örüntüleri üzerine düşünmekten fayda '
                               'görebilir.</li>\n'
                               '</ul>\n'
                               '<h2>Kendinizi gözlemlemek için birkaç soru</h2>\n'
                               '<p>Kişiliğinizi daha iyi tanımak için kendinize zaman zaman şu soruları sorabilirsiniz. Cevapların doğrusu ya da yanlışı yoktur; amaç yalnızca fark etmektir.</p>\n'
                               '<ul>\n'
                               '<li>Hangi durumlarda kendimi en rahat, hangilerinde en tedirgin hissediyorum?</li>\n'
                               '<li>Zorlandığımda ilk tepkim ne oluyor: geri çekilmek mi, kontrolü ele almak mı, başkasından destek istemek mi?</li>\n'
                               '<li>İlişkilerimde en çok neye ihtiyaç duyuyorum ve bunu dile getirebiliyor muyum?</li>\n'
                               '<li>Hayatımın farklı dönemlerinde tekrar eden bir tema var mı?</li>\n'
                               '</ul>\n'
                               '<p>Bu soruları bir deftere yazmak ya da güvendiğiniz biriyle konuşmak, kendinize daha şefkatli ve meraklı bir gözle bakmanızı kolaylaştırabilir.</p>\n'
                               '<h2>Terapide kişilik üzerine nasıl çalışılır?</h2>\n'
                               '<p>Kişilik üzerine yapılan çalışmalar genellikle uzun soluklu ve iş birliğine dayalıdır. Görüşmelerde yalnızca bugünkü şikâyet değil, bu şikâyetin hayatınızın farklı '
                               'alanlarında nasıl tekrar ettiği de ele alınır. Terapist ile kurduğunuz ilişki de bu sürecin bir parçasıdır; çünkü başka ilişkilerde yaşadığınız duygular çoğu zaman bu '
                               'ilişkide de canlanır ve güvenli bir ortamda konuşulabilir hâle gelir. Hedef, kim olduğunuzu değiştirmek değil; sizi zorlayan kalıpları daha esnek hâle '
                               'getirmektir.</p>',
                       'sss': [('Kişilik ile mizaç arasındaki fark nedir?',
                                'Mizaç, büyük ölçüde doğuştan gelen tepki verme eğilimlerini anlatır. Kişilik ise bu temelin üzerine yaşam deneyimleri, ilişkiler ve kültürle şekillenen daha geniş '
                                'bir yapıdır.'),
                               ('Kendi kişilik örüntülerimi nasıl fark edebilirim?',
                                'Hayatınızın farklı dönemlerinde ve farklı ilişkilerinde tekrar eden duygu ve tepkilere bakmak iyi bir başlangıçtır. Güvendiğiniz kişilerin gözlemleri ve bir uzmanla '
                                'yapılan görüşmeler de bu farkındalığı derinleştirebilir.'),
                               ('Kişilik üzerine çalışmak ne kadar sürer?',
                                'Bu, kişiye ve ele alınan konulara göre değişir. Kişilik örüntüleri yıllar içinde oluştuğu için bu çalışmalar genellikle kısa süreli yaklaşımlara göre daha uzun '
                                'soluklu olur.')],
                       'tarih': '2026-10-27'},
 '/kisilik-orgutlenmesi-duzeyi-bozuklugun-siddeti/': {'html': '<h2>Bir yelpaze olarak kişilik</h2>\n'
                                                              '<p>Kişilik örgütlenmesi düzeylerini, insanları kutulara ayıran kategoriler gibi değil, bir yelpaze gibi düşünmek daha doğrudur. Herkes '
                                                              'zor dönemlerde bu yelpazenin farklı noktalarında hissedebilir; yoğun stres, kayıp ya da tükenmişlik, en esnek insanı bile daha katı '
                                                              'tepkilere itebilir. Önemli olan, kişinin genel olarak hangi esneklikle işlediği ve zorlandığında kendini ne kadar '
                                                              'toparlayabildiğidir.</p>\n'
                                                              '<h2>Bu kavramlar ne işe yarar?</h2>\n'
                                                              '<p>Kişilik örgütlenmesi kavramı, bir uzmanın size etiket koyması için değil, sizinle nasıl çalışmanın daha uygun olacağını anlaması '
                                                              'için kullanılır. Örneğin bazı kişiler için görüşmelerde iç çatışmaları keşfetmek ön plandayken, bazıları için önce duyguları '
                                                              'düzenlemeye ve günlük hayatta güvenli bir zemin kurmaya odaklanmak daha uygundur. Bu ayrım, görüşmelerin hızını, sıklığını ve yöntemini '
                                                              'belirlemeye yardımcı olur.</p>\n'
                                                              '<h2>Günlük hayatta hangi alanlara bakılır?</h2>\n'
                                                              '<ul>\n'
                                                              '<li><b>Kimlik duygusu:</b> Kendinizi farklı ortamlarda tutarlı bir kişi olarak hissedebiliyor musunuz?</li>\n'
                                                              '<li><b>İlişkiler:</b> Yakın ilişkiler görece dengeli mi, yoksa sık sık ani kopuşlar ve yoğun çatışmalar mı yaşanıyor?</li>\n'
                                                              '<li><b>Duygu düzenleme:</b> Yoğun duygular bir süre sonra yatışabiliyor mu?</li>\n'
                                                              '<li><b>Gerçeklik değerlendirmesi:</b> Stres altında olayları değerlendirme biçiminiz ne kadar korunuyor?</li>\n'
                                                              '</ul>\n'
                                                              '<p>Bu alanlar, kendinizi yargılamak için bir kontrol listesi değildir; yalnızca uzmanların kişiliği bütüncül olarak anlamak için '
                                                              'baktığı başlıklardır.</p>\n'
                                                              '<h2>Yakınlarınız için bilmeniz gerekenler</h2>\n'
                                                              '<p>Kişilik örüntüleri yalnızca kişinin kendisini değil, çevresindekileri de etkiler. Bir yakınınızın tepkilerini anlamakta '
                                                              'zorlanıyorsanız, davranışın arkasında çoğu zaman bir korku ya da ihtiyaç olduğunu hatırlamak işinizi kolaylaştırabilir. Bu, her '
                                                              'davranışı kabul etmeniz gerektiği anlamına gelmez; kendi sınırlarınızı korumak da en az onu anlamak kadar önemlidir. Yakınlarının '
                                                              'durumu nedeniyle yıpranan kişilerin de kendileri için destek alması faydalı olabilir.</p>\n'
                                                              '<p>Bir yakınınıza destek almasını önermek istiyorsanız, bunu suçlamadan ve onun yaşadığı zorluğa duyduğunuz ilgiyi vurgulayarak yapmak '
                                                              'daha kolay kabul edilmesini sağlar.</p>\n'
                                                              '<h2>Destek almak için doğru zaman</h2>\n'
                                                              '<p>İlişkilerinizde sık tekrar eden kırılmalar, kendinizle ilgili yoğun ve değişken duygular ya da uzun süredir devam eden bir boşluk '
                                                              'hissi yaşıyorsanız bir uzmanla konuşmak iyi gelebilir. Kişilik üzerine yapılan çalışmalar genellikle uzun soluklu ve iş birliğine '
                                                              "dayalıdır. Kendinize zarar verme düşünceleri varsa beklemeden <b>112</b>'yi arayın.</p>",
                                                      'sss': [('Bu sayfayı okuyarak kendi örgütlenme düzeyimi belirleyebilir miyim?',
                                                               'Hayır. Bu kavramlar ancak bir uzmanın kapsamlı görüşmeleriyle ve bütüncül biçimde değerlendirilebilir. Sayfadaki bilgiler yalnızca '
                                                               'genel bir fikir vermek içindir.'),
                                                              ('Kişilik örgütlenmesi zamanla değişebilir mi?',
                                                               'Evet. Kişilik görece istikrarlı olsa da destekleyici ilişkiler, yaşam deneyimleri ve uzun soluklu terapi çalışmaları zamanla daha '
                                                               'esnek bir işleyişe katkı sağlayabilir.')],
                                                      'tarih': '2026-10-27'},
 '/kisilik-oruntuleri-ve-dinamik-yaklasim/': {'html': '<h2>Tekrar eden örüntülere günlük hayattan örnekler</h2>\n'
                                                      '<p>Kişilik örüntüleri çoğu zaman kendimizi "yine aynı şey oldu" derken bulduğumuz anlarda fark edilir. Bazı örnekler:</p>\n'
                                                      '<ul>\n'
                                                      '<li>Bir ilişkide yakınlık arttıkça uzaklaşma ihtiyacı duymak, uzaklaştıkça da yalnız kalma korkusu yaşamak.</li>\n'
                                                      '<li>İş yerinde hayır diyememek, sonra biriken yük nedeniyle öfkelenip kendinizi suçlamak.</li>\n'
                                                      '<li>Küçük bir eleştiriyi tüm değerinizin sorgulanması gibi yaşamak.</li>\n'
                                                      '<li>Her şeyin kontrol altında olmadığında yoğun bir huzursuzluk hissetmek.</li>\n'
                                                      '</ul>\n'
                                                      '<p>Bu kalıplar bir zamanlar, özellikle çocuklukta, kişiyi korumak için oluşmuş olabilir. Ancak bugünkü yaşamda aynı işlevi görmediklerinde '
                                                      'yorucu hâle gelirler.</p>\n'
                                                      '<h2>Dinamik yaklaşım bu örüntülere nasıl bakar?</h2>\n'
                                                      '<p>Dinamik yaklaşımda amaç, davranışı yalnızca durdurmak değil, onun arkasındaki ihtiyacı ve duyguyu anlamaktır. Örneğin sürekli başkalarını '
                                                      'memnun etmeye çalışan biri için görüşmelerde, bu davranışın hangi korkuyu yatıştırdığı ve ilk nerede öğrenildiği birlikte araştırılır. Anlamak, '
                                                      'değişimi kolaylaştırır; çünkü kişi artık neden öyle davrandığını bildiği için yeni seçenekler deneyebilir.</p>\n'
                                                      '<h2>Terapi sürecinde neler olur?</h2>\n'
                                                      '<p>Bu tür çalışmalar genellikle haftalık ve düzenli görüşmelerle, uzun soluklu bir süreç olarak ilerler. Görüşmelerde aklınıza gelenleri '
                                                      'olabildiğince serbestçe konuşmanız, rüyalarınız, anılarınız ve terapistle aranızdaki ilişkide hissettikleriniz de sürecin malzemesidir. '
                                                      'İlerleme her zaman düz bir çizgi izlemez; bazı dönemlerde eski duyguların yeniden canlanması, sürecin doğal bir parçasıdır. Görüşmelerin yönü '
                                                      've hedefleri belirli aralıklarla birlikte gözden geçirilir.</p>\n'
                                                      '<h2>Örüntüleri fark etmek için küçük adımlar</h2>\n'
                                                      '<p>Değişim çoğu zaman fark etmekle başlar. Günlük hayatta şu adımlar yardımcı olabilir:</p>\n'
                                                      '<ul>\n'
                                                      '<li><b>Tetikleyiciyi not edin:</b> Sizi en çok sarsan durumları ve o anda ne hissettiğinizi kısaca yazın.</li>\n'
                                                      '<li><b>Bedeninizi dinleyin:</b> Göğüste sıkışma, yüzde ısınma gibi bedensel işaretler, duygunun yükseldiğini erken haber verir.</li>\n'
                                                      '<li><b>Tepkiyi biraz erteleyin:</b> Hemen cevap vermek yerine birkaç dakika beklemek, otomatik tepkinin yerine bir seçim yapmanızı '
                                                      'kolaylaştırır.</li>\n'
                                                      '<li><b>Kendinize karşı yumuşak olun:</b> Bir örüntüyü fark ettiğinizde kendinizi suçlamak yerine, onun bir zamanlar neden gerekli olduğunu '
                                                      'düşünmeye çalışın.</li>\n'
                                                      '</ul>\n'
                                                      '<h2>Ne zaman destek almayı düşünmelisiniz?</h2>\n'
                                                      '<p>Aynı tür zorlukların farklı ilişkilerde ve dönemlerde tekrar ettiğini fark ediyorsanız, duygularınız sık sık kontrolünüz dışında '
                                                      'yükseliyorsa ya da "kendimi tanıyamıyorum" hissi uzun süredir sürüyorsa bir uzmanla görüşmek faydalı olabilir. Kendinize ya da bir başkasına '
                                                      "zarar verme düşünceleriniz varsa beklemeden <b>112</b>'yi arayın.</p>",
                                              'sss': [('Geçmişi konuşmak gerçekten bugünü değiştirir mi?',
                                                       'Geçmişi konuşmanın amacı geçmişte kalmak değil, bugünkü tepkilerin nereden geldiğini anlamaktır. Bu anlayış, benzer durumlarda farklı seçimler '
                                                       'yapabilmenin zeminini hazırlar.'),
                                                      ('Dinamik terapi ile diğer yaklaşımlar arasındaki fark nedir?',
                                                       'Dinamik yaklaşım, belirtilerin arkasındaki duygu, ihtiyaç ve ilişki örüntülerine odaklanır. Bazı yaklaşımlar ise daha yapılandırılmış ve '
                                                       'belirli becerilere yönelik çalışır; hangi yaklaşımın uygun olduğu ilk görüşmelerde birlikte değerlendirilir.')],
                                              'tarih': '2026-10-27'},
 '/konferanslar/': {'html': '<h2>Okullar ve kurumlar için seminerler</h2><p>Okulunuzda veli ve öğretmenlere yönelik seminer planlamak isterseniz <a href="/okul-veli-seminerleri/">okullar için veli '
                            've öğretmen seminerleri</a> sayfamıza bakabilirsiniz. Şirketler ve kurumlar için seminer konuları <a '
                            'href="https://www.psikologrojinnazik.com/kurumsal-psikolojik-destek/">kurumlar için psikolojik destek</a> sayfasında yer alır.</p>',
                    'sss': [],
                    'tarih': '2026-10-27'},
 '/konutkent-psikolog/': {'html': "<h2>Konutkent'te yaşam değişiklikleri ve yas</h2>\n"
                                  '<p>Taşınma, iş değişikliği, emeklilik, çocukların evden ayrılması ya da bir yakının kaybı gibi büyük değişimler, en güçlü hissettiğimiz anlarda bile bizi '
                                  'sarsabilir. Bu dönemlerde yaşanan hüzün, kaygı ya da boşluk hissi çoğu zaman doğal tepkilerdir. Yine de bu duygular uzun sürdüğünde ya da günlük hayatı '
                                  'zorlaştırdığında, onları konuşabileceğiniz bir alan bulmak iyi gelebilir. Görüşmelerde yaşadığınız değişimin sizin için anlamını ve yeni duruma nasıl uyum '
                                  'sağlayabileceğinizi birlikte ele alırız.</p>\n'
                                  '<p>Yas sürecinde herkesin hızı farklıdır; görüşmelerde sizden belirli bir sürede "toparlanmanız" beklenmez.</p>\n'
                                  "<h2>Konutkent'te yaşayanlar için yakın bir destek alanı</h2>\n"
                                  "<p>Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399 adresinde bulunuyor. Konutkent'te yaşayan danışanlarımız için bu yakınlık, terapiyi günlük hayatın bir parçası "
                                  'hâline getirmeyi kolaylaştırıyor. Uzun yol ya da park yeri derdi olmadan, haftanın bir saatini kendinize ayırmak çoğu zaman sanıldığından daha kolay oluyor.</p>\n'
                                  "<p>Konutkent'ten başvuranlar arasında hem yetişkinler hem çiftler hem de çocuklu aileler var. Kaygı, stres, ilişkide iletişim sorunları, yas ve yaşam "
                                  'değişiklikleri sık konuşulan konular arasında.</p>\n'
                                  '<h2>Terapiye ilk kez başlayacaklar için</h2>\n'
                                  '<p>İlk kez bir psikologla görüşecek kişiler çoğu zaman ne anlatacağını bilememekten, yanlış anlaşılmaktan ya da yargılanmaktan çekiniyor. Bu çekinceler çok doğal. '
                                  'İlk görüşmede sizden hazırlıklı bir anlatım beklenmez; sorular yol gösterir ve konuşmak istemediğiniz bir konuyu anlatmak zorunda kalmazsınız.</p>\n'
                                  '<ul>\n'
                                  '<li><b>Kısa notlar alın:</b> Sizi en çok zorlayan anları ya da sorularınızı yazmak işe yarayabilir.</li>\n'
                                  '<li><b>Beklentinizi paylaşın:</b> Görüşmelerden ne umduğunuzu söylemek, süreci birlikte planlamayı kolaylaştırır.</li>\n'
                                  '<li><b>Sorularınızı sorun:</b> Görüşmelerin nasıl ilerleyeceğini, gizliliği ya da sıklığı sormaktan çekinmeyin.</li>\n'
                                  '</ul>\n'
                                  '<h2>Yürüme mesafesindeyken mahremiyet</h2>\n'
                                  '<p>Yaşadığınız yere çok yakın bir ofiste görüşmek, bazı kişilerde komşularla karşılaşma kaygısı yaratabilir. Görüşmeleriniz meslek etiği gereği gizli tutulur ve '
                                  'randevular bekleme süresi kısa olacak şekilde planlanır. Bu konudaki tercihlerinizi randevu alırken paylaşabilirsiniz; isterseniz bazı görüşmeleri online da '
                                  'yapabilirsiniz.</p>\n'
                                  '<h2>Görüşmeler arasında neler yapabilirsiniz?</h2>\n'
                                  '<p>Terapi yalnızca görüşme saatinde ilerlemez. Görüşmede fark ettiklerinizi hafta içinde gözlemlemek, küçük değişiklikleri denemek ve bir sonraki görüşmede bunları '
                                  'konuşmak süreci derinleştirir. Bu çalışmalar size dayatılmaz; hızınıza ve ihtiyacınıza göre birlikte belirlenir.</p>',
                          'sss': [('İlk görüşmede her şeyi anlatmak zorunda mıyım?',
                                   'Hayır. Ne kadarını, ne zaman paylaşacağınıza siz karar verirsiniz; güven duygusu görüşmeler ilerledikçe gelişir.'),
                                  ("Konutkent'ten online görüşmeyi de seçebilir miyim?", 'Evet. Yakında olsanız da dilediğiniz görüşmeleri online yapabilirsiniz.'),
                                  ('Görüşmeler kaç dakika sürer?', 'Bireysel görüşmeler yaklaşık 50 dakika sürer; çift ve aile görüşmelerinin süresi randevu alırken netleştirilir.')],
                          'tarih': '2026-10-27'},
 '/online-terapi/': {'html': '<h2>Online görüşme adım adım nasıl ilerler?</h2>\n'
                             '<ul>\n'
                             "<li><b>Randevu:</b> Telefonla ya da WhatsApp'tan ulaşarak online görüşmek istediğinizi belirtirsiniz. Size uygun uzman, gün ve saat birlikte belirlenir.</li>\n"
                             '<li><b>Bağlantı:</b> Görüşme saatinden önce size güvenli bir görüntülü görüşme bağlantısı iletilir. Ek bir program kurmanız çoğu zaman gerekmez.</li>\n'
                             '<li><b>Görüşme:</b> Görüşme, yüz yüze görüşmelerde olduğu gibi, belirlenen sürede ve aynı etik ilkelerle yapılır.</li>\n'
                             '<li><b>Süreklilik:</b> Görüşmeler genellikle haftalık ya da iki haftalık düzenle sürdürülür; gerektiğinde yüz yüze görüşmelerle birleştirilebilir.</li>\n'
                             '</ul>\n'
                             '<h2>Online görüşmeye nasıl hazırlanmalısınız?</h2>\n'
                             '<p>Online görüşmenin verimli olması için birkaç küçük hazırlık yeterlidir:</p>\n'
                             '<ul>\n'
                             '<li><b>Mahremiyet:</b> Kimsenin sizi duymayacağı, kapısı kapalı bir oda seçin. Evde başkaları varsa kulaklık kullanmak rahat konuşmanızı kolaylaştırır.</li>\n'
                             '<li><b>Bağlantı:</b> Görüşmeden birkaç dakika önce internet bağlantınızı, kameranızı ve mikrofonunuzu kontrol edin.</li>\n'
                             '<li><b>Bölünmeler:</b> Telefon bildirimlerini kapatın; görüşme sırasında başka işlerle ilgilenmemeye çalışın.</li>\n'
                             '<li><b>Geçiş zamanı:</b> Görüşmeden hemen önce ve sonra birkaç dakikalık boş zaman bırakmak, duygularınızı toparlamanıza yardım eder.</li>\n'
                             '</ul>\n'
                             '<h2>Online mı, yüz yüze mi?</h2>\n'
                             '<p>Her iki görüşme biçiminin de kendine göre avantajları vardır. Online görüşme; ulaşım süresini ortadan kaldırır, yoğun çalışma saatlerine uyum sağlar ve şehir dışında '
                             'olduğunuz dönemlerde görüşmelerin aksamamasını sağlar. Yüz yüze görüşme ise bazı kişilerin kendini daha rahat ifade etmesine yardımcı olur; küçük çocuklarla yapılan '
                             'oyun temelli çalışmalarda ve bazı çift ya da aile görüşmelerinde çoğu zaman tercih edilir.</p>\n'
                             "<p>Hangi biçimin size uygun olduğu ilk görüşmede birlikte değerlendirilebilir. Konutkent'teki ofisimizde yüz yüze başlayıp gerektiğinde online devam etmek ya da tam "
                             'tersi de mümkündür.</p>\n'
                             '<h2>Online görüşmenin uygun olmadığı durumlar</h2>\n'
                             '<p>Online görüşme birçok kişi için iyi bir seçenek olsa da her durum için uygun değildir. Kendinize ya da bir başkasına zarar verme düşüncelerinin yoğun olduğu, acil '
                             "müdahale gerektiren durumlarda online görüşme yeterli değildir; böyle bir durumda hemen 112'yi arayın. Ayrıca evde kendinizi güvende hissetmiyor ya da rahat "
                             'konuşabileceğiniz bir ortam bulamıyorsanız yüz yüze görüşme daha uygun olabilir.</p>\n'
                             '<h2>Online görüşmede gizlilik nasıl korunur?</h2>\n'
                             '<p>Online görüşmeler, yüz yüze görüşmelerle aynı meslek etiği ve gizlilik ilkeleriyle yürütülür. Görüşmeler kaydedilmez ve görüşme bağlantısı yalnızca size iletilir. '
                             'Gizliliğin sizin tarafınızda da korunması için ortak kullanılan bilgisayarlar yerine kendi cihazınızı kullanmanızı, görüşmeden sonra tarayıcı sekmesini kapatmanızı ve '
                             'güvenli bir internet bağlantısı tercih etmenizi öneririz. Kafe gibi kalabalık ortamlardan görüşmeye katılmak, rahat konuşmanızı zorlaştırabilir.</p><p>Yurt dışında '
                             'çocuk büyüten aileler için: <a href="/yurt-disi-online-ebeveyn-danismanligi/">Türkçe online ebeveyn danışmanlığı</a>.</p>',
                     'sss': [('Online görüşmeler kaydediliyor mu?',
                              'Hayır. Görüşmeler kaydedilmez ve yüz yüze görüşmelerle aynı gizlilik ilkelerine tabidir. Sizin de görüşmeyi kaydetmemenizi rica ederiz.'),
                             ('Bağlantı koparsa ne olur?',
                              'Bağlantı koparsa aynı bağlantı üzerinden yeniden bağlanmayı deneriz; sorun sürerse telefonla devam etmek ya da kalan süreyi birlikte planlamak mümkündür.'),
                             ('Çift görüşmesini online yapabilir miyiz?',
                              'Evet. Partnerlerin aynı ekrandan katılması ya da farklı yerlerden bağlanması mümkündür. Uygun yöntem ilk görüşmede birlikte belirlenir.')],
                     'tarih': '2026-10-27'},
 '/randevu-sik-sorulan-sorular/': {'html': '<h2>Randevu süreci adım adım</h2>\n'
                                           '<ul>\n'
                                           "<li><b>1. Bize ulaşın:</b> Telefonla arayabilir ya da WhatsApp'tan kısa bir mesaj bırakabilirsiniz. Destek almak istediğiniz konuyu birkaç cümleyle "
                                           'paylaşmanız yeterlidir.</li>\n'
                                           '<li><b>2. Uzman ve saat:</b> Başvuru nedeninize ve tercihlerinize göre size uygun olabilecek uzman ve görüşme saatleri hakkında bilgi verilir.</li>\n'
                                           '<li><b>3. Yüz yüze ya da online:</b> Görüşmeyi ofisimizde yüz yüze ya da online olarak yapabilirsiniz.</li>\n'
                                           '<li><b>4. İlk görüşme:</b> İlk görüşme bir tanışma ve değerlendirme görüşmesidir; ihtiyaçlarınız birlikte ele alınır ve sonrasında nasıl bir yol '
                                           'izleneceği konuşulur.</li>\n'
                                           '</ul>\n'
                                           '<h2>Ofisimize ulaşım</h2>\n'
                                           "<p>Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399 adresindedir. Binada ücretsiz otopark bulunur. Görüşmeler Pazartesi – Pazar 09:00 – 22:00 saatleri "
                                           'arasında randevu ile yapılır. İlk görüşmenize birkaç dakika erken gelmeniz, görüşmeye daha sakin başlamanıza yardımcı olur.</p>\n'
                                           '<h2>Online görüşme tercih ediyorsanız</h2>\n'
                                           '<p>Ofise gelmeniz zor olduğunda, şehir dışında olduğunuzda ya da kendi ortamınızda görüşmeyi tercih ettiğinizde online görüşme bir seçenektir. Online '
                                           'görüşme için sessiz ve kimsenin sizi duymayacağı bir oda seçmeniz, internet bağlantınızı önceden kontrol etmeniz ve mümkünse kulaklık kullanmanız '
                                           'önerilir.</p>\n'
                                           '<h2>Çocuğunuz ya da ergeniniz için randevu alırken</h2>\n'
                                           '<p>Çocuk ve ergenlerle yapılan çalışmalarda genellikle önce ebeveynlerle bir ön görüşme planlanır. Bu görüşmede çocuğunuzun gelişimi, sizi kaygılandıran '
                                           'konular ve ailedeki son değişiklikler konuşulur. Ardından çocuğunuzla görüşmeler planlanır. Çocuğunuza psikoloğa gideceğini nasıl anlatacağınız konusunda '
                                           'da bilgi alabilirsiniz.</p>\n'
                                           '<h2>Çift ya da aile görüşmesi için randevu</h2>\n'
                                           '<p>Çift görüşmelerinde genellikle iki tarafın birlikte katıldığı bir ilk görüşme planlanır; ilerleyen süreçte gerekirse bireysel görüşmeler de '
                                           'yapılabilir. Eşinizin henüz görüşmeye gelmeye hazır olmadığı durumlarda tek başınıza başlamak da mümkündür. Aile görüşmelerinde hangi aile üyelerinin '
                                           'katılacağı başvuru nedeninize göre birlikte belirlenir.</p>\n'
                                           '<p>Randevu sırasında başvuru nedeninizi kısaca paylaşmanız, sizin için uygun görüşme türünü ve uzmanı belirlemeyi kolaylaştırır. Ayrıntıları paylaşmak '
                                           'istemiyorsanız bunları ilk görüşmede doğrudan psikoloğunuzla konuşabilirsiniz.</p>',
                                   'sss': [('Online ve yüz yüze görüşme arasında geçiş yapabilir miyim?',
                                            'Evet. Görüşmelere yüz yüze başlayıp gerektiğinde online devam edebilir ya da tersini tercih edebilirsiniz; bu konuyu uzmanınızla birlikte '
                                            'planlayabilirsiniz.'),
                                           ('Ofisinizde otopark var mı?', "Evet. Konutkent'te Dumlupınar Bulvarı No:399 adresindeki binamızda ücretsiz otopark bulunur."),
                                           ('Çocuğum için randevu alırken ilk görüşmeye kim gelmeli?',
                                            'Çocuk ve ergen çalışmalarında genellikle önce ebeveynlerle bir ön görüşme yapılır; ardından çocukla görüşmeler planlanır.')],
                                   'tarih': '2026-10-27'},
 '/travma-sonrasi-stres-belirtileri/': {'html': '<h2>Yakınınız zor bir olay yaşadıysa</h2>\n'
                                                '<p>Travmatik bir olay yaşayan birine destek olmak isteyip ne söyleyeceğinizi bilemeyebilirsiniz. Bu dönemde en önemli şey, yanında olduğunuzu '
                                                'hissettirmek ve onu konuşmaya zorlamamaktır.</p>\n'
                                                '<ul>\n'
                                                '<li><b>Dinleyin, sorgulamayın:</b> Anlatmak isterse ayrıntı sormadan, yargılamadan dinleyin.</li>\n'
                                                '<li><b>Pratik destek sunun:</b> Yemek, alışveriş ya da çocuklara bakmak gibi gündelik işlerde yardım etmek çoğu zaman sözlerden daha '
                                                'rahatlatıcıdır.</li>\n'
                                                '<li><b>"Artık unut" demekten kaçının:</b> İyi niyetli olsa da kişinin yaşadıklarını küçümsenmiş hissetmesine yol açabilir.</li>\n'
                                                '<li><b>Kendi sınırlarınızı da gözetin:</b> Destek olurken siz de yorulabilirsiniz; kendinize de alan açın.</li>\n'
                                                '</ul>\n'
                                                '<h2>Tetikleyiciler: geçmiş neden birden şimdiye taşınır?</h2>\n'
                                                '<p>Bir koku, ses, mekân ya da yıl dönümü, travmatik olayı hatırlatarak yoğun duyguları yeniden canlandırabilir. Örneğin bir trafik kazası geçiren '
                                                'kişi fren sesinde irkilebilir ya da olayın yaşandığı yola yaklaşırken kalbi hızla çarpabilir. Tetikleyicileri fark etmek, bu tepkilerin "şu anda bir '
                                                'tehlike var" anlamına gelmediğini hatırlamayı kolaylaştırır. Ayaklarınızı yere basarak, çevrenizdeki beş nesneyi sayarak ya da yavaş nefes alarak '
                                                'kendinizi şimdiki ana döndürmek bu anlarda işe yarayabilir.</p>\n'
                                                '<h2>Kaçınmanın tuzağı</h2>\n'
                                                '<p>Olayı hatırlatan yerlerden, kişilerden ya da konuşmalardan uzak durmak ilk başta rahatlatıcı gelir. Ancak kaçınılan alan zamanla genişlerse hayat '
                                                'daralır: Araba kullanmamak, belirli bir semte gitmemek, haber izleyememek gibi. Kaçınma uzun sürdüğünde destek almak, adım adım ve güvenli bir '
                                                'şekilde günlük hayata dönmeye yardımcı olur.</p>\n'
                                                '<h2>Görüşmelerde neler yapılır?</h2>\n'
                                                '<p>Görüşmelerde önce güven ve denge sağlanır; kişi olayı anlatmaya zorlanmaz. Bedensel tepkileri tanımak, sakinleşme becerileri kazanmak ve günlük '
                                                'düzeni yeniden kurmak ilk adımlardır. Kişi hazır hissettiğinde yaşadıkları kendi hızında ele alınır. Kendinize ya da başkasına zarar verme '
                                                "düşünceleri varsa ya da acil bir tehlike söz konusuysa hemen 112'yi arayın.</p>\n"
                                                '<h2>Toplu kayıp ve afet dönemlerinde</h2>\n'
                                                '<p>Deprem, sel ya da büyük kazalar gibi toplumu derinden etkileyen olaylardan sonra yalnızca doğrudan etkilenenler değil, haberleri sürekli '
                                                'izleyenler de stres tepkileri yaşayabilir. Uyku sorunları, huzursuzluk, sürekli haberleri kontrol etme isteği ve suçluluk duygusu bu dönemlerde sık '
                                                'görülür.</p>\n'
                                                '<p>Haber takibini günün belirli saatleriyle sınırlamak, özellikle çocukların yanında sarsıcı görüntülerin izlenmesinden kaçınmak ve mümkünse yardım '
                                                'çalışmalarına küçük de olsa katkı sunmak çaresizlik hissini azaltabilir. Gündelik rutinleri korumak ve sevdiklerinizle konuşmak da bu dönemlerde en '
                                                'önemli destek kaynaklarındandır.</p>',
                                        'sss': [('Olayı anlatmak istemiyorum, yine de görüşmeye gelebilir miyim?',
                                                 'Evet. Görüşmelerde olayı anlatmanız için zorlanmazsınız; önce güven ve denge üzerine çalışılır. Ne zaman ve ne kadar anlatacağınıza siz karar '
                                                 'verirsiniz.'),
                                                ('Olaydan aylar sonra tepkilerin başlaması mümkün mü?',
                                                 'Evet. Bazı kişilerde belirtiler olaydan bir süre sonra, örneğin yıl dönümünde ya da benzer bir durumla karşılaşınca ortaya çıkabilir. Bu durumda da '
                                                 'destek almak faydalıdır.'),
                                                ('Yakınıma travma yaşadıktan sonra nasıl destek olabilirim?',
                                                 'Yanında olduğunuzu hissettirmek, yargılamadan dinlemek ve gündelik işlerde pratik yardım sunmak çoğu zaman en değerli destektir. Belirtiler uzun '
                                                 'sürüyorsa profesyonel destek almaya nazikçe teşvik edebilirsiniz.')],
                                        'tarih': '2026-10-27'},
 '/umitkoy-psikolog/': {'html': "<h2>Ümitköy'de iş stresi ve tükenmişlik</h2>\n"
                                '<p>Uzun çalışma saatleri, sürekli ulaşılabilir olma beklentisi ve yoğun sorumluluklar, zamanla tükenmişlik hissine dönüşebilir. Sabahları işe gitmekte zorlanmak, '
                                'eskiden keyif aldığınız şeylerden uzaklaşmak, sık sık hastalanmak ya da ailenize karşı sabırsızlaşmak bu sürecin işaretleri arasında olabilir. Görüşmelerde iş '
                                'yükünüzü, sınır koyma biçiminizi ve dinlenmenin önündeki engelleri birlikte ele alırız. Amaç işinizi bırakmak değil, kendinizi kaybetmeden çalışabileceğiniz bir '
                                'denge kurmaktır.</p>\n'
                                "<h2>Ümitköy'de yoğun tempoda kendinize zaman ayırmak</h2>\n"
                                "<p>Ümitköy'de yaşayan pek çok kişi gününün büyük kısmını işte, yolda ya da çocukların okul ve kurs programları arasında geçiriyor. Bu tempoda kendi duygularına "
                                'ayıracak zaman kalmadığını söyleyenler çok. Sürekli yorgun hissetmek, küçük şeylere hemen sinirlenmek, uykuya geçememek ya da hafta sonu bile dinlenememek, çoğu '
                                'zaman bu birikimin işaretleri olabilir.</p>\n'
                                '<p>Psikolojik destek almak için her şeyin yolunda gitmemesini beklemeniz gerekmez. Haftada bir saatlik bir görüşme, neyin sizi bu kadar yorduğunu fark etmek ve '
                                'önceliklerinizi yeniden düzenlemek için bir alan açabilir.</p>\n'
                                '<h2>Görüşmeleri haftanıza nasıl yerleştirebilirsiniz?</h2>\n'
                                "<p>Terapide süreklilik önemlidir; bu yüzden en baştan gerçekçi bir gün ve saat seçmek işinizi kolaylaştırır. Ümitköy'den gelen danışanlarımızın bir kısmı iş çıkışı "
                                'saatlerini, bir kısmı ise cumartesi randevularını tercih ediyor. Görüşmeler Pazartesi – Pazar 09:00 – 22:00 arasında planlanabilir.</p>\n'
                                '<ul>\n'
                                '<li><b>Sabit bir saat seçin:</b> Her hafta aynı gün ve saatte gelmek, görüşmeyi alışkanlık hâline getirir.</li>\n'
                                '<li><b>Yoğun dönemleri önceden konuşun:</b> Seyahat ya da yoğun iş haftaları için randevuyu birlikte yeniden planlayabiliriz.</li>\n'
                                '<li><b>Gerektiğinde online devam edin:</b> Gelmenin zor olduğu haftalarda görüşmeyi online yapmak süreci kesintiye uğratmaz.</li>\n'
                                '</ul>\n'
                                "<h2>Ümitköy'den gelen aileler ve gençler için</h2>\n"
                                "<p>Ümitköy'de çocuklu aileler ve üniversite çağındaki gençler bir arada yaşıyor. Ebeveynler çoğu zaman çocuklarının okul uyumu, ekran kullanımı ya da ergenlikteki "
                                'iletişim sorunları için başvuruyor; gençler ise sınav dönemi, gelecek kaygısı ya da aileden bağımsızlaşma konularını konuşmak istiyor. Bu farklı ihtiyaçlar için '
                                'görüşmeler ayrı ayrı planlanır; ebeveynle ve gençle yapılan görüşmelerin sınırları en baştan netleştirilir.</p>\n'
                                '<h2>İlk görüşmeye gelmeden önce</h2>\n'
                                '<p>İlk görüşmeye hazırlıklı gelmek zorunda değilsiniz. Yine de aklınızdaki soruları, sizi en çok zorlayan durumları ya da ne zamandır böyle hissettiğinizi kısaca not '
                                'etmek, ilk görüşmede kendinizi anlatmayı kolaylaştırabilir. Ofisimizde ücretsiz otopark olduğu için park yeri aramanız gerekmez; birkaç dakika erken gelmek görüşmeye '
                                'daha sakin başlamanızı sağlar.</p><h2>Mutlukent ve Ümitköy çevresinden gelenler için</h2>\n'
                                "<p>Ümitköy'e komşu Mutlukent ve çevresindeki sitelerden gelen danışanlarımız için ofisimiz Eskişehir Yolu üzerinden kısa bir sürüş mesafesindedir. Binada ücretsiz "
                                'otopark vardır; yol tarifi düğmesiyle bulunduğunuz yerden güncel tarifi alabilirsiniz. Okul ve iş çıkışına denk gelen akşam saatleri ile Cumartesi randevuları, '
                                'çocuklu ve çalışan aileler için en sık tercih edilen saatlerdir.</p>\n',
                        'sss': [("Ümitköy'den gelen danışanlar genellikle hangi saatleri tercih ediyor?",
                                 'Çalışanlar çoğunlukla akşam saatlerini ve cumartesi randevularını tercih ediyor. Size uygun saat, ilk iletişimde birlikte belirlenir.'),
                                ('Bazı haftalar yüz yüze, bazı haftalar online görüşebilir miyim?',
                                 'Evet. Gelmenin zor olduğu haftalarda görüşmeyi online yapabilir, sonra yüz yüze devam edebilirsiniz.'),
                                ('Hem kendim hem çocuğum için destek almak istiyorum, nasıl ilerleriz?',
                                 'İhtiyaçlarınız ilk görüşmede konuşulur; sizin ve çocuğunuzun görüşmeleri ayrı planlanır ve gerektiğinde farklı uzmanlarla yürütülür.')],
                        'tarih': '2026-10-28'},
 '/yalnizlik-hissi-ve-sosyal-geri-cekilme/': {'html': '<h2>Kalabalık içinde yalnızlık</h2>\n'
                                                      '<p>Yalnızlık her zaman tek başına olmakla ilgili değildir. Bir evlilik içinde, kalabalık bir ailede ya da iş yerinde de insan kendini yalnız '
                                                      'hissedebilir. Bu duygu çoğu zaman görülmediğini, anlaşılmadığını ya da gerçekte nasıl hissettiğini paylaşacak kimsesi olmadığını düşünmekten '
                                                      'kaynaklanır. Bu nedenle çevrede çok insan olması, yalnızlık hissinin geçeceği anlamına gelmez.</p>\n'
                                                      '<h2>Hayatın farklı dönemlerinde yalnızlık</h2>\n'
                                                      '<ul>\n'
                                                      '<li><b>Üniversite ve ilk iş yılları:</b> Yeni bir şehre ya da ortama taşınmak, eski arkadaşlıklardan uzaklaşmak yalnızlığı artırabilir.</li>\n'
                                                      '<li><b>Yeni ebeveynlik:</b> Bebekle evde geçen uzun saatler ve değişen arkadaşlık ilişkileri, mutlu bir dönemde bile yalnız '
                                                      'hissettirebilir.</li>\n'
                                                      '<li><b>Ayrılık ve boşanma:</b> Ortak arkadaş çevresinin dağılması ve gündelik paylaşımların kaybı yalnızlığı derinleştirebilir.</li>\n'
                                                      '<li><b>Emeklilik:</b> İş yerindeki gündelik temasların sona ermesi ve günün yapısının değişmesi yalnızlık hissine yol açabilir.</li>\n'
                                                      '</ul>\n'
                                                      '<h2>Sosyal medya ve yalnızlık</h2>\n'
                                                      '<p>Sosyal medya bağlantıda kalmayı kolaylaştırsa da başkalarının paylaştığı seçilmiş anlar, kendi hayatınızı eksik görmenize neden olabilir. '
                                                      'Sürekli kaydırarak geçirilen zaman, gerçek temasın yerini almaya başladığında yalnızlık artabilir. Sosyal medyayı tamamen bırakmak gerekmez; '
                                                      'ancak pasif izlemek yerine bir arkadaşa mesaj atmak, bir buluşma ayarlamak gibi etkileşimli kullanımı tercih etmek daha iyi gelebilir.</p>\n'
                                                      '<h2>Bir yakınınız giderek içine kapanıyorsa</h2>\n'
                                                      '<p>Arkadaşlarından uzaklaşan, davetleri sürekli geri çeviren ya da evden çıkmak istemeyen bir yakınınız varsa onu suçlamadan merak ettiğinizi '
                                                      'göstermek önemlidir. "Seni özledim, bir kahve içelim mi?" gibi küçük ve baskı içermeyen davetler kapıyı açık tutar. Geri çekilmeye umutsuzluk, '
                                                      'uyku ve iştah değişiklikleri ya da yaşamın anlamsız olduğuna dair sözler eşlik ediyorsa bir uzmandan destek almasını teşvik edin; kendine zarar '
                                                      "verme riski varsa hemen 112'yi arayın.</p>\n"
                                                      '<h2>Yalnızlıkla ilgili düşünce tuzakları</h2>\n'
                                                      '<p>Uzun süre yalnız hisseden kişilerde bazı düşünceler, yeniden bağ kurmayı zorlaştırabilir: "Kimse benimle vakit geçirmek istemez", '
                                                      '"Aradığımda rahatsız ederim", "Herkesin zaten bir arkadaş çevresi var" gibi. Bu düşünceler kişiyi davetleri geri çevirmeye ve ilk adımı '
                                                      'atmaktan kaçınmaya yöneltir; bu da yalnızlığı pekiştirir.</p>\n'
                                                      '<p>Bu düşünceleri fark etmek ve küçük denemelerle sınamak işe yarayabilir: Uzun süredir konuşmadığınız birine kısa bir mesaj atmak, bir '
                                                      'etkinliğe yalnızca yarım saatliğine katılmak gibi. Her deneme beklediğiniz gibi sonuçlanmayabilir; ama zamanla bu adımlar yeni bağların '
                                                      'kurulmasına zemin hazırlar.</p>',
                                              'sss': [('Evliyim ama kendimi çok yalnız hissediyorum, bu normal mi?',
                                                       'Evet, ilişki içinde de yalnızlık hissedilebilir. Bu duygu çoğu zaman duygusal yakınlığın azaldığına işaret eder; bunu eşinizle ya da bir '
                                                       'uzmanla konuşmak ilk adım olabilir.'),
                                                      ('Yeni bir şehre taşındım, arkadaş edinmekte zorlanıyorum. Ne yapabilirim?',
                                                       'Düzenli olarak aynı insanlarla karşılaşabileceğiniz bir kurs, spor grubu ya da gönüllü çalışma gibi ortamlar arkadaşlık kurmayı kolaylaştırır. '
                                                       'Yakınlık zamanla gelişir; ilk haftalarda yalnız hissetmek olağandır.')],
                                              'tarih': '2026-10-27'},
 '/yasamkent-psikolog/': {'html': "<h2>Yaşamkent'te yetişkinler için bireysel görüşmeler</h2>\n"
                                  '<p>Aile içindeki rolleriniz ne kadar yoğun olursa olsun, kendi ihtiyaçlarınız da önemlidir. Bireysel görüşmelerde kaygı, stres, değersizlik hissi, karar vermede '
                                  'zorlanma ya da hayatın bir döneminde yaşanan belirsizlikler konuşulabilir. Kendinizi anlatırken neyin sizi zorladığını fark etmek, çoğu zaman değişimin ilk '
                                  'adımıdır. Görüşmelerin sıklığı ve süresi ihtiyacınıza göre birlikte belirlenir; düzenli görüşmeler süreci daha verimli kılar.</p>\n'
                                  '<p>Bireysel görüşmelerde konuşulanlar size aittir; aile ya da çift görüşmesine geçmek isterseniz bu karar da birlikte verilir.</p>\n'
                                  "<h2>Yaşamkent'te yaşayanların sık konuştuğu konular</h2>\n"
                                  '<p>Yaşamkent, aile yaşamının ağırlıkta olduğu bir semt. Danışanlarımızın önemli bir kısmı evlilikte biriken kırgınlıklar, çocuk yetiştirirken eşler arasındaki '
                                  'farklı yaklaşımlar, iş ve ev sorumlulukları arasında sıkışmışlık hissi gibi konularla başvuruyor. Bu konular çoğu zaman tek bir büyük sorundan değil, uzun süre '
                                  'konuşulmadan biriken küçük gerginliklerden oluşuyor.</p>\n'
                                  '<ul>\n'
                                  '<li><b>Çiftler:</b> iletişimin azalması, tekrar eden tartışmalar, ebeveynlik rolleri yüzünden ilişkinin geri planda kalması</li>\n'
                                  '<li><b>Ebeveynler:</b> çocuğun okul uyumu, öfke nöbetleri, ergenlikte iletişim</li>\n'
                                  '<li><b>Yetişkinler:</b> iş stresi, kaygı, kendine zaman ayıramama</li>\n'
                                  '</ul>\n'
                                  '<h2>Eve yakın bir ofisin terapiye katkısı</h2>\n'
                                  "<p>Terapide değişim genellikle düzenli görüşmelerle oluşur. Ofise ulaşmanın kolay olması, yoğun bir haftada bile randevuyu ertelememenize yardım eder. Yaşamkent'te "
                                  'yaşayan danışanlarımız için görüşme saatini günlük düzene yerleştirmek daha kolaydır; çocuğu okuldan almadan önce ya da iş dönüşü bir saat ayırmak mümkün olabilir. '
                                  'Binada ücretsiz otopark bulunur.</p>\n'
                                  '<h2>Mahremiyet konusunda merak edilenler</h2>\n'
                                  '<p>Yaşadığınız semte yakın bir yerde görüşme yapmak, bazı kişilerde "tanıdık birine rastlar mıyım" endişesi yaratabilir. Görüşmeleriniz meslek etiği gereği '
                                  'gizlidir; randevular, bekleme süresi kısa tutulacak şekilde planlanır. Bu konuda bir endişeniz varsa randevu alırken paylaşabilir, size uygun saati birlikte '
                                  'seçebiliriz. Dilerseniz görüşmelerin bir kısmını online da yapabilirsiniz.</p>\n'
                                  '<h2>Çift ve aile görüşmesine gelmeden önce</h2>\n'
                                  '<p>Çift ya da aile olarak başvuruyorsanız, görüşmeye kimlerin katılacağını önceden konuşmanız işinizi kolaylaştırır. İlk görüşmede her tarafın kendi bakış açısını '
                                  'anlatabileceği bir alan açılır; kimse haklı ya da haksız ilan edilmez. Çocukla ilgili başvurularda ise genellikle önce ebeveynlerle bir ön görüşme yapılır, '
                                  'ardından çocuğun ihtiyacına göre süreç planlanır.</p><h2>Bağlıca, Dodurga ve çevre mahallelerden gelenler için</h2>\n'
                                  "<p>Ofisimiz Yaşamkent'e komşu Bağlıca, Dodurga ve Konutkent'ten gelenler için de kısa bir sürüş mesafesindedir. Binada ücretsiz otopark bulunur; bu sayfadaki yol "
                                  "tarifi düğmesi, bulunduğunuz yerden güncel araç ve toplu taşıma tarifini Google Haritalar'da açar. Görüşmeler Pazartesi–Pazar 09:00–22:00 arasında yapılır; "
                                  'akşam ve hafta sonu saatleri, iş ve okul programıyla uyumlu bir düzen kurmayı kolaylaştırır. Gelmenin zor olduğu haftalarda görüşmeyi online sürdürmek de '
                                  'mümkündür.</p>\n',
                          'sss': [('Eşimle birlikte gelmek istiyoruz ama eşim çekiniyor, ne yapabiliriz?',
                                   'İlk görüşmeye tek başınıza gelmeniz de mümkündür. Eşinizin çekincelerini nasıl konuşabileceğinizi birlikte değerlendirebiliriz.'),
                                  ('Yaşamkent ofisinde görüşmeler ne sıklıkla yapılır?', 'Genellikle haftada bir görüşmeyle başlanır; süreç ilerledikçe sıklık ihtiyacınıza göre birlikte belirlenir.'),
                                  ('Görüşmeye gelirken yanımda bir şey getirmem gerekir mi?',
                                   'Gerekmez. Çocuğunuz için başvuruyorsanız okuldan gelen notlar ya da gözlemleriniz ilk görüşmede faydalı olabilir.')],
                          'tarih': '2026-10-28'},
 '/yetiskinler-icin/': {'html': '<h2>Yetişkinler hangi konularla başvuruyor?</h2>\n'
                                '<p>Yetişkin danışanlarımızın başvuru nedenleri çok çeşitlidir. Kimi uzun süredir geçmeyen bir yorgunluk ve isteksizlikle, kimi bir ayrılık ya da kayıp sonrasında, '
                                'kimi de iş hayatındaki baskı ya da ilişkilerinde tekrar eden sorunlarla gelir. Bazen ortada belirgin bir sorun yoktur; kişi yalnızca kendini daha iyi anlamak, bir '
                                'karar öncesinde düşüncelerini netleştirmek ister. Bunların hepsi görüşmeler için geçerli nedenlerdir.</p>\n'
                                '<ul>\n'
                                '<li>Kaygı, stres ve sürekli tetikte olma hâli</li>\n'
                                '<li>İsteksizlik, keyif alamama ve duygu durumunda düşüklük</li>\n'
                                '<li>İlişki, evlilik ve aile içi sorunlar</li>\n'
                                '<li>İş stresi, tükenmişlik ve kariyer kararları</li>\n'
                                '<li>Yas, ayrılık ve yaşam geçişleri</li>\n'
                                '<li>Özgüven, sınır koyma ve kendini ifade etme</li>\n'
                                '</ul>\n'
                                '<h2>Çalışan yetişkinler için görüşme planlaması</h2>\n'
                                '<p>Yoğun çalışan yetişkinler için en büyük engel çoğu zaman zaman bulmaktır. Görüşmeler pazartesiden pazara 09:00 – 22:00 arasında planlanabilir; akşam ve '
                                "cumartesi saatleri bu nedenle en çok talep gören saatlerdir. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399 adresinde yer alır ve binada ücretsiz otopark vardır. "
                                'İş seyahati ya da yoğun dönemlerde aynı uzmanla online görüşmeye geçmek de mümkündür.</p>\n'
                                '<p>Düzenli görüşmeler için her hafta aynı gün ve saati ayırmak, görüşmeleri günlük programın doğal bir parçası hâline getirir ve sürekliliği kolaylaştırır.</p>\n'
                                '<h2>Psikolog mu, psikiyatrist mi?</h2>\n'
                                '<p>Yetişkinlerin sık sorduğu sorulardan biri, kime başvurmaları gerektiğidir. Psikologlar görüşmeler yoluyla psikolojik destek verir ve ilaç yazmaz. Belirtilerin çok '
                                'yoğun olduğu, günlük işlevselliğin belirgin biçimde bozulduğu durumlarda bir psikiyatriste de başvurmanız önerilebilir; bu durumda görüşmeler psikiyatrik destekle '
                                "birlikte sürdürülebilir. Kendinize ya da başkasına zarar verme düşünceleriniz varsa beklemeden 112'yi arayın.</p>\n"
                                '<h2>İlk görüşmeye nasıl hazırlanılır?</h2>\n'
                                '<p>İlk görüşme için özel bir hazırlık gerekmez. Yine de bazı kişiler, aklına gelenleri kısaca not ederek gelmeyi rahatlatıcı bulur: Sizi en çok zorlayan durumlar, '
                                'bunların ne zamandır sürdüğü, daha önce destek alıp almadığınız ve görüşmelerden beklentileriniz. İlk görüşmede her şeyi anlatmak zorunda değilsiniz; anlatmak '
                                'istemediğiniz konuları daha sonraya bırakabilirsiniz. Görüşmenin sonunda nasıl bir yol izlenebileceği, görüşme sıklığı ve sürenin nasıl belirleneceği birlikte '
                                'konuşulur.</p>\n'
                                '<p>Yetişkinlerde psikolojik desteğin kapsamı ve süreç hakkında ayrıntılı rehber: <a href="https://www.psikologrojinnazik.com/ankara-yetiskin-psikologu/">Yetişkin '
                                'psikoloğu kimlere destek verir?</a></p>',
                        'sss': [('Belirgin bir sorunum yok, yine de görüşme alabilir miyim?',
                                 'Evet. Kendinizi daha iyi tanımak ya da bir karar sürecinde düşüncelerinizi netleştirmek de görüşme için geçerli bir nedendir.'),
                                ('İş çıkışı görüşmeye gelebilir miyim?',
                                 'Evet. Görüşmeler pazartesiden pazara 09:00 – 22:00 arasında planlanabilir; akşam saatleri için erken randevu almanızı öneririz.'),
                                ('Psikiyatriste de gitmem gerekir mi?',
                                 'Her durumda gerekmez. Belirtiler çok yoğunsa ya da günlük hayatınızı belirgin biçimde etkiliyorsa psikiyatrik değerlendirme de önerilebilir.')],
                        'tarih': '2026-10-27'},
 '/yurt-disi-online-ebeveyn-danismanligi/': {'html': '<h2>Görüşmeye kimler katılabilir?</h2>\n'
                                                     '<p>Online ebeveyn danışmanlığında görüşmeler çoğunlukla anne ve babayla yapılır. Ebeveynlerin aynı ekrandan birlikte katılması en sık tercih '
                                                     'edilen yöntemdir; ancak farklı şehirlerde ya da farklı ülkelerde yaşayan ebeveynler ayrı yerlerden de bağlanabilir. Çocuğun ya da gencin '
                                                     'görüşmelere katılıp katılmayacağı, yaşına ve konuya göre birlikte değerlendirilir. Bazı aileler için yalnızca ebeveyn görüşmeleri yeterli '
                                                     'olurken, ergenlerle ayrıca görüşmek de mümkündür.</p>\n'
                                                     '<h2>İki dilli çocuklarla evde neler yapabilirsiniz?</h2>\n'
                                                     '<ul>\n'
                                                     "<li><b>Türkçeyi bir zorunluluk değil, bir bağ hâline getirin:</b> Masal okumak, şarkı söylemek, Türkiye'deki akrabalarla görüntülü konuşmalar "
                                                     'Türkçeyi duygusal bir deneyimle ilişkilendirir.</li>\n'
                                                     '<li><b>Dil karışıklığını düzeltmek yerine yansıtın:</b> Çocuğunuz iki dili karıştırarak konuşuyorsa onu düzeltmek yerine, aynı cümleyi doğal bir '
                                                     'şekilde Türkçe tekrar edebilirsiniz.</li>\n'
                                                     '<li><b>Okul dilini küçümsemeyin:</b> Çocuğun yaşadığı ülkenin dili de kimliğinin bir parçasıdır. Her iki dile de değer verildiğini hissetmesi, '
                                                     'aidiyet duygusunu güçlendirir.</li>\n'
                                                     '<li><b>Kendi duygularınızı fark edin:</b> Çocuğunuz Türkçe konuşmak istemediğinde hissettiğiniz kırgınlık ya da kaygı anlaşılır bir duygudur; '
                                                     'bunu konuşabileceğiniz bir alan bulmak, çocuğunuza daha sakin yaklaşmanızı kolaylaştırır.</li>\n'
                                                     '</ul>\n'
                                                     '<h2>Saat farkı ve randevu planlaması</h2>\n'
                                                     '<p>Görüşme saatleri, Türkiye saati ile bulunduğunuz ülkenin saati birlikte yazılarak planlanır. Yaz saati uygulamasına geçişlerde saat farkı '
                                                     'değişebileceği için, bu dönemlerde randevu saatleri ayrıca teyit edilir. Çalışan ebeveynler için akşam saatleri ya da cumartesi günleri tercih '
                                                     'edilebilir; çocukların okul ve uyku saatleri de planlamada dikkate alınır.</p>\n'
                                                     '<h2>Nasıl başvurulur ve ödeme nasıl yapılır?</h2>\n'
                                                     "<p>Yurt dışından telefonla aramak ücretli ya da zor olabileceği için başvurularda WhatsApp'ı öneriyoruz. Mesajınızda bulunduğunuz ülkeyi, "
                                                     'çocuğunuzun yaşını ve kısaca hangi konuda destek almak istediğinizi yazmanız yeterlidir. Size uygun gün ve saatler, görüşme süreci ve ödeme '
                                                     'bilgileri WhatsApp üzerinden iletilir. Görüşmeler Türkçe yapılır; kültürel bağlamı baştan açıklamak zorunda kalmadan konuşabilirsiniz.</p>\n'
                                                     '<h2>Ebeveynlerin kendi yükü de konuşulur</h2>\n'
                                                     '<p>Yurt dışında çocuk büyütmek, ebeveynler için çoğu zaman görünmeyen bir yük taşır. Büyükanne ve büyükbabanın desteğinden uzak olmak, yeni bir '
                                                     'dilde okul ve resmi işlerle uğraşmak, bazen de eşlerden birinin yalnız kalması yorgunluğu artırır. Online ebeveyn danışmanlığında yalnızca '
                                                     'çocuğun ihtiyaçları değil, ebeveynlerin kendi duyguları ve yorgunluğu da ele alınır. Ebeveynin kendini daha dengede hissetmesi, çocukla kurulan '
                                                     'ilişkiye de doğrudan yansır.</p>',
                                             'sss': [('Görüşmeye yalnızca bir ebeveyn katılabilir mi?',
                                                      'Evet. Ebeveynlerden biri katılabileceği gibi iki ebeveyn birlikte de katılabilir. Mümkünse her iki ebeveynin de sürece dahil olması önerilir.'),
                                                     ('Ödemeyi nasıl yapacağım?', 'Ödeme bilgileri, randevu planlanırken WhatsApp üzerinden size iletilir.'),
                                                     ('Ergen çocuğumla da görüşme yapılabilir mi?',
                                                      'Evet. Ergenin yaşı ve isteğine göre kendisiyle de online görüşmeler planlanabilir; öncesinde ebeveynlerle ön görüşme yapılır.')],
                                             'tarih': '2026-10-27'}}

# Meta açıklama düzeltmeleri (27 Ekim SEO denetimi): 100–165 karakter, telefon numarası yok.
# Kaynaktaki açıklamanın yerine geçer (semt, hizmet ve içerik sayfaları).
ACIKLAMA = {
    '/umitkoy-psikolog/': "Ümitköy'e birkaç dakika mesafede, ücretsiz otoparklı ofisimizde yetişkin, çift, çocuk ve ergen görüşmeleri. Akşam ve hafta sonu randevu, online seçenek.",
    '/konutkent-psikolog/': "Konutkent'te Dumlupınar Bulvarı üzerindeki ofisimizde yetişkin, çift, çocuk ve ergen görüşmeleri. Ücretsiz otopark, akşam ve hafta sonu randevu.",
    '/incek-psikolog/': "İncek'e yakın ofisimizde çocuk, ergen, aile, çift ve yetişkin görüşmeleri. Ücretsiz otopark, akşam ve hafta sonu randevu, online görüşme seçeneği.",
    '/beysukent-psikolog/': "Beysukent'e yakın ofisimizde yetişkin, üniversite öğrencisi, çift ve ergen görüşmeleri. Akşam ve hafta sonu randevu, yüz yüze ya da online.",
    '/bilkent-psikolog/': "Bilkent ve Beytepe'ye yakın ofisimizde üniversite öğrencileri, akademisyenler ve yetişkinlerle yüz yüze ya da online görüşme. Akşam randevusu.",
    '/alacaatli-psikolog/': "Alacaatlı'ya yakın ofisimizde yetişkin, çift, aile, çocuk ve ergen görüşmeleri. Ücretsiz otopark, akşam ve hafta sonu randevu, online seçenek.",
    '/eryaman-psikolog/': "Eryaman ve Etimesgut'tan online psikolog görüşmesi ya da Yaşamkent ofisinde yüz yüze (araçla ~20–30 dk, ücretsiz otopark). Yetişkin, çift, çocuk ve ergen.",
    '/cayyolu-psikolog-fiyatlari/': "Çayyolu, Yaşamkent ve Konutkent'te psikolog seans ücretleri: bireysel, çift, aile, çocuk ve ergen görüşmelerinde ücreti belirleyen etkenler.",
    '/cayyolu-psikolojik-danismanlik-merkezi/': "RN Psikoloji Çayyolu: bireysel, çift, aile, çocuk ve ergen psikolojik danışmanlık merkezi. Konutkent ofisi, ücretsiz otopark, online görüşme.",
    '/cocuklarda-uyku-sorunlari/': "Çocuk yalnız uyuyamıyor, gece sık uyanıyor ya da kâbus görüyorsa ne yapmalı? Uyku düzeni, ekran ve kaygıyla ilişkisi üzerine ebeveyn rehberi.",
    '/ilk-terapi-seansi-rehberi/': "Psikoloğa ilk kez gidecekler için rehber: ilk seansta neler konuşulur, nasıl hazırlanılır, gizlilik nasıl korunur? Merak edilenler yanıtlarıyla.",
    '/randevu-sik-sorulan-sorular/': "RN Psikoloji Çayyolu'nda randevu ve ilk görüşme: ilk görüşmede neler yapılır, hangi uzmanla görüşmeli, nasıl randevu alınır? En sık sorular.",
    '/yalnizlik-hissi-ve-sosyal-geri-cekilme/': "Kalabalıklar içinde yalnız hissetmek ve insanlardan uzaklaşmak: nedenleri, yalnızlıkla baş etme yolları ve psikolojik desteğin ne zaman gerektiği.",
    '/yasamkent-psikolog/': "Yaşamkent'te yüz yüze psikolojik danışmanlık: yetişkin, çift, aile, çocuk ve ergen görüşmeleri. Ücretsiz otopark, Pazartesi–Pazar randevu.",
    '/yurt-disi-online-ebeveyn-danismanligi/': "Yurt dışında çocuk büyüten Türk ailelere Türkçe online ebeveyn danışmanlığı: iki dil, iki kültür, okul uyumu ve ergenlik dönemi.",
    '/basinda-biz/': "Basında RN Psikoloji: kurucu psikoloğumuz Rojin Nazik'in katıldığı TV programları, gazete röportajları ve uzman görüşleri bir arada.",
    '/galeri/': "RN Psikoloji Çayyolu ofisinden görüntüler: seans odaları ve bekleme alanından kareler. İlk görüşmenizden önce ofisimize göz atabilirsiniz.",
    '/gizlilik/': "RN Psikoloji Çayyolu gizlilik yaklaşımı: hangi bilgileri neden istediğimiz, bu bilgileri nasıl koruduğumuz ve haklarınız hakkında bilgilendirme.",
    '/kitaplarimiz/': "Kurucu psikoloğumuz Rojin Nazik'in kitapları: Bir Hayatla Evlenmek, Bir Odanın Ötesi ve Dengeyi Yakalamak. Kitaplar hakkında kısa bilgiler.",
    '/uzmanlarimiz/': "RN Psikoloji Çayyolu uzmanları: Psikolog Rojin Nazik ve Psikolog Elif Erdoğan. Uzmanlarımızın çalışma alanları ve görüşme yaptıkları konular.",
}

# Search Console'da görülen semt + ücret ve semt + psikiyatri aramaları için eksik bölümler (2026-10-28)
EKLER['/bilkent-psikolog/']['html'] += """
<h2>Bilkent psikolog fiyatları</h2>
<p>Görüşme ücretleri uzmana ve görüşme türüne (bireysel, çift, aile) göre değişir. Ücreti nelerin belirlediğini <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a> sayfamızda ayrıntılı anlattık; güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz. Görüşmelerin sıklığı ilk görüşmede, ders programınız ve ihtiyacınız birlikte düşünülerek planlanır.</p>
"""
EKLER['/eryaman-psikolog/']['html'] += """
<h2>Eryaman psikolog fiyatları</h2>
<p>Görüşme ücretleri uzmana ve görüşme türüne (bireysel, çift, çocuk-ergen, aile) göre değişir. Ücreti nelerin belirlediğini <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a> sayfamızda anlattık; Eryaman ve Etimesgut'tan arayanlar güncel ücreti WhatsApp'tan yazarak ya da telefonla öğrenebilir. Yüz yüze ve online görüşmenin ücret açısından bir farkı olup olmadığını da aynı görüşmede sorabilirsiniz.</p>
"""
EKLER['/umitkoy-psikolog/']['sss'] = EKLER['/umitkoy-psikolog/'].get('sss', []) + [
    ["Ümitköy'de psikiyatrist mi, psikolog mu görmeliyim?",
     "Psikiyatrist tıp doktorudur; gerekli gördüğünde ilaç yazabilir. Psikolog ilaç yazmaz; görüşmelerle duygu, düşünce ve ilişki örüntüleri üzerinde çalışır. Ofisimizde psikologlar görüşme yapar. Belirtileriniz çok yoğunsa ya da ilaç desteği gerekebileceğini düşünüyorsanız önce bir psikiyatriste başvurmanızı öneririz; psikiyatri takibi sürerken psikolojik destek de birlikte alınabilir."]]
EKLER['/cayyolu-cocuk-psikologu/']['sss'] = EKLER['/cayyolu-cocuk-psikologu/'].get('sss', []) + [
    ["Çocuk psikiyatristi ile çocuk psikoloğu arasındaki fark nedir?",
     "Çocuk ve ergen psikiyatristi tıp doktorudur ve gerektiğinde ilaç yazabilir. Çocuk psikoloğu ilaç yazmaz; oyun, görüşme ve ebeveyn danışmanlığıyla çocuğun duygu ve davranışları üzerinde çalışır. Ofisimizde çocuklarla psikologlar görüşür. Çocuğunuzun belirtileri çok yoğunsa ya da ilaç gerekip gerekmediği sorusu varsa önce bir çocuk ve ergen psikiyatristine başvurmanızı öneririz; iki destek birlikte de yürütülebilir."]]
for _p in ('/bilkent-psikolog/', '/eryaman-psikolog/', '/umitkoy-psikolog/', '/cayyolu-cocuk-psikologu/'):
    EKLER[_p]['tarih'] = '2026-10-28'

# 'ankara oyun terapisi fiyatları' (Search Console, 48 gösterim) için çocuk sayfasına ücret bölümü (2026-10-28)
EKLER['/cayyolu-cocuk-psikologu/']['html'] += """
<h2>Çayyolu oyun terapisi ve çocuk psikoloğu fiyatları</h2>
<p>Oyun terapisi ve çocuk görüşmelerinin ücreti; görüşmenin ebeveyn görüşmesi mi yoksa çocukla yapılan görüşme mi olduğuna, görüşme süresine ve kullanılan yönteme göre değişir. Oyun terapisinde süreç genellikle ebeveynlerle yapılan bir ilk görüşmeyle başlar; ardından çocukla düzenli oyun seansları ve aralarda ebeveyn görüşmeleri planlanır. Ücreti nelerin belirlediğini <a href="/cayyolu-psikolog-fiyatlari/">psikolog fiyatları</a> sayfamızda anlattık; güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz.</p>
"""
EKLER['/cayyolu-cocuk-psikologu/']['sss'] = EKLER['/cayyolu-cocuk-psikologu/'].get('sss', []) + [
    ["Oyun terapisi ücretleri neye göre değişir?", "Ücret; görüşmenin ebeveyn ya da çocuk görüşmesi olmasına, süresine ve kullanılan yönteme göre değişir. Güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz."]]

# 'çayyolu psikiyatrist' (79 gösterim, 10.8) ve 'çayyolu psikiyatri' (22) aramaları: ana sayfaya dokunmadan merkez sayfasında karşılanır (2026-10-28)
EKLER['/cayyolu-psikolojik-danismanlik-merkezi/']['html'] += """
<h2>Çayyolu'nda psikiyatrist mi, psikolog mu?</h2>
<p>Çayyolu'nda destek arayanların sık sorduğu sorulardan biri, bir psikiyatriste mi yoksa bir psikoloğa mı gitmeleri gerektiğidir. Psikiyatrist tıp doktorudur; gerekli gördüğünde ilaç yazabilir. Psikolog ilaç yazmaz; görüşmelerle duygu, düşünce ve ilişki örüntüleri üzerinde çalışır. Merkezimizde psikologlar görüşme yapar. Belirtileriniz çok yoğunsa ya da ilaç desteği gerekebileceğini düşünüyorsanız önce bir psikiyatriste başvurmanızı öneririz; psikiyatri takibi sürerken psikolojik destek de birlikte alınabilir.</p>
"""
EKLER['/cayyolu-psikolojik-danismanlik-merkezi/']['sss'] = EKLER['/cayyolu-psikolojik-danismanlik-merkezi/'].get('sss', []) + [
    ["Çayyolu'nda psikiyatrist var mı?", "Merkezimizde psikologlar görüşme yapar; ilaç yazılmaz. İlaç değerlendirmesi gerekebilecek durumlarda bir psikiyatri uzmanına başvurmanızı öneririz; psikolojik destek bu süreçle birlikte yürütülebilir."]]
EKLER['/cayyolu-psikolojik-danismanlik-merkezi/']['tarih'] = '2026-10-28'

# 28 Ekim — Çayyolu müşteri kelimeleri: hizmet + semt, hizmet + fiyat, eksik aramalar (Search Console)
_UC = "Ücreti nelerin belirlediğini <a href=\"/cayyolu-psikolog-fiyatlari/\">psikolog fiyatları</a> sayfamızda anlattık; güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz."
_OF = "Ofisimiz Konutkent'te, Dumlupınar Bulvarı üzerindedir; ücretsiz otopark vardır ve görüşmeler Pazartesi'den Pazar'a 09:00 – 22:00 arasında randevuyla yapılır."
def _ekle(yol, html, sss=()):
    EKLER[yol]['html'] += html
    EKLER[yol]['sss'] = EKLER[yol].get('sss', []) + [list(x) for x in sss]
    EKLER[yol]['tarih'] = '2026-10-28'

_ekle('/cayyolu-cift-terapisi/', """
<h2>Ümitköy, Yaşamkent ve İncek'ten gelen çiftler için</h2>
<p>Çift görüşmelerine Çayyolu'nun yanı sıra Ümitköy, Yaşamkent, Konutkent, İncek ve Beysukent'ten de pek çok çift geliyor. """ + _OF + """ İki kişinin de çalıştığı ailelerde ortak bir boş saat bulmak çoğu zaman en zor kısımdır; akşam ve hafta sonu randevuları bu yüzden çiftlerin en sık tercih ettiği saatlerdir. Bazı haftalarda biriniz şehir dışındaysa görüşme online da yapılabilir.</p>
<h2>Çayyolu çift terapisi fiyatları</h2>
<p>Çift terapisi ücreti; görüşmenin süresine, çift ya da bireysel görüşme olmasına ve yüz yüze ya da online yapılmasına göre değişir. Görüşmelerin hangi sıklıkla yapılacağı ilk görüşmede birlikte planlanır; bu da toplam maliyeti öngörmenizi kolaylaştırır. """ + _UC + """</p>
""", [("Çayyolu'nda çift terapisi ücretleri neye göre değişir?", "Ücret; görüşmenin süresine, çift ya da bireysel görüşme olmasına ve yüz yüze ya da online yapılmasına göre değişir. Güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz.")])

_ekle('/cayyolu-aile-terapisi/', """
<h2>Ümitköy, Yaşamkent ve İncek'teki aileler için aile terapisi</h2>
<p>Batı yakasında yaşayan aileler için okul, servis, kurs ve iş arasında geçen günlerde aile görüşmesine zaman ayırmak kolay değildir. """ + _OF + """ Okul çıkışı ve Cumartesi saatleri, çocuklarıyla birlikte gelen ailelerin en çok tercih ettiği saatlerdir. Aile üyelerinden biri farklı bir şehirdeyse görüşmeye online katılabilir.</p>
<h2>Çayyolu aile terapisi fiyatları</h2>
<p>Aile terapisi ücreti; görüşmeye katılan aile üyesi sayısına, görüşmenin süresine ve yüz yüze ya da online yapılmasına göre değişir. Bazı durumlarda tüm aileyle yapılan görüşmelerin yanında ebeveynlerle ya da çocukla ayrı görüşmeler de planlanır. """ + _UC + """</p>
""", [("Çayyolu'nda aile terapisi ücretleri neye göre değişir?", "Ücret; görüşmeye katılan aile üyesi sayısına, süresine ve yüz yüze ya da online yapılmasına göre değişir. Güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz.")])

_ekle('/cayyolu-cocuk-psikologu/', """
<h2>Ümitköy, Yaşamkent, İncek ve Konutkent'ten gelen aileler için çocuk ve ergen psikoloğu</h2>
<p>Çocuk ve ergen görüşmelerine Çayyolu'nun yanı sıra Ümitköy, Yaşamkent, Konutkent, İncek, Beysukent ve Alacaatlı'dan da aileler geliyor. """ + _OF + """ Okul çıkışına denk gelen saatler ve Cumartesi randevuları, çocukların okulunu aksatmadan görüşmelere devam edebilmesini sağlar.</p>
<h2>Travma sonrası çocuklarda oyun terapisi</h2>
<p>Kaza, deprem, yakın birinin kaybı, hastane süreci ya da ailede yaşanan ani bir değişim gibi zorlayıcı olaylardan sonra çocuklar yaşadıklarını çoğu zaman kelimelerle anlatamaz. Uyku sorunları, yeniden altını ıslatma, ebeveynden ayrılamama, öfke patlamaları ya da oyunda aynı sahneyi tekrar tekrar canlandırma bu dönemde görülebilir. Oyun terapisinde çocuk, kendini güvende hissettiği bir ortamda yaşadıklarını oyun yoluyla ifade eder; ebeveynlerle yapılan görüşmelerde ise evde çocuğa nasıl destek olunabileceği konuşulur. Belirtiler yoğunsa ya da uzun sürüyorsa bir çocuk ve ergen psikiyatristine de başvurulması önerilir.</p>
""", [("Travma yaşamış çocuklar için oyun terapisi uygun mu?", "Zorlayıcı bir olaydan sonra çocuklar yaşadıklarını çoğu zaman oyun yoluyla ifade eder; oyun terapisi bu ifadeye güvenli bir alan açar. Süreç ebeveyn görüşmeleriyle birlikte yürütülür; belirtiler yoğunsa çocuk ve ergen psikiyatristine de başvurulması önerilir.")])

_ekle('/bireysel-danismanlik/', """
<h2>Çayyolu'nda bireysel terapi: kimler başvuruyor?</h2>
<p>Bireysel görüşmelere en sık kaygı ve stres, özgüven, ilişki sorunları, iş ve aile arasında sıkışmışlık, kayıp ve yaşam geçişleri gibi konularla başvuruluyor. Çayyolu, Ümitköy, Yaşamkent, Konutkent ve İncek'ten gelen yetişkinler için """ + _OF[0].lower() + _OF[1:] + """ İş çıkışı ve Cumartesi saatleri, çalışan yetişkinlerin görüşmelere düzenli devam edebilmesini kolaylaştırır.</p>
<h2>Çayyolu bireysel terapi fiyatları</h2>
<p>Bireysel terapi ücreti; görüşmenin süresine, sıklığına ve yüz yüze ya da online yapılmasına göre değişir. Görüşmelerin hangi sıklıkla yapılacağı ilk görüşmede birlikte belirlenir. """ + _UC + """</p>
""", [("Çayyolu'nda bireysel terapi ücretleri neye göre değişir?", "Ücret; görüşmenin süresine, sıklığına ve yüz yüze ya da online yapılmasına göre değişir. Güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz.")])

_ekle('/beysukent-psikolog/', """
<h2>Beysukent psikoloji ve psikolojik danışmanlık</h2>
<p>Beysukent'te psikolojik danışmanlık arayanlar için ofisimiz araçla kısa bir mesafededir. """ + _OF + """ Yetişkinler için bireysel görüşmeler, çiftler için çift terapisi, aileler için çocuk ve ergen görüşmeleri aynı ofiste planlanabilir; bu, bir aile içinde farklı ihtiyaçları olan kişilerin aynı yere gelebilmesini kolaylaştırır.</p>
""", [("Beysukent'ten ofisinize nasıl gelebilirim?", "Ofisimiz Konutkent'te, Dumlupınar Bulvarı üzerindedir; Beysukent'ten araçla kısa sürede ulaşılır ve ücretsiz otopark vardır. Görüşmeler Pazartesi'den Pazar'a randevuyla yapılır.")])

_ekle('/yasamkent-psikolog/', """
<h2>Yaşamkent psikolojik danışmanlık merkezi</h2>
<p>RN Psikoloji'nin batı yakasındaki ofisi Yaşamkent'e en yakın psikolojik danışmanlık merkezlerinden biridir. Merkezimizde yetişkinler, çiftler, aileler, çocuklar ve ergenlerle görüşme yapan psikologlar aynı çatı altında çalışır; bu sayede ilk görüşmede ihtiyacınıza en uygun uzmanla eşleşmeniz kolaylaşır. """ + _OF + """</p>
""", [("Yaşamkent'te psikolojik danışmanlık merkeziniz var mı?", "Batı yakasındaki ofisimiz Konutkent'te, Dumlupınar Bulvarı üzerindedir ve Yaşamkent'e çok yakındır. Yetişkin, çift, aile, çocuk ve ergen görüşmeleri aynı ofiste yapılır.")])

# 28 Ekim paketi: 7 yaş kaygı yazısı güçlendirmesi (rakip boşluğu '7 yaş kaygı bozukluğu tedavisi' 210/ay; kullanıcı 'her şeyi onaylıyoruz' dedi)
EKLER['/7-yasinda-cocukta-kaygi/'] = {'tarih': '2026-10-28', 'html': '\n<h2>Kaygı ne zaman olağan düzeyi aşar?</h2>\n<p>Her çocuk zaman zaman endişelenir; önemli olan kaygının sıklığı, süresi ve çocuğun hayatını ne kadar daralttığıdır. Ebeveynlerin kendi başına bir "kaygı bozukluğu" ayrımı yapması beklenmez; bu değerlendirme bir uzmanla birlikte yapılır. Yine de aşağıdaki işaretler, kaygının olağan düzeyin ötesine geçmiş olabileceğini düşündürebilir:</p>\n<ul>\n<li>Kaygı haftalardır neredeyse her gün sürüyor ve azalmak yerine artıyor.</li>\n<li>Çocuk okula gitmemek, arkadaş doğum gününe katılmamak gibi kaçınmalarla günlük hayatını belirgin biçimde sınırlıyor.</li>\n<li>Güvence ihtiyacı o kadar arttı ki gün boyu aynı sorular tekrarlanıyor ve verilen cevaplar onu rahatlatmıyor.</li>\n<li>Bedensel şikâyetler sık tekrarlıyor ve çocuk doktoru tıbbi bir neden bulmadı.</li>\n<li>Kaygı uykuyu, iştahı ya da aile düzenini belirgin biçimde etkilemeye başladı.</li>\n</ul>\n<p>Bu işaretlerden biri ya da birkaçı tanıdık geliyorsa, bir çocuk psikoloğuyla görüşmek durumu birlikte anlamanın en sağlıklı yoludur.</p>\n<h2>Destek süreci nasıl ilerler?</h2>\n<p>Bu yaştaki çocuklarla çalışmak, yetişkinlerle yapılan görüşmelerden farklıdır. Süreç genellikle şu adımlarla ilerler:</p>\n<p><b>Ebeveyn görüşmesi.</b> İlk görüşmeye çoğunlukla yalnızca ebeveynler gelir. Kaygının ne zaman başladığı, hangi durumlarda arttığı, okul ve ev düzeni, ailede yaşanan değişiklikler konuşulur.</p>\n<p><b>Çocukla tanışma.</b> Çocukla yapılan görüşmeler oyun, çizim ve hikâye üzerinden ilerler. Yedi yaşındaki bir çocuk duygusunu her zaman sözle anlatamaz; oyun ve resim, iç dünyasını anlamanın en doğal yoludur.</p>\n<p><b>Kaygıyı tanımak.</b> Çocuğa yaşına uygun bir dille kaygının ne olduğu, bedende nasıl hissedildiği ve neden "alarm" gibi çalıştığı anlatılır. Kaygıya bir isim ya da karakter vermek, çocuğun onunla arasına mesafe koymasına yardım eder.</p>\n<p><b>Küçük adımlarla yüzleşme.</b> Kaçınılan durumlar, çocuğun hızına uygun küçük adımlara bölünür. Her adım ebeveynle birlikte planlanır ve evde uygulanır.</p>\n<p><b>Okulla iş birliği.</b> Ailenin onayıyla öğretmen ve rehberlik servisiyle iletişim kurulabilir; sabah vedalaşması ya da sınıf içi destek gibi konularda ortak bir tutum belirlenir.</p>\n<p>Sürecin ne kadar süreceği çocuğa ve ailenin ihtiyacına göre değişir; ilerleme düzenli aralıklarla ebeveynle birlikte değerlendirilir.</p>\n', 'sss': [['Çocuğuma psikoloğa gideceğini nasıl anlatmalıyım?', '"Duygularımızı anlamamıza yardım eden biriyle tanışacağız; birlikte oyun oynayıp konuşacaksınız" gibi kısa ve sakin bir açıklama yeterlidir. Ceza ya da "sorunlu olduğun için" gibi bir çerçeveden kaçının.'], ['Görüşmelerde ebeveyn de yer alır mı?', 'Evet. Bu yaşta ebeveynin süreçteki rolü büyüktür; evde yapılacak küçük adımlar ve tutarlı yaklaşım, görüşmelerde konuşulanların günlük hayata taşınmasını sağlar.'], ['Kaygı kendiliğinden geçer mi?', 'Hafif ve kısa süreli kaygılar çoğu çocukta zamanla azalır. Ancak kaygı haftalardır sürüyor ve çocuğun hayatını daraltıyorsa beklemek yerine bir uzmanla görüşmek daha faydalı olur.'], ['Kardeşleri ya da diğer aile bireyleri bu süreçte ne yapmalı?', 'Kaygılı çocuğun durumu evdeki herkesi etkiler. Kardeşlerin çocuğu "korkak" diye etiketlememesi, aile bireylerinin aynı tutumu sürdürmesi ve küçük cesaret adımlarının fark edilip takdir edilmesi süreci destekler. Ebeveynler kendi aralarında farklı yaklaşıyorsa, bunu çocuğun yanında değil, kendi aralarında konuşmaları önemlidir.'], ['Okul öğretmenine kaygıyı anlatmalı mıyım?', 'Çoğu durumda evet. Öğretmenin çocuğun sabahları zorlandığını ya da söz almaktan çekindiğini bilmesi, sınıfta daha anlayışlı ve tutarlı bir yaklaşım geliştirmesini kolaylaştırır. Ne kadar bilgi paylaşılacağına aile karar verir; ayrıntıya girmeden kısa bir bilgilendirme çoğu zaman yeterlidir.']]}

# 2 Kasım — semt rakip analizi: harita iğnesi + 'İnsanlar şunları da soruyor' cevapları (fiyat rakamı yok)
_MQ = "RN+Psikoloji+%C3%87ayyolu,+Dumlup%C4%B1nar+Bulvar%C4%B1+No:399,+06810+%C3%87ankaya%2FAnkara"
def _harita(semt, semt_q):
    return ('\n<h2>%s\'ten ofisimize yol tarifi</h2>\n<p>RN Psikoloji Çayyolu · Konutkent, Dumlupınar Bulvarı No:399 Kat:28 D:121, 06810 Çankaya / Ankara. '
            '<a href="https://www.google.com/maps/dir/?api=1&amp;origin=%s,+Ankara&amp;destination=%s" rel="noopener">%s\'ten yol tarifini Google Haritalar\'da aç</a>.</p>\n'
            '<div style="position:relative;width:100%%;aspect-ratio:16/9;border-radius:16px;overflow:hidden;margin-top:12px"><iframe title="RN Psikoloji Çayyolu ofisi haritası" '
            'src="https://www.google.com/maps?q=%s&amp;output=embed" style="position:absolute;inset:0;width:100%%;height:100%%;border:0" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>\n'
            ) % (semt, semt_q, _MQ, semt, _MQ)
_UCRET_H = """
<h2>1 seans psikolog ücreti neye göre değişir?</h2>
<p>Bir görüşmenin ücreti; görüşmenin türüne (bireysel, çift, aile, çocuk-ergen), süresine, yüz yüze ya da online yapılmasına ve görüşmeyi yapan uzmana göre değişir. Bu yüzden internette gördüğünüz tek bir rakam sizin durumunuza uymayabilir. """ + _UC + """</p>
"""
_UCRETSIZ_H = """
<h2>Ankara'da ücretsiz psikolojik destek nerede bulunur?</h2>
<p>Bütçe nedeniyle özel bir ofise başvuramıyorsanız da destek almanın yolları vardır: devlet ve şehir hastanelerinin psikiyatri polikliniklerine MHRS üzerinden randevu alınabilir; bazı belediyelerin aile ve sosyal destek merkezlerinde psikolojik danışmanlık verilir; üniversite öğrencileri kendi üniversitelerinin psikolojik danışmanlık birimlerine başvurabilir. Hizmetin kimlere ve hangi koşullarla verildiğini başvurmadan önce ilgili kurumdan öğrenmenizi öneririz. Acil bir durumda 112'yi arayın.</p>
"""
_COCUK_H = """
<h2>Çocuk ne zaman psikoloğa götürülmeli?</h2>
<p>Uyku, iştah, okul ya da arkadaş ilişkilerinde haftalardır süren ve azalmayan bir değişiklik; yaşına uymayan öfke patlamaları, yoğun korku ya da kaçınma; okulun ya da öğretmenin dile getirdiği bir endişe; ailede boşanma, taşınma veya kayıp gibi büyük bir değişiklik sonrası zorlanma, bir uzmana danışmak için yeterli nedenlerdir. İlk görüşmeye çoğu zaman yalnızca ebeveynler gelir; ayrıntılar için <a href="/cayyolu-cocuk-psikologu/">çocuk ve ergen psikoloğu</a> sayfamıza bakabilirsiniz.</p>
"""
_CIFT_H = """
<h2>Kimler çift terapisi almalı?</h2>
<p>Çift terapisi yalnızca ayrılığın eşiğindeki çiftler için değildir. Aynı tartışmaları tekrar tekrar yaşayan, iletişimi kopmuş, güven sarsıntısı yaşamış, çocuk sonrası ya da taşınma gibi bir değişimle zorlanan ya da evlilik öncesi beklentilerini konuşmak isteyen çiftler de başvurur. Partnerlerden biri gelmek istemiyorsa önce bireysel görüşmeyle başlamak mümkündür. Ayrıntılar: <a href="/cayyolu-cift-terapisi/">Çayyolu çift terapisi</a>.</p>
"""
_PAA = {
 '/umitkoy-psikolog/': ('Ümitköy', 'Ümitköy', _UCRET_H + _COCUK_H + _UCRETSIZ_H,
    [("Ümitköy'de 1 seans psikolog ücreti ne kadar?", "Ücret; görüşmenin türüne, süresine, yüz yüze ya da online yapılmasına ve uzmana göre değişir. Güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz."),
     ("Ümitköy'den ofisinize ne kadar sürede gelinir?", "Ofisimiz Konutkent'te, Dumlupınar Bulvarı üzerindedir; Ümitköy'den araçla birkaç dakikada ulaşılır ve ücretsiz otopark vardır.")]),
 '/yasamkent-psikolog/': ('Yaşamkent', 'Ya%C5%9Famkent', _UCRET_H + _CIFT_H + _UCRETSIZ_H,
    [("Yaşamkent'te psikolog ücretleri neye göre değişir?", "Ücret; görüşmenin türüne, süresine, yüz yüze ya da online yapılmasına ve uzmana göre değişir. Güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz.")]),
 '/konutkent-psikolog/': ('Konutkent', 'Konutkent', _UCRET_H + _CIFT_H + _COCUK_H,
    [("Konutkent'te psikolog var mı?", "Evet. Ofisimiz Konutkent'te, Dumlupınar Bulvarı No:399 Kat:28'dedir; ücretsiz otopark vardır ve görüşmeler Pazartesi'den Pazar'a 09:00 – 22:00 arasında randevuyla yapılır.")]),
 '/beysukent-psikolog/': ('Beysukent', 'Beysukent', _UCRET_H + _UCRETSIZ_H,
    [("Beysukent'te 1 seans psikolog ücreti ne kadar?", "Ücret; görüşmenin türüne, süresine, yüz yüze ya da online yapılmasına ve uzmana göre değişir. Güncel ücreti WhatsApp'tan yazarak ya da arayarak öğrenebilirsiniz.")]),
 '/incek-psikolog/': ('İncek', '%C4%B0ncek', _COCUK_H + _UCRET_H,
    [("İncek'te çocuk psikoloğu var mı?", "Ofisimiz İncek'e araçla kısa mesafede, Konutkent'tedir. Çocuk ve ergen görüşmeleri yapan psikologlarımız vardır; ilk görüşmeye çoğu zaman yalnızca ebeveynler gelir.")]),
 '/bilkent-psikolog/': ('Bilkent', 'Bilkent', """
<h2>Bilkent Şehir Hastanesi'nde psikolog var mı?</h2>
<p>Ankara Bilkent Şehir Hastanesi'nde psikiyatri poliklinikleri bulunur; randevu MHRS üzerinden alınır. Hastanelerde psikolojik değerlendirme ve testler genellikle psikiyatri hekiminin yönlendirmesiyle yapılır ve düzenli, haftalık terapi görüşmesi için randevu bulmak zaman alabilir. Düzenli psikoterapi görüşmesi arayanlar özel bir ofise de başvurabilir; psikiyatri takibi sürerken psikolojik destek birlikte yürütülebilir. Acil bir durumda 112'yi arayın.</p>
""" + _UCRET_H + _UCRETSIZ_H,
    [("Bilkent Şehir Hastanesi'nde psikolog var mı?", "Hastanede psikiyatri poliklinikleri bulunur ve randevu MHRS üzerinden alınır; psikolojik değerlendirme genellikle hekimin yönlendirmesiyle yapılır. Düzenli psikoterapi için özel bir ofise de başvurulabilir; iki destek birlikte yürütülebilir.")]),
}
for _y, (_s, _q, _h, _f) in _PAA.items():
    _ekle(_y, (_h + _harita(_s, _q)).replace('%', '%%'), _f)
    EKLER[_y]['tarih'] = '2026-11-02'

# 4 Kasım 2026 paketi (uzman onaylı): Ümitköy'de psikolog mu psikiyatrist mi
EKLER['/umitkoy-psikolog/']['html'] += '\n<h2>Ümitköy\'de psikolog mu, psikiyatrist mi?</h2>\n<p>Ümitköy ve çevresinde destek arayan birçok kişi, ilk adımda psikologla mı yoksa psikiyatristle mi görüşmesi gerektiğini merak eder. İki meslek de ruh sağlığı alanında çalışır; ancak eğitimleri, yetkileri ve çalışma biçimleri farklıdır.</p>\n<p><b>Psikiyatrist</b>, tıp fakültesini bitirdikten sonra psikiyatri uzmanlığı yapmış bir hekimdir. Tıbbi tanı koyabilir, sağlık raporu düzenleyebilir ve ilaç tedavisi başlatabilir. Gerekli durumlarda tetkik isteyebilir ve hastane yatışını değerlendirebilir.</p>\n<p><b>Psikolog</b> ise psikoloji eğitimi almış, görüşme yoluyla çalışan bir uzmandır. Duyguları, düşünce ve davranış örüntülerini, ilişkileri ve yaşam olaylarının etkisini ele alır. Psikologlar tanı koymaz ve ilaç yazmaz; destek, düzenli psikolojik görüşmeler aracılığıyla verilir.</p>\n<p>RN Psikoloji Çayyolu şubesinde psikologlarla görüşme yapılmaktadır; psikiyatri hizmeti ve ilaç tedavisi verilmez. İlk görüşmede ilaç tedavisi ya da tıbbi değerlendirme gerektirebilecek bir durum fark edilirse, bu açıkça konuşulur ve bir psikiyatriste başvurmanız önerilir.</p>\n<h2>Hangi durumda kime başvurulur?</h2>\n<p>Aşağıdaki liste kesin bir ayrım değil, ilk adımı atarken yol gösterici olması için hazırlandı.</p>\n<p>Önce bir psikologla görüşmek çoğu zaman uygun olabilir:</p>\n<ul>\n<li>İlişki sorunları, evlilikte iletişim güçlükleri ya da ayrılık süreci,</li>\n<li>İş stresi, tükenmişlik ve yoğun tempoyla baş etmekte zorlanma,</li>\n<li>Ebeveynlik soruları, çocuk ve ergenin davranışlarıyla ilgili kaygılar,</li>\n<li>Kayıp, yas ya da hayatı zorlayan bir değişimin ardından yaşanan duygular,</li>\n<li>Günlük hayatı kısmen etkileyen kaygı, gerginlik ve kararsızlık.</li>\n</ul>\n<p>Bir psikiyatrist değerlendirmesi öncelikli olabilir:</p>\n<ul>\n<li>Belirtiler çok yoğunsa ve kişi işini, okulunu ya da evdeki sorumluluklarını sürdüremiyorsa,</li>\n<li>Uzun süredir uyku ve iştahta belirgin bozulma varsa,</li>\n<li>Gerçeklikten kopma, sesler duyma ya da başkalarının görmediği şeyleri görme gibi deneyimler yaşanıyorsa,</li>\n<li>Daha önce psikiyatrik ilaç kullanılmış ve takip gerekiyorsa,</li>\n<li>Kişi kendine ya da başkalarına zarar verme düşünceleri taşıyorsa.</li>\n</ul>\n<p>Kendine zarar verme riski varsa randevu beklenmemelidir; vakit kaybetmeden 112\'yi arayın ya da en yakın acil servise başvurun.</p>\n<p>Kararsız kaldığınızda kendinize şu soruları sormak da yol gösterici olabilir: Yaşadıklarım günlük işlerimi yapmamı tamamen engelliyor mu? Uykum ve iştahım haftalardır belirgin biçimde bozuk mu? Daha önce bir psikiyatrist tarafından takip edildim mi? Bu sorulardan birine "evet" diyorsanız önce bir psikiyatrist değerlendirmesi almak uygun olabilir. Yanıtlarınız "hayır" ise ve daha çok ilişkiler, stres ya da duygularla baş etme konusunda destek arıyorsanız, bir psikologla başlamak çoğu zaman yeterli bir ilk adımdır.</p>\n<h2>Psikolog ve psikiyatrist birlikte çalışabilir mi?</h2>\n<p>Evet. Birçok durumda iki uzmanın birbirini tamamladığı bir süreç daha bütünlüklü bir destek sunar. Psikiyatrist ilaç tedavisini ve tıbbi takibi yürütürken, psikolog düzenli görüşmelerle kişinin duygularını anlamasına, baş etme becerileri geliştirmesine ve günlük hayatına uyum sağlamasına destek olur.</p>\n<p>Bir psikiyatristin takibindeyken psikolojik destek almak istiyorsanız, ilk görüşmede bunu belirtmeniz yeterlidir. Kullandığınız ilaçları ve hekiminizin önerilerini paylaşmanız, sürecin uyumlu ilerlemesine yardımcı olur; ilaçla ilgili tüm kararlar hekiminizle birlikte verilir.</p>\n<p>Hangi uzmana başvuracağınızdan emin değilseniz, telefonla ulaştığınızda durumunuzu kısaca anlatmanız yeterlidir. Size uygun yol birlikte konuşulur; psikolojik görüşme uygun görünmüyorsa bunu açıkça söyler ve psikiyatriste başvurmanızı öneririz.</p>\n'
EKLER['/umitkoy-psikolog/']['tarih'] = '2026-11-04'

EKLER['/cayyolu-cocuk-psikologu/']['html'] += """
<h2>Kazanmayı ve kaybetmeyi öğrenmek</h2>
<p>Okul çağındaki çocuklarda öfke ve hayal kırıklığı çoğu zaman oyunlarda, sporda ya da tuttukları takımın maçlarında görünür hâle gelir. Kaybettiğinde uzun süre ağlayan, öfkelenen ya da okulda şakalardan çok etkilenen bir çocuğa evde nasıl yaklaşılabileceğini <a href="/takimi-kaybedince-aglayan-cocuk/">takımı kaybedince ağlayan çocuk</a> yazımızda anlattık.</p>
"""
EKLER['/kisilik-orgutlenmesi-duzeyi-bozuklugun-siddeti/']['html'] += """
<h2>Bu kavram ilk görüşmede nasıl kullanılır?</h2>
<p>İlk görüşmelerde uzman, kişinin nasıl biri olduğuna dair hızlı bir hüküm vermez. Bunun yerine sizi zorlayan durumları, ilişkilerinizi, zor duygularla nasıl baş ettiğinizi ve günlük hayatınızın ne kadar etkilendiğini birlikte konuşursunuz. Kişilik örgütlenmesine dair izlenim, bu konuşmalar sürdükçe yavaş yavaş netleşir ve gerektiğinde değişebilir.</p>
<p>Bu bilgi, görüşmelerin hangi hızda ilerleyeceğini ve önce hangi konuya odaklanılacağını belirlemeye yardımcı olur. Bazı kişiler için önce günlük düzeni ve duyguları yatıştırmak, bazıları için ise geçmiş deneyimlerin bugüne etkisini anlamak öncelikli olabilir. Hangisi olursa olsun, amaç sizi bir kalıba sokmak değil, size uygun bir çalışma biçimi bulmaktır.</p>
<p>Belirtiler çok yoğunsa ya da günlük hayatınızı sürdürmekte zorlanıyorsanız uzman sizi bir psikiyatri değerlendirmesine de yönlendirebilir. Psikologlar tanı koymaz ve ilaç yazmaz; gerektiğinde iki uzmanın birlikte çalışması süreci daha güvenli kılar.</p>
"""
EKLER['/cayyolu-cocuk-psikologu/']['tarih'] = '2026-11-04'
EKLER['/kisilik-orgutlenmesi-duzeyi-bozuklugun-siddeti/']['tarih'] = '2026-11-04'

EKLER['/incek-psikolog/']['html'] += '\n<h2>İncek\'ten çift ve evlilik danışmanlığı</h2>\n<p>İncek\'te yaşayan çiftler, ilişkilerindeki iletişim sorunları, sık tartışmalar ya da birbirinden uzaklaşma hissi için Yaşamkent ofisimizde çift görüşmesi yapabilir. Yoğun iş temposu, çocuk bakımının getirdiği yorgunluk ya da yeni bir eve ve çevreye uyum gibi dönemler, ilişkide fark edilmeden biriken gerginliklere yol açabilir.</p>\n<p>Çift görüşmelerinde amaç kimin haklı olduğunu belirlemek değil, iki tarafın da kendini anlaşılmış hissettiği bir konuşma zemini kurmaktır. İlk görüşmelerde ilişkinin hikâyesi, tekrar eden tartışma döngüleri ve her iki tarafın beklentileri konuşulur. Görüşmelerin bir kısmı birlikte, gerektiğinde bir kısmı ayrı ayrı planlanabilir.</p>\n<h2>Ebeveynler birlikte başvurabilir mi?</h2>\n<p>Evet. Çocukla ilgili bir konuda destek almak isteyen ebeveynlerin ilk görüşmeye birlikte gelmesi çoğu zaman işi kolaylaştırır. İki ebeveynin gözlemleri bir araya geldiğinde çocuğun evde, okulda ve arkadaş ortamında nasıl bir tablo çizdiği daha net görülür.</p>\n<p>Bazen asıl zorluk, ebeveynlerin çocuk yetiştirme konusunda farklı düşünmesidir. Biri daha net kurallar isterken diğeri daha esnek davranmak isteyebilir. Bu farklılıkları ortak bir yaklaşıma dönüştürmek için ebeveyn danışmanlığı görüşmeleri planlanabilir. Bu konuyu ayrıntılı anlattığımız <a href="/ebeveynler-cocuk-yetistirmede-anlasamiyorsa/">ebeveynler çocuk yetiştirmede anlaşamıyorsa</a> yazımız size yol gösterebilir.</p>\n<p>Ebeveynlerden yalnızca birinin gelebildiği durumlarda da görüşme yapılabilir; diğer ebeveynin süreç hakkında bilgilendirilmesi ve mümkünse ilerleyen görüşmelere katılması önerilir.</p>\n<h2>İş ve ev arasında sıkışan yetişkinler için</h2>\n<p>İncek\'te yaşayan pek çok yetişkin, gün içinde şehrin farklı bölgelerine gidip gelir. Uzun iş günleri, trafikte geçen zaman ve eve dönünce başlayan ikinci mesai, kişinin kendine ayırabileceği zamanı daraltır. Bu durum zamanla tükenmişlik, sabırsızlık, uyku sorunları ya da "hiçbir şeye yetişemiyorum" duygusuyla kendini gösterebilir.</p>\n<p>Bireysel görüşmelerde stresin hangi alanlarda yoğunlaştığı, kişinin kendi ihtiyaçlarını nasıl ertelediği ve günlük hayatta uygulanabilecek küçük değişiklikler birlikte ele alınır. Hafta içi akşam saatlerinde ve hafta sonunda da görüşme yapılabildiği için iş programınıza uygun bir zaman bulmak çoğu zaman mümkündür.</p>\n<h2>Ergenlik çağındaki gençler için</h2>\n<p>İncek\'te yaşayan ailelerin sık başvurduğu konulardan biri de ergenlik dönemidir. Okul baskısı, arkadaşlık ilişkileri, ekran kullanımı ya da odaya kapanma gibi konularda gençle ayrı görüşmeler yapılır; ebeveynlerle de süreç boyunca düzenli bilgi paylaşımı sürdürülür. Gencin mahremiyetine saygı gösterilirken güvenliği ilgilendiren durumlarda ebeveynler mutlaka bilgilendirilir. İlk adımda genci ikna etmek zor geliyorsa, önce ebeveynlerle görüşmek de bir başlangıç olabilir.</p>\n<h2>İlk görüşmeye birlikte mi, ayrı mı gelmeli?</h2>\n<p>Kimin geleceğine karar vermek zor olabilir. Kısaca şöyle düşünebilirsiniz:</p>\n<ul>\n<li>Konu çift ilişkisiyse ilk görüşmeye birlikte gelmek genellikle daha uygundur.</li>\n<li>Konu çocuksa, çocuğun yaşına göre önce ebeveynlerle görüşülür; çocukla görüşme sonraki adımda planlanır.</li>\n<li>Konu sizin kendi yaşadıklarınızsa, bireysel görüşmeyle başlamak en doğal yoldur.</li>\n</ul>\n<p>Emin olamadığınızda telefonla ulaştığınızda durumunuzu kısaca anlatmanız yeterlidir; size uygun görüşme biçimi ve uzman birlikte belirlenir. Görüşmeler Konutkent\'te, Dumlupınar Bulvarı No:399\'daki Yaşamkent ofisimizde yapılır; ofisimizde ücretsiz otopark bulunur.</p>\n'
EKLER['/incek-psikolog/']['tarih'] = '2026-11-06'

EKLER['/beysukent-psikolog/']['html'] += "\n<h2>Beysukent'ten çiftler ve evliler için</h2>\n<p>Beysukent'ten başvuran danışanlarımızın bir kısmı da ilişkilerinde zorlanan çiftlerdir. Sık tekrarlayan tartışmalar, birbirine yabancılaşma hissi, güven sarsıntısı ya da ilk çocuğun gelişiyle değişen roller, çift görüşmelerinde en sık konuşulan konular arasındadır.</p>\n<p>Çift görüşmelerinde amaç iki tarafın da kendini dinlenmiş hissettiği bir zemin kurmak ve tekrar eden döngüleri birlikte fark etmektir. İlk görüşmede ilişkinin hikâyesi ve beklentiler konuşulur; görüşmelerin bir kısmı birlikte, gerektiğinde bir kısmı ayrı ayrı planlanabilir. Eşlerden biri görüşmeye gelmek istemiyorsa, önce bireysel bir görüşmeyle başlamak da mümkündür.</p>\n<h2>Çalışan yetişkinler ve tükenmişlik</h2>\n<p>Beysukent'te yaşayan pek çok yetişkin gün içinde şehrin farklı bölgelerinde çalışır. Uzun mesailer, iş ile ev arasında geçen zaman ve evdeki sorumluluklar bir araya geldiğinde kişi kendine ayıracak vakit bulamaz. Bu durum zamanla tükenmişlik, sabırsızlık, uyku sorunları ya da sevdiği şeylerden keyif alamama ile kendini gösterebilir.</p>\n<p>Bireysel görüşmelerde stresin kaynakları, kişinin kendi ihtiyaçlarını nasıl ertelediği ve günlük hayatta uygulanabilecek küçük değişiklikler ele alınır. Hafta içi akşam saatlerinde ve hafta sonunda da görüşme yapılabildiği için iş programına uygun bir zaman bulmak çoğu zaman mümkündür; yoğun haftalarda online görüşme de bir seçenektir.</p>\n<h2>Okul öncesi ve ilkokul çağındaki çocuklar için</h2>\n<p>Sayfamızda ergenlik çağındaki gençlerden söz ettik; daha küçük çocuklar için de destek almak mümkündür. Okula uyum, ayrılma kaygısı, öfke nöbetleri, uyku sorunları, kardeş kıskançlığı ya da ailede yaşanan bir değişikliğe uyum, küçük çocuklarla en sık çalışılan konular arasındadır.</p>\n<p>Küçük yaştaki çocuklarla görüşmelerde oyun önemli bir yer tutar; çocuk duygularını çoğu zaman oyun ve resim aracılığıyla ifade eder. Süreç ebeveyn görüşmesiyle başlar: çocuğun gelişimi, evdeki düzen ve ebeveynlerin gözlemleri konuşulur. Ardından çocukla görüşmeler planlanır ve ebeveynlerle düzenli bilgi paylaşımı sürdürülür.</p>\n<h2>Ailece yaşanan geçiş dönemleri</h2>\n<p>Taşınma, yeni bir kardeşin doğumu, ebeveynlerden birinin iş değişikliği, ayrılık ya da bir yakının kaybı gibi dönemler, ailedeki herkesin dengesini etkileyebilir. Bu dönemlerde çocuklar huzursuzluk, uyku sorunları ya da okulda dikkat güçlüğü yaşayabilir; yetişkinler ise sabırsızlık ve yorgunluk hissedebilir. Aile görüşmeleri, herkesin yaşadığını ifade edebileceği ve yeni düzene birlikte uyum sağlanabileceği bir alan sunar.</p>\n<h2>Görüşmelerde gizlilik</h2>\n<p>İlk kez başvuran pek çok kişi, görüşmelerde konuşulanların kimlerle paylaşılacağını merak eder. Görüşmelerde konuşulanlar gizlidir ve danışanın onayı olmadan üçüncü kişilerle paylaşılmaz. Çocuk ve ergen görüşmelerinde ebeveynlerle genel bilgi paylaşılır; çocuğun ya da bir başkasının güvenliğini ilgilendiren durumlar ise bu ilkenin istisnasıdır.</p>\n<h2>Hangi uzmanla başlamalı?</h2>\n<p>Beysukent'ten ilk kez başvuruyorsanız kiminle görüşeceğinizi bilmemeniz çok olağandır. Telefonla ulaştığınızda durumunuzu kısaca anlatmanız yeterlidir; yaşa, konuya ve sizin tercihinize göre uygun uzman ve görüşme biçimi birlikte belirlenir.</p>\n<ul>\n<li>Konu çift ilişkisiyse ilk görüşmeye birlikte gelmek genellikle daha uygundur.</li>\n<li>Konu küçük bir çocuksa ilk görüşme ebeveynlerle yapılır.</li>\n<li>Konu sizin kendi yaşadıklarınızsa bireysel görüşmeyle başlanır.</li>\n</ul>\n<p>Görüşmeler Konutkent'te, Dumlupınar Bulvarı No:399'daki Yaşamkent ofisimizde yapılır; ofisimizde ücretsiz otopark bulunur.</p>\n"
EKLER['/beysukent-psikolog/']['tarih'] = '2026-11-08'

EKLER['/umitkoy-psikolog/']['html'] += '\n<h2>Ümitköy\'deki ebeveynler için: çocuk dışlandığında</h2>\n<p>Okulda bir doğum günü partisine çağrılmamak ya da oyunlara alınmamak, çocuklar için derin bir kırgınlık olabilir. Çocuğunuzun duygularına nasıl eşlik edebileceğinizi ve hangi durumlarda destek almanın iyi olacağını <a href="/cocuk-partiye-cagrilmadiginda/">çocuğunuz doğum günü partisine çağrılmadığında</a> yazımızda anlattık.</p>\n'
EKLER['/umitkoy-psikolog/']['tarih'] = '2026-11-08'

EKLER['/konutkent-psikolog/']['html'] += '\n<h2>Konutkent\'teki ebeveynler için: tırnak yeme</h2>\n<p>Tırnak yeme okul çağındaki pek çok çocukta görülür ve çoğu zaman geçici bir alışkanlıktır. Uyarmak yerine neyin işe yarayabileceğini, alışkanlığın ardındaki olası nedenleri ve hangi durumlarda bir uzmandan destek almanın iyi olacağını <a href="/cocugum-tirnak-yiyor/">çocuğum tırnak yiyor</a> yazımızda anlattık.</p>\n'
EKLER['/konutkent-psikolog/']['tarih'] = '2026-11-09'

# 10 Kasım: Search Console düşük tıklama oranı (gösterim var, tık yok) sayfaları
ACIKLAMA['/psikolog-rojin-nazik/'] = 'Psikolog ve Aile Danışmanı Rojin Nazik: eğitimi, 2014’ten bu yana süren deneyimi, kitapları, Çayyolu ve Kızılay ofisleri ve danışan yorumlarının nerede okunacağı.'
ACIKLAMA['/hakkimizda/'] = "RN Psikoloji Çayyolu: Yaşamkent'te ücretsiz otoparklı ofiste yetişkin, çift, aile, çocuk ve ergen görüşmeleri. Ekibimiz, yaklaşımımız ve randevu süreci."
ACIKLAMA['/cocugum-arkadas-edinemiyor/'] = 'Çocuğunuz okulda arkadaş edinemiyor mu? Utangaçlık mı, destek gerektiren bir durum mu? Ayırt etmenize yardım eden işaretler ve evde yapabilecekleriniz.'
ACIKLAMA['/ortak-yazili-sinav-kaygisi/'] = 'Ortak yazılı sınav öncesi çocuğunuz kaygılı mı? Sınav kaygısının işaretleri, evde destek olmanın yolları ve ne zaman bir uzmandan yardım almalı.'

# 15 Kasım: uzman onaylı güçlendirmeler
EKLER['/cocuk-ergen-danismanligi/']['html'] += '\n<h2>Çocuk ve ergen danışmanlığında hangi yaklaşımlar kullanılır?</h2>\n<p>Çocuk ve ergenlerle çalışırken tek bir yöntem herkese uymaz. Yaklaşım, çocuğun yaşına, gelişim düzeyine ve başvuru nedenine göre belirlenir. Ofisimizde en sık kullanılan yaklaşımlar şunlardır:</p>\n<ul>\n<li><b>Oyun terapisi:</b> Okul öncesi ve ilkokul çağındaki çocuklar duygularını kelimelerden çok oyunla ifade eder. Oyun terapisinde çocuk, güvenli bir ortamda oyuncaklar, çizim ve hikâyeler aracılığıyla yaşadıklarını anlatma fırsatı bulur.</li>\n<li><b>Bilişsel davranışçı yaklaşım:</b> Özellikle okul çağındaki çocuklar ve ergenlerde kaygı, korkular ve sınav stresiyle çalışırken düşünce, duygu ve davranış arasındaki bağı fark etmeye yönelik, yaşa uyarlanmış teknikler kullanılır.</li>\n<li><b>Ebeveyn danışmanlığı:</b> Çocuğun yaşadığı zorlukların önemli bir kısmı ev ortamındaki küçük değişikliklerle desteklenebilir. Bu nedenle ebeveynlerle düzenli görüşmeler sürecin ayrılmaz bir parçasıdır.</li>\n<li><b>Aile görüşmeleri:</b> Gerektiğinde kardeşlerin ya da diğer aile üyelerinin de katıldığı görüşmeler planlanabilir.</li>\n</ul>\n<h2>Çocuk psikiyatrisiyle birlikte çalışmak</h2>\n<p>Ümitköy, Çayyolu ve İncek\'ten gelen ailelerin sık sorduğu bir soru şu: "Çocuğum için psikoloğa mı, çocuk psikiyatristine mi gitmeliyim?" Merkezimizde psikiyatri hizmeti ve ilaç tedavisi verilmemektedir; çocuk ve ergenlerle psikolojik danışmanlık ve ebeveyn danışmanlığı yapıyoruz.</p>\n<p>Bazı durumlarda bir çocuk ve ergen psikiyatristi değerlendirmesi gerekebilir. Örneğin belirtiler çok yoğunsa, günlük yaşamı ciddi biçimde etkiliyorsa, ilaç tedavisinin gerekip gerekmediği sorusu varsa ya da dikkat eksikliği gibi tanı gerektiren bir durumdan şüpheleniliyorsa ailelere bir çocuk psikiyatristine başvurmalarını öneririz. Psikiyatrik değerlendirme ve tedavi süren çocuklarla, ailenin onayıyla, psikolojik destek süreci de birlikte yürütülebilir. Böylece çocuk hem tıbbi hem de psikolojik açıdan bütüncül bir destek alır.</p>\n<h2>Ergen görüşmelerinde gizlilik nasıl korunur?</h2>\n<p>Ergenlerin danışmanlık sürecine güvenmesi için konuştuklarının saygıyla karşılanacağını bilmeleri önemlidir. Bu nedenle ilk görüşmelerde hem ergenle hem de ebeveynlerle gizlilik konusunu açıkça konuşuruz:</p>\n<ul>\n<li>Ergenin görüşmede paylaştığı ayrıntılar, kendi izni olmadan ebeveynlerle paylaşılmaz.</li>\n<li>Ebeveynlere sürecin genel gidişatı, çalışılan konular ve evde destek olabilecekleri noktalar hakkında bilgi verilir.</li>\n<li>Ergenin ya da bir başkasının güvenliğini tehlikeye atan bir durum söz konusu olduğunda, bu bilgi gencin güvenliği için aileyle paylaşılır. Bu sınır, ergene en baştan anlatılır.</li>\n</ul>\n<p>Bu denge, ergenin kendini güvende hissetmesini sağlarken ebeveynlerin de süreçten uzak kalmamasına yardımcı olur.</p>\n<h2>Okul ve öğretmenle iş birliği</h2>\n<p>Çocukların zorlukları çoğu zaman okulda da görünür. Ailenin onayıyla öğretmen ya da okul rehberlik servisiyle bilgi alışverişi yapmak, çocuğun hem evde hem okulda tutarlı bir destek görmesini sağlar. Bu iş birliğinde çocuğun mahremiyetine dikkat edilir; yalnızca çocuğa destek olmak için gerekli bilgiler paylaşılır.</p>\n<h2>Ne zaman başvurmak için uygun bir dönem?</h2>\n<p>Aileler bazen başvurmak için okulun bitmesini ya da tatili bekler. Oysa zorluklar fark edildiğinde erken başvurmak, sürecin daha kısa ve etkili ilerlemesine katkı sağlayabilir. Ara tatiller ilk görüşmeleri planlamak için uygun bir zaman olabilir; ancak çocuğunuzun yaşadığı zorluk günlük hayatını etkiliyorsa beklemenize gerek yoktur. Yaşamkent\'teki ofisimizde hafta içi akşam saatlerinde ve hafta sonunda da randevu planlanabilir.</p>\n'
EKLER['/cocuk-ergen-danismanligi/']['tarih'] = '2026-11-15'
EKLER['/psikolog-elif-erdogan/'] = {'tarih': '2026-11-15', 'html': '\n<h2>Psikolog Elif Erdoğan hakkındaki yorumlar nerede okunur?</h2>\n<p>Bir psikologla görüşmeye karar vermeden önce başka danışanların deneyimlerini okumak isteyebilirsiniz. Psikolog Elif Erdoğan hakkındaki danışan değerlendirmelerini Google\'da "Psikolog Elif Erdoğan" aramasında çıkan İşletme Profili\'nde bulabilirsiniz. Bu yorumlar danışanların kendi istekleriyle ve kendi hesaplarından yazdığı değerlendirmelerdir; sitemizde yorum metinlerini kopyalayıp yayımlamıyoruz.</p>\n<p>Yorumları okurken şunları akılda tutmak faydalı olabilir:</p>\n<ul>\n<li>Tek bir yoruma değil, yorumların genel eğilimine bakın.</li>\n<li>Görüşme süreci, iletişim ve randevu düzeni hakkındaki ayrıntılar, sizin için neyin önemli olduğunu anlamanıza yardımcı olabilir.</li>\n<li>Psikolojik destek kişiye özgü bir süreçtir; başka birinin deneyimi sizin deneyiminizle aynı olmayabilir.</li>\n</ul>\n<p>Danışan gizliliği nedeniyle yorumlara ayrıntılı cevap vermiyor, bir kişinin danışanımız olup olmadığını doğrulamıyoruz. Bu, tüm danışanlarımızın gizliliğini korumak için uyguladığımız bir ilkedir.</p>\n<h2>Hangi konularda Elif Erdoğan ile görüşebilirsiniz?</h2>\n<p>Psikolog Elif Erdoğan, Yaşamkent ofisimizde ağırlıklı olarak bilişsel ve davranışçı yaklaşımla çalışır. Ailelerin ve danışanların sık başvurduğu konular:</p>\n<ul>\n<li><b>Yetişkinler:</b> Sürekli endişe, panik ataklar, sağlık kaygısı, stres ve duyguları düzenlemekte zorlanma</li>\n<li><b>Ergenler:</b> Sınav kaygısı, okul uyumu, özgüven, arkadaşlık ilişkileri ve aileyle iletişim</li>\n<li><b>Çiftler:</b> Tekrarlayan tartışmalar, iletişim sorunları ve birbirinden uzaklaşma hissi</li>\n<li><b>Çocuklar:</b> Oyun terapisi yaklaşımıyla duygu ifadesi, kaygı ve uyum güçlükleri</li>\n<li><b>Değerlendirme:</b> MMPI başta olmak üzere yetişkin ve çocuk değerlendirme araçları</li>\n</ul>\n<p>Çayyolu, Ümitköy, Konutkent ve İncek\'ten gelen aileler için ergen ve çocuk görüşmelerinde ebeveynlerle düzenli bilgilendirme görüşmeleri de planlanır.</p>\n<h2>İlk görüşme nasıl geçer?</h2>\n<p>İlk görüşme, başvuru nedeninizi ve beklentilerinizi konuşmak için ayrılır. Görüşmede şu sorular üzerinde durulur: Sizi şu anda en çok zorlayan nedir, bu durum ne zamandır devam ediyor ve günlük hayatınızı nasıl etkiliyor? Ergen ya da çocuk görüşmelerinde ilk adım çoğu zaman ebeveynle yapılan bir tanışma görüşmesidir.</p>\n<p>İlk görüşmenin sonunda, ihtiyacınıza göre nasıl bir çalışma planının uygun olabileceği birlikte konuşulur. Görüşme sıklığı ve süreç hakkında sorularınızı bu aşamada rahatça sorabilirsiniz. Gerekli görülen durumlarda psikiyatri değerlendirmesi için yönlendirme yapılır.</p>\n<h2>Ebeveynler için: Elif Erdoğan ile süreç nasıl ilerler?</h2>\n<p>Çocuğu ya da ergeni için başvuran ebeveynler, sürecin nasıl ilerleyeceğini merak eder. İlk adımda ebeveynle görüşülerek çocuğun gelişimi, okul ve aile içindeki durumu hakkında bilgi alınır. Ardından çocuğun yaşına uygun biçimde, oyun ya da sohbet yoluyla tanışma görüşmeleri yapılır. Süreç boyunca ebeveynlerle düzenli bilgilendirme görüşmeleri planlanır; ergenlerle çalışırken gencin mahremiyetine saygı gösterilir, güvenliği ilgilendiren durumlar ise aileyle paylaşılır.</p>\n<h2>Yaşamkent ofisinde ve online görüşme</h2>\n<p>Psikolog Elif Erdoğan, RN Psikoloji\'nin Yaşamkent ofisinde yüz yüze görüşme yapar; ofisimizin ücretsiz otoparkı bulunur. Kızılay ofisimizde ve online olarak da görüşme planlanabilir. Randevu için aradığınızda telefonu Selda Hanım açar; konunuzu kısaca dinler ve size uygun gün ve saati birlikte belirler.</p>\n<p>Psikolog Elif Erdoğan\'ın kendi web sitesinde yazılarını ve çalışma alanlarını daha ayrıntılı okuyabilirsiniz. Ekibimizin diğer uzmanlarını ise uzmanlarımız sayfasında tanıyabilirsiniz.</p>\n'}

# 16 Kasım: uzman onaylı güçlendirme
EKLER['/ilk-terapi-seansi-rehberi/']['html'] += '\n<h2>Örnek bir ilk seans akışı</h2>\n<p>Her uzman ve her danışan için ilk görüşme biraz farklı geçse de, yetişkinlerle yapılan bir ilk seans genellikle şu adımları izler. Aşağıdaki akış gerçek bir vakaya değil, sık görülen bir yapıya dayanan genel bir örnektir:</p>\n<ol>\n<li><b>Tanışma ve çerçeve (ilk birkaç dakika):</b> Psikolog kendini tanıtır; görüşmenin süresini, gizlilik ilkesini ve gizliliğin sınırlarını kısaca anlatır. Aklınıza takılan bir soru varsa bu aşamada sorabilirsiniz.</li>\n<li><b>Başvuru nedeni:</b> "Sizi buraya getiren ne oldu?" gibi açık bir soruyla, yaşadığınız zorluğu kendi kelimelerinizle anlatmanız istenir. Ne zamandır sürdüğü, ne zaman arttığı ya da azaldığı konuşulur.</li>\n<li><b>Hayatınızın genel resmi:</b> Aile, iş ya da okul, ilişkiler, uyku, iştah ve sağlık gibi alanlara dair sorular sorulur. Amaç sizi tanımak ve zorluğun hayatınızın hangi alanlarını etkilediğini görmektir.</li>\n<li><b>Güçlü yanlar ve kaynaklar:</b> Zor dönemlerde size neyin iyi geldiği, kimlerden destek aldığınız konuşulur. Bu bilgiler, sonraki görüşmelerin planlanmasında önemlidir.</li>\n<li><b>Beklentiler ve hedefler:</b> Görüşmelerden ne beklediğiniz, neyin değişmesini istediğiniz birlikte netleştirilir.</li>\n<li><b>Kapanış ve plan:</b> Görüşmenin sonunda psikolog ilk izlenimlerini paylaşır; görüşmelerin sıklığı ve nasıl bir yol izleneceği birlikte planlanır.</li>\n</ol>\n<p>Bu akış bir kontrol listesi değildir. Bazen ilk görüşmenin büyük bölümü yalnızca anlatmak ve dinlenmekle geçer; bu da son derece değerlidir.</p>\n<h2>Çocuğunuz ya da ergeniniz için ilk görüşme</h2>\n<p>Çocuk ve ergenlerle çalışırken ilk görüşme, yetişkin görüşmelerinden biraz farklı planlanır. Küçük çocuklarda genellikle ilk görüşme yalnızca ebeveynlerle yapılır. Bu görüşmede çocuğun gelişim öyküsü, okul ve arkadaş ilişkileri, evdeki düzen ve ebeveynlerin gözlemleri konuşulur. Ardından çocukla tanışma görüşmesi planlanır; bu görüşmeler çoğu zaman oyun ve çizim gibi çocuğun rahat ettiği yollarla yapılır.</p>\n<p>Ergenlerde ise ilk görüşmenin bir bölümü ebeveynlerle birlikte, bir bölümü de yalnızca gençle yapılabilir. Gence, görüşmede konuşulanların izni olmadan ebeveynlerle paylaşılmayacağı; ancak kendi ya da bir başkasının güvenliğini tehlikeye atan bir durumda bu bilginin aileyle paylaşılacağı baştan anlatılır. Bu açıklık, gencin sürece güven duymasını kolaylaştırır.</p>\n<p>Ebeveynler sık sık, çocuğa psikoloğa gideceğini nasıl anlatacaklarını da sorar. Bu konuda <a href="/cocuga-psikologa-gidecegini-anlatmak/">çocuğa psikoloğa gideceğini anlatmak</a> yazımızda yaşa göre örnek cümleler bulabilirsiniz.</p>\n<h2>Online ilk seansa nasıl hazırlanılır?</h2>\n<p>İlk görüşmeyi online yapmayı tercih ediyorsanız birkaç küçük hazırlık görüşmenin daha rahat geçmesini sağlar:</p>\n<ul>\n<li>Görüşme boyunca kimsenin sizi duymayacağı, kapısı kapanabilen sessiz bir oda seçin.</li>\n<li>İnternet bağlantınızı, kameranızı ve mikrofonunuzu görüşmeden önce deneyin; kulaklık kullanmak mahremiyeti artırır.</li>\n<li>Telefon bildirimlerini kapatın ve görüşmeden sonra kendinize birkaç dakikalık boş zaman bırakın.</li>\n<li>Bağlantı koparsa ne yapılacağını görüşmenin başında psikologla kısaca konuşun.</li>\n</ul>\n<p>Yüz yüze ya da online, ilk görüşmenin amacı aynıdır: sizi tanımak ve birlikte uygun bir yol belirlemek.</p>'
EKLER['/ilk-terapi-seansi-rehberi/']['tarih'] = '2026-11-16'

# 16 Kasım: yurt dışı ebeveyn sayfası, Almanya/Hollanda/İsviçre
_p='/yurt-disi-online-ebeveyn-danismanligi/'
EKLER.setdefault(_p, {'html': '', 'tarih': '2026-11-16'})
EKLER[_p]['html'] += '\n<h2>Almanya, Hollanda ve Avusturya\'daki ebeveynler için</h2>\n<p>Ebeveyn görüşmelerine en sık Almanya, Hollanda, Avusturya ve İsviçre\'de yaşayan ailelerden başvuru geliyor. Bu ülkelerde çocuklar erken yaşta farklı okul yollarına yönlendirildiği için okul tavsiyesi, dil gelişimi ve ergenlikte kimlik soruları ailelerin sık konuştuğu konular arasında. Görüşmeler Türkiye saatiyle her gün 09:00–22:00 arasında planlanır; bu, kışın Orta Avrupa saatiyle 07:00–20:00 arasına denk gelir, böylece iş çıkışı akşam saatlerinde de görüşmek mümkündür.</p>\n<p>Yetişkin, çift ve aile görüşmeleri için ekibimizin kurucusu Psikolog Rojin Nazik\'in ülkeye özel rehberlerine de göz atabilirsiniz: <a href="https://www.psikologrojinnazik.com/almanya-turk-psikolog/">Almanya\'da Türk psikolog</a>, <a href="https://www.psikologrojinnazik.com/hollanda-turk-psikolog/">Hollanda\'da Türk psikolog</a> ve <a href="https://www.psikologrojinnazik.com/isvicre-turk-psikolog/">İsviçre\'de Türk psikolog</a>.</p>\n'
EKLER[_p]['tarih'] = '2026-11-16'


# 20 Kasım: /konutkent-psikolog/ güçlendirme
EKLER.setdefault('/konutkent-psikolog/', {'html': '', 'tarih': '2026-11-20'})
EKLER['/konutkent-psikolog/']['html'] += '\n<h2>Konutkent\'teki gençler için: sınav yılı</h2>\n<p>Konutkent\'te yaşayan ailelerin önemli bir kısmının evinde LGS ya da YKS\'ye hazırlanan bir genç var. Sınav yılı, yalnızca öğrenci için değil bütün aile için yoğun bir dönemdir. Kurslar, deneme sınavları ve sürekli karşılaştırılan puanlar, bazı gençlerde uykusuzluk, karın ağrısı, odaklanamama ve öfke patlamaları olarak kendini gösterir. Bazı gençler ise hiç belli etmeden içine kapanır.</p>\n<p>Görüşmelerde gençle birlikte kaygısını tanımaya, çalışma düzenini gerçekçi biçimde planlamaya ve deneme sonuçlarını kendi değeriyle eşitlemeden değerlendirmeye çalışırız. Ebeveynlerle yapılan görüşmelerde ise evdeki sınav konuşmalarının nasıl daha az gergin hâle getirilebileceğini ve gencin dinlenmeye, arkadaşlarına ve hobilerine nasıl yer açılabileceğini konuşuruz. Ofisin Konutkent\'te olması, okul ve kurs çıkışı görüşmeye gelmeyi kolaylaştırır; yoğun haftalarda görüşmeler online da sürdürülebilir.</p>\n<h2>Site yaşamında yalnızlık</h2>\n<p>Konutkent\'in büyük siteleri pek çok olanak sunar: güvenlik, yeşil alan, çocuklar için oyun alanları. Ancak kalabalık sitelerde yaşamak, kendiliğinden yakın ilişkiler kurulduğu anlamına gelmez. Özellikle Ankara\'ya başka bir şehirden taşınanlar, evden çalışanlar ya da çocukları büyüyüp evden ayrılan çiftler, yüzlerce komşunun arasında kendilerini yalnız hissedebilir.</p>\n<p>Yalnızlık utanılacak bir durum değildir; çoğu zaman yaşam koşullarındaki bir değişimin işaretidir. Görüşmelerde yalnızlık duygusunun nereden beslendiğini, yeni bağlar kurmanın önündeki çekinceleri ve küçük adımlarla sosyal hayatı nasıl yeniden canlandırabileceğinizi birlikte ele alırız. Yalnızlık uzun süredir devam ediyor ve isteksizlik, uyku sorunları ya da umutsuzlukla birlikte görülüyorsa bir uzmanla konuşmak iyi gelebilir.</p>\n<h2>Konutkent\'te çalışan yetişkinler için: iş ve ev arasında sıkışmak</h2>\n<p>Konutkent\'te yaşayanların önemli bir kısmı şehir merkezinde ya da Eskişehir yolu üzerindeki iş yerlerinde çalışıyor. Uzun mesai, trafik, eve gelince başlayan ikinci bir "mesai" ve hafta sonuna sıkışan sorumluluklar, zamanla tükenmişliğe dönüşebilir. Kişi işte verimli görünürken evde sabırsızlaşabilir, uykuya dalmakta zorlanabilir ya da kendine hiç zaman ayıramadığını fark edebilir.</p>\n<p>Görüşmelerde iş yükünün kişiyi nasıl etkilediğini, sınır koymanın önündeki engelleri ve günlük hayata küçük de olsa dinlenme alanları açmanın yollarını konuşuruz. Ofisin Konutkent\'te olması, iş dönüşü eve uğramadan görüşmeye gelmeyi kolaylaştırır; akşam ve hafta sonu saatleri de bu nedenle sık tercih edilir.</p>\n<h2>Konutkent\'teki yeni ebeveynler için: bebekten sonra çift ilişkisi</h2>\n<p>Bir bebeğin gelişi, en sağlam ilişkileri bile sınar. Uykusuz geceler, yeni sorumluluklar, iş ile ev arasında gidip gelen enerji ve eşler arasında değişen roller, çiftin birbirine ayırdığı zamanı neredeyse sıfıra indirebilir. "Artık yalnızca anne ve baba olduk" duygusu çok yaygındır.</p>\n<p>Çift görüşmelerinde, bebek sonrası dönemde yaşanan iş bölümü tartışmalarını, birbirine karşı biriken kırgınlıkları ve yakınlığı yeniden kurmanın küçük yollarını konuşuruz. Annenin ya da babanın kendini haftalardır çökkün, kaygılı ya da bebeğe karşı ilgisiz hissetmesi gibi durumlar ise ayrıca değerlendirilmeyi gerektirebilir; böyle bir durumda bir uzmana başvurmayı ertelememek önemlidir. Görüşmeler bebek bakımına göre planlanabilir; bazı dönemlerde online görüşme yeni ebeveynler için daha uygun olabilir.</p>\n'
EKLER['/konutkent-psikolog/']['tarih'] = '2026-11-20'


# 20 Kasım: /yasamkent-psikolog/ güçlendirme
EKLER.setdefault('/yasamkent-psikolog/', {'html': '', 'tarih': '2026-11-20'})
EKLER['/yasamkent-psikolog/']['html'] += '\n<h2>Yaşamkent\'teki küçük çocuklar için: kreşe ve anaokuluna başlamak</h2>\n<p>Yaşamkent\'te yaşayan genç ailelerin önemli bir kısmı için kreş ya da anaokulu, çocuğun evden ilk uzun ayrılığıdır. İlk haftalarda ağlamak, sabahları ayrılmakta zorlanmak, uyku düzeninde değişiklikler ya da daha önce kazanılmış becerilerde, örneğin tuvalet alışkanlığında geçici gerilemeler görülebilir. Bu tepkilerin çoğu uyum sürecinin doğal bir parçasıdır ve birkaç hafta içinde azalır.</p>\n<p>Ebeveynlerin bu süreçte yapabileceği en önemli şey, vedalaşmayı kısa ve öngörülebilir tutmak ve çocuğa ne zaman geri döneceğini somut bir dille anlatmaktır: "Öğle uykusundan sonra seni alacağım" gibi. Gizlice gitmek, kısa vadede ağlamayı önlese de çocuğun güven duygusunu zedeleyebilir. Uyum zorluğu haftalarca azalmadan sürüyorsa, çocuk evde de ebeveynden ayrılmakta belirgin biçimde zorlanıyorsa ya da kreşe gitmeden önce karın ağrısı ve kusma gibi yakınmalar tekrarlıyorsa ebeveyn görüşmesiyle başlamak iyi gelebilir. Görüşmelerde çocuğun mizacını, evdeki rutinleri ve okulla iş birliğinin nasıl güçlendirilebileceğini birlikte ele alırız.</p>\n<h2>Liseye geçen gençler: yeni okul, yeni arkadaşlar</h2>\n<p>LGS\'nin ardından liseye başlamak, Yaşamkent\'teki pek çok genç için yalnızca okul değişikliği değil, arkadaş çevresinin, günlük rotanın ve akademik beklentilerin de değişmesi anlamına gelir. Bazı gençler yeni okula hızla uyum sağlarken, bazıları eski arkadaşlarını özler, yeni ortamda kendini yalnız hisseder ya da ders yükünün artmasıyla birlikte özgüvenini kaybetmeye başlar.</p>\n<p>Ergenler bu zorlukları çoğu zaman ailelerine doğrudan anlatmaz; değişiklik daha çok içine kapanma, odadan çıkmama, sinirlilik ya da notlarda düşüş olarak görülür. Gençlerle yapılan görüşmelerde onun mahremiyetine saygı duyar, ailenin bilgilendirileceği konuları baştan birlikte belirleriz. Ebeveyn görüşmelerinde ise bu dönemde gençle iletişimi açık tutmanın ve beklentileri dengelemenin yollarını konuşuruz.</p>\n<h2>Yaşamkent\'e yeni taşınan aileler</h2>\n<p>Yaşamkent son yıllarda Ankara\'nın farklı semtlerinden ve başka şehirlerden pek çok aileye ev sahipliği yapıyor. Taşınmak, yetişkinler kadar çocuklar için de büyük bir değişimdir: Yeni okul, yeni arkadaşlar, alışılmış oyun alanlarının ve komşuların geride kalması. Bazı çocuklar bu değişime birkaç hafta içinde uyum sağlarken, bazıları eski evini ve arkadaşlarını uzun süre özler, yeni okulda içine kapanabilir ya da öfkeli davranışlar gösterebilir.</p>\n<p>Ebeveynler de taşınmanın yorgunluğu, yeni düzen kurma telaşı ve sosyal çevreden uzaklaşmanın etkisiyle zorlanabilir. Görüşmelerde çocuğun değişime nasıl tepki verdiğini anlamaya, eski bağların korunması ve yeni bağların kurulması için ailece neler yapılabileceğini konuşmaya odaklanırız. Taşınmanın ardından aylar geçmesine rağmen çocuk uyum sağlamakta zorlanıyorsa ebeveyn görüşmesiyle başlamak iyi bir adım olabilir.</p>\n<h2>Torun bakımı: büyükanne ve büyükbabalarla sınırlar</h2>\n<p>Yaşamkent\'te pek çok ailede çocuk bakımında büyükanne ve büyükbabalar önemli bir rol üstlenir. Bu destek, çalışan ebeveynler için çok değerlidir; ancak zamanla farklı beklentiler ve kırgınlıklar da doğurabilir. Ebeveynler çocuk yetiştirme konusundaki kararlarına müdahale edildiğini hissedebilir, büyükanne ve büyükbabalar ise yorgunluklarının ve emeklerinin görülmediğini düşünebilir. Çocuklar da bazen evdeki ve büyükanne-büyükbabadaki farklı kurallar arasında kalır.</p>\n<p>Bu durum aile içinde sessiz bir gerginliğe dönüşmeden konuşulabilir. Görüşmelerde ebeveynlerin kendi aralarında ortak bir tutum belirlemesine, büyüklere minnettarlığı ifade ederken net ve kırıcı olmayan sınırlar koymasına ve çocuk için tutarlı bir düzen oluşturulmasına destek oluruz. Gerekirse büyükanne ve büyükbabaların da katıldığı aile görüşmeleri planlanabilir.</p>\n'
EKLER['/yasamkent-psikolog/']['tarih'] = '2026-11-20'


# 20 Kasım: /eryaman-psikolog/ güçlendirme
EKLER.setdefault('/eryaman-psikolog/', {'html': '', 'tarih': '2026-11-20'})
EKLER['/eryaman-psikolog/']['html'] += '\n<h2>Yeni ebeveynler: bebekle gelen değişim</h2>\n<p>Eryaman ve Etimesgut, son yıllarda genç ailelerin yoğun olarak yerleştiği bölgelerden. Bu ailelerin önemli bir kısmı ilk bebeklerini büyüten, çoğu zaman aile büyüklerinden uzakta yaşayan çiftlerden oluşuyor. Bebeğin gelişiyle birlikte uykusuzluk, yeni sorumluluklar ve eşler arasındaki rollerin değişmesi, en hazırlıklı aileleri bile zorlayabilir.</p>\n<p>Doğumdan sonraki ilk haftalarda duygusal dalgalanmalar sık görülür ve çoğu zaman kendiliğinden azalır. Ancak annenin ya da babanın haftalardır süren bir çökkünlük, yoğun kaygı, bebeğe karşı ilgisizlik ya da "iyi bir ebeveyn olamıyorum" duygusu yaşaması ayrıca değerlendirilmeyi gerektirebilir. Görüşmelerde yeni ebeveynlerin duygularını yargılanmadan konuşabileceği bir alan açar, eşlerin bu dönemi birlikte nasıl taşıyabileceğini ve destek ağını nasıl güçlendirebileceğini ele alırız. Bebek bakımı nedeniyle ofise gelmek zor olduğunda görüşmeler online yapılabilir.</p>\n<h2>İlkokula başlayan çocuklar ve okul uyumu</h2>\n<p>Eryaman\'da yaşayan pek çok aile için ilkokula başlama, çocuğun hayatındaki ilk büyük geçişlerden biridir. Bazı çocuklar okula hızla uyum sağlarken, bazıları sabahları ayrılmakta zorlanır, karın ağrısından yakınır, sınıfta konuşmaktan çekinir ya da eve geldiğinde öfke patlamaları yaşar. Okumayı öğrenme sürecinin hızı da aileler arasında sık karşılaştırılan ve kaygı yaratan bir konudur.</p>\n<p>Bu tepkilerin çoğu uyum sürecinin doğal bir parçasıdır. Ancak zorluklar haftalarca azalmadan sürüyor, çocuk okula gitmeyi sürekli reddediyor ya da öğretmeni sınıfta belirgin bir sorun gözlemliyorsa ebeveyn görüşmesiyle başlamak iyi bir adımdır. Görüşmelerde çocuğun mizacını, evdeki rutinleri ve okulla iş birliğinin nasıl güçlendirilebileceğini birlikte değerlendiririz.</p>\n<h2>İş şehrin öbür ucunda: uzun yol ve tükenmişlik</h2>\n<p>Eryaman\'da yaşayanların önemli bir kısmı şehrin merkezinde ya da farklı bir bölgesinde çalışıyor. Her gün saatler süren yol, erken kalkış ve geç dönüş, akşamları çocuklara ve eşe ayrılacak enerjiyi azaltır. Zamanla kişi kendini sürekli yorgun, sabırsız ve "hiçbir şeye yetişemiyorum" duygusuyla bulabilir. Hafta sonları ise ertelenmiş işlerle dolar ve dinlenmeye yer kalmaz.</p>\n<p>Tükenmişlik çoğu zaman yavaş yavaş birikir ve fark edildiğinde uyku, ilişkiler ve iş performansı etkilenmeye başlamıştır. Görüşmelerde günlük düzeninizde sizi en çok yoran noktaları birlikte belirler, küçük ama sürdürülebilir değişiklikler planlarız. Yaşamkent\'teki ofisimiz Eryaman\'a şehir merkezine göre daha yakın olduğu için görüşmeyi iş dönüşüne ya da hafta sonuna yerleştirmek mümkündür; yoğun haftalarda görüşmeler online da sürdürülebilir.</p>\n<h2>Aileler için ilk görüşme</h2>\n<p>Eryaman\'dan gelen ailelerin çoğu ilk görüşmeye çocukları ya da ergenleri için başvuruyor. Bu durumda ilk görüşme genellikle yalnızca ebeveynlerle yapılır: Çocuğun gelişim öyküsü, okul ve arkadaş ilişkileri, evdeki düzen ve sizi kaygılandıran konular konuşulur. Ardından çocuğun yaşına uygun biçimde, oyun ve etkinliklerle onu tanıdığımız görüşmeler planlanır. Ergenlerde ise gencin kendisiyle görüşme ağırlık kazanır; gencin mahremiyeti korunurken ailenin bilgilendirileceği konular baştan birlikte belirlenir.</p>\n<p>Yetişkinler ve çiftler için ise ilk görüşme, başvuru nedeninizi ve beklentilerinizi netleştirmeye ayrılır. Hangi uzmanla görüşmenin daha uygun olacağına, randevu sırasında yaptığımız kısa konuşmada birlikte karar veririz. Uzun yol nedeniyle her hafta gelmek zor olacaksa, görüşmelerin bir kısmını online yapmak da ilk görüşmede konuşulabilir.</p>\n'
EKLER['/eryaman-psikolog/']['tarih'] = '2026-11-20'


# 20 Kasım: /bilkent-psikolog/ güçlendirme
EKLER.setdefault('/bilkent-psikolog/', {'html': '', 'tarih': '2026-11-20'})
EKLER['/bilkent-psikolog/']['html'] += '\n<h2>Akademisyenler ve araştırmacılar: görünmeyen yük</h2>\n<p>Bilkent ve Beytepe çevresi yalnızca öğrencilerin değil, akademisyenlerin, araştırmacıların ve doktora sonrası çalışanların da yoğun olarak yaşadığı ve çalıştığı bir bölge. Bu meslek grubunun yükü dışarıdan çoğu zaman görülmez: Yayın baskısı, proje başvurularının belirsizliği, kısa süreli sözleşmeler, ders yükü ve araştırmanın hiç bitmeyen doğası. Akademik dünyada "yeterince çalışmıyorum" duygusu çok yaygındır ve kişinin dinlenmesini bile suçluluğa dönüştürebilir.</p>\n<p>Görüşmelerde bu yükün uyku, ilişkiler ve beden üzerindeki etkisini birlikte değerlendirir; işi bırakmadan sınır koymanın, mükemmeliyetçi beklentileri gözden geçirmenin ve kariyer kararlarındaki belirsizlikle baş etmenin yollarını konuşuruz. Akademik takvimin yoğun dönemlerinde görüşmeler online da sürdürülebilir; Yaşamkent\'teki ofisimiz Bilkent\'e kısa bir araç mesafesindedir.</p>\n<h2>Bilkent\'te yaşayan aileler ve çocuklar</h2>\n<p>Bilkent\'teki konut bölgelerinde yaşayan pek çok aile, çocuklarının eğitimine büyük önem verir. Bu, çocuklar için zengin fırsatlar anlamına gelirken bazen erken yaşta başlayan bir performans baskısına da dönüşebilir: Sınavlar, yarışmalar, kurslar ve sürekli kendini kanıtlama ihtiyacı. Bazı çocuklar bu temponun içinde karın ağrısı, uykusuzluk, sınavdan önce yoğun kaygı ya da hata yapınca büyük öfke tepkileri gösterebilir.</p>\n<p>Ebeveyn görüşmelerinde çocuğun bu baskıyı nasıl yaşadığını anlamaya, evdeki başarı beklentisinin nasıl dengelenebileceğini ve çocuğun dinlenmeye, oyuna ve arkadaşlarına nasıl alan bulabileceğini konuşuruz. Küçük çocuklarda ilk görüşme genellikle ebeveynlerle yapılır; ardından çocuğun yaşına uygun görüşmeler planlanır. Çocuklarda kaygı konusunda genel öneriler için <a href="/cocuklarda-kaygi-ebeveyn-rehberi/">çocuklarda kaygı ebeveyn rehberi</a> yazımıza bakabilirsiniz.</p>\n<h2>İlişkiler ve ayrılık: genç yetişkinlerin sık getirdiği konu</h2>\n<p>Bilkent\'ten başvuran genç yetişkinlerin en sık konuştuğu konulardan biri ilişkilerdir. Uzun süreli bir ilişkinin bitmesi, mezuniyetle birlikte gelen farklı şehir planları, aileye bir ilişkiyi anlatamamak ya da sürekli aynı tür ilişkilerde benzer sorunları yaşamak sık karşılaşılan durumlardır. Ayrılık acısı çoğu zaman ders ve iş performansını da etkiler; kişi odaklanamaz, uyuyamaz ve sosyal çevresinden çekilebilir.</p>\n<p>Görüşmelerde yaşanan kaybın yasını tutmaya alan açar, ilişkilerde tekrar eden örüntüleri fark etmeyi ve bir sonraki ilişkiye daha sağlıklı bir yerden başlamayı birlikte çalışırız. Çiftler için ise birlikte yaşamaya geçiş, uzak mesafe ve gelecek planlarındaki farklılıklar üzerine çift görüşmeleri planlanabilir.</p>\n<h2>Bilkent\'ten gelenler için randevu ve ilk görüşme</h2>\n<p>Bilkent\'ten başvuranların bir kısmı öğrenci, bir kısmı çalışan yetişkin ya da çocuğu için destek arayan ebeveyn. Randevu alırken kimin için görüşme istediğinizi ve size uygun gün ve saat aralığını belirtmeniz yeterli; ders programı, sınav dönemi ya da iş temposuna göre saatler birlikte planlanır. Görüşmeler her gün, akşam saatleri ve hafta sonu dahil randevuyla yapılır.</p>\n<p>İlk görüşmede sizi görüşmeye getiren konu, bunun ne zamandır sürdüğü ve günlük hayatınızı nasıl etkilediği konuşulur; görüşmenin sonunda nasıl bir yol izleneceği birlikte netleşir. Çocuklar için başvuran ebeveynlerle ilk görüşme genellikle çocuk olmadan yapılır.</p>\n'
EKLER['/bilkent-psikolog/']['tarih'] = '2026-11-20'


# 20 Kasım: /cayyolu-cocuk-psikologu/ iç bağlantı
EKLER.setdefault('/cayyolu-cocuk-psikologu/', {'html': '', 'tarih': '2026-11-20'})
EKLER['/cayyolu-cocuk-psikologu/']['html'] += '\n<p>Kaygı, korkular ve öfke gibi konularda çocuklarla bilişsel davranışçı yaklaşımla nasıl çalıştığımızı ve ebeveynin bu süreçteki rolünü <a href="/cocuklarda-bilissel-davranisci-terapi-ankara/">çocuklarda bilişsel davranışçı terapi</a> rehberimizde anlattık.</p>\n'


# 21 Kasım: /alacaatli-psikolog/ güçlendirme
EKLER.setdefault('/alacaatli-psikolog/', {'html': '', 'tarih': '2026-11-21'})
EKLER['/alacaatli-psikolog/']['html'] += '\n<h2>Alacaatlı\'da çalışan ebeveynler ve suçluluk duygusu</h2>\n<p>Alacaatlı\'da yaşayan ailelerin çoğunda iki ebeveyn de çalışıyor. Sabah erken çıkış, akşam geç dönüş ve hafta içi yoğun bir tempo, pek çok anne ve babada "çocuğuma yeterince zaman ayıramıyorum" duygusunu beraberinde getiriyor. Bu suçluluk duygusu bazen çocuğa her istediğini almaya, sınır koymakta zorlanmaya ya da eve gelince kendini tükenmiş hissetmeye dönüşebilir.</p>\n<p>Çocuklar için önemli olan birlikte geçirilen zamanın uzunluğundan çok niteliğidir. Akşam yemeğinde telefonsuz on beş dakika, yatmadan önce kısa bir sohbet ya da hafta sonu birlikte yapılan küçük bir etkinlik, çocuğun ebeveyniyle bağını güçlendirir. Ebeveyn görüşmelerinde suçluluk duygusuyla baş etmeyi, tutarlı sınırlar koymayı ve aile içinde gerçekçi bir denge kurmayı birlikte konuşuruz.</p>\n<h2>Yeni bir kardeş geldiğinde</h2>\n<p>Genç ailelerin yoğun olduğu Alacaatlı\'da sık karşılaştığımız konulardan biri de yeni kardeşin gelişiyle büyük çocukta görülen değişikliklerdir. Daha önce kazanılmış becerilerde gerileme (tuvalet alışkanlığı, kendi başına uyuma), bebek gibi konuşma, öfke patlamaları ya da bebeğe karşı kaba davranışlar bu dönemde sık görülür. Çoğu zaman çocuk, ebeveynin ilgisini kaybetme korkusunu bu şekilde ifade eder.</p>\n<p>Bu tepkiler genellikle geçicidir. Büyük çocuğa her gün kısa da olsa yalnızca ona ait bir zaman ayırmak, bebek bakımına yaşına uygun biçimde katılmasına izin vermek ve duygularını söze dökmesine yardım etmek bu süreci kolaylaştırır. Tepkiler aylarca azalmadan sürüyor ya da çocuk kardeşine zarar verecek davranışlar gösteriyorsa ebeveyn görüşmesiyle destek almak iyi gelebilir.</p>\n<h2>Hafta sonu ve ekran düzeni</h2>\n<p>Hafta içi yoğun geçen ailelerde hafta sonu, ekranların en çok açık kaldığı zaman olabilir. Ebeveynler dinlenmeye çalışırken çocuklar tablet ve telefonla saatler geçirebilir; ardından ekranı kapatma anları kavgaya dönüşebilir. Bu durum hem çocukların uyku ve dikkat düzenini hem de aile içi iletişimi etkileyebilir.</p>\n<p>Görüşmelerde ailenize uygun, gerçekçi bir ekran düzeni oluşturmayı konuşuruz: Ekranın ne zaman ve nerede kullanılacağı, ekransız aile zamanları ve ekranı kapatma geçişlerinin nasıl kolaylaştırılabileceği gibi. Kuralların çocukla birlikte konuşularak belirlenmesi ve ebeveynlerin de kendi ekran alışkanlıklarına dikkat etmesi, düzenin benimsenmesini kolaylaştırır.</p>\n<h2>Alacaatlı\'dan gelenler için randevu ve ofis</h2>\n<p>Alacaatlı\'dan Yaşamkent\'teki ofisimize araçla kısa sürede ulaşılır ve ofis binasında ücretsiz otopark bulunur. Bu, özellikle küçük çocuğu olan aileler için görüşmeye gelmeyi kolaylaştırır. Randevu alırken kimin için görüşme istediğinizi, çocuğunuzun yaşını ve size uygun gün ve saat aralığını belirtmeniz yeterlidir.</p>\n<p>Çocuklar için başvuran ailelerle ilk görüşme genellikle ebeveynlerle, çocuk olmadan yapılır. Bu görüşmede çocuğunuzun gelişimi, evdeki ve okuldaki durumu ve sizi kaygılandıran konular konuşulur. Ardından çocuğun yaşına uygun biçimde, oyun ve etkinliklerle onu tanıdığımız görüşmeler planlanır. Yetişkinler ve çiftler için görüşmeler akşam saatlerinde ve hafta sonu da planlanabilir; yoğun dönemlerde online görüşme seçeneği vardır.</p>\n'
EKLER['/alacaatli-psikolog/']['tarih'] = '2026-11-21'


# 23 Kasım: /cayyolu-psikolog-fiyatlari/ güçlendirme
EKLER.setdefault('/cayyolu-psikolog-fiyatlari/', {'html': '', 'tarih': '2026-11-23'})
EKLER['/cayyolu-psikolog-fiyatlari/']['html'] += '\n<h2>Çocuk ve ergen görüşmelerinde ücret nasıl planlanır?</h2>\n<p>Çocuk ve ergenler için başvuran ailelerin en sık sorduğu konulardan biri, sürecin toplam olarak nasıl planlanacağıdır. Çocuk ve ergen görüşmeleri yetişkin görüşmelerinden biraz farklı ilerler: Süreç genellikle ebeveynlerle yapılan bir ilk görüşmeyle başlar, ardından çocukla tanışma görüşmeleri yapılır ve süreç boyunca belirli aralıklarla ebeveyn görüşmeleri planlanır. Bu nedenle ücret sorarken yalnızca tek bir seansın değil, ebeveyn görüşmelerinin sıklığının da konuşulması faydalıdır.</p>\n<p>Ergenlerle yapılan görüşmelerde ise gencin kendisiyle yapılan görüşmeler ağırlık kazanır; ebeveynlerle daha seyrek görüşülür. İlk görüşmede çocuğunuzun yaşına ve ihtiyacına göre önerilen düzen ve bunun ücrete yansıması açıkça anlatılır; sürpriz bir maliyetle karşılaşmamanız için her şey baştan konuşulur.</p>\n<h2>Oyun terapisi ve aile görüşmeleri</h2>\n<p>Oyun terapisi, oyun odasında yapılan ve çocuğun yaşına uygun malzemelerle yürütülen bir çalışmadır. Seans süresi ve sıklığı, ebeveyn görüşmeleriyle birlikte planlanır. Aile görüşmeleri ise birden fazla aile üyesinin katıldığı, bazen bireysel görüşmelerden daha uzun süren görüşmelerdir. Bu iki görüşme türünde ücret, seansın süresine ve katılımcı sayısına göre belirlenir. Oyun terapisinin nasıl ilerlediğini <a href="/oyun-terapisi-ankara/">Ankara\'da oyun terapisi</a> rehberimizde ayrıntılı anlattık.</p>\n<h2>Konutkent, Bilkent ve çevreden gelenler için</h2>\n<p>Ofisimiz Konutkent\'te, Dumlupınar Bulvarı üzerinde. Konutkent ve Yaşamkent\'ten gelen danışanlarımız için ulaşım ek bir maliyet getirmez; pek çoğu yürüyerek ya da kısa bir araç yolculuğuyla gelir ve binada ücretsiz otopark bulunur. Bilkent ve Beytepe\'den gelen öğrenciler ve aileler için de ofis kısa bir araç mesafesindedir. Ulaşımın zor olduğu haftalarda görüşmeyi online sürdürmek de mümkündür; online görüşmenin ücretini randevu sırasında sorabilirsiniz.</p>\n<h2>İlk görüşmeden önce sorabileceğiniz sorular</h2>\n<p>Ücret konusunu açıkça konuşmak, sürecin sağlıklı ilerlemesi için önemlidir. Randevu almadan önce şu soruları sormaktan çekinmeyin: Görüşme ne kadar sürüyor? Çocuk görüşmelerinde ebeveyn görüşmeleri ayrıca mı planlanıyor? Online ve yüz yüze görüşmede fark var mı? Randevu iptal ya da erteleme koşulları neler? Bu soruların cevaplarını WhatsApp\'tan ya da telefonla, randevu almadan önce öğrenebilirsiniz.</p>\n<h2>Bütçeyi zorlamadan düzenli devam etmek</h2>\n<p>Psikolojik destek sürecinin faydası büyük ölçüde düzenli devam etmeye bağlıdır. Bu yüzden bütçenizi zorlayacak bir plan yapmak yerine, sürdürülebilir bir düzen kurmak daha doğrudur. Bazı aileler sürecin başında haftalık görüşmelerle başlayıp, çocuk ya da genç rahatladıkça görüşmeleri iki haftada bire seyrekleştirir. Bazı durumlarda ebeveyn görüşmelerini daha sık, çocukla yapılan görüşmeleri daha seyrek planlamak da bir seçenek olabilir.</p>\n<p>Bu kararları ilk görüşmede uzmanla birlikte vermek, hem sürecin etkili ilerlemesini hem de ailenin bütçesine uygun bir düzen kurulmasını sağlar. Mali koşullarınızda bir değişiklik olursa bunu açıkça paylaşmanız, sürecin yarıda kalmaması için birlikte çözüm aramamıza yardımcı olur.</p>\n<p>Ücret kadar önemli bir diğer konu da uzmanla çocuğunuz arasındaki uyumdur. İlk görüşmelerde çocuğunuzun kendini rahat hissedip hissetmediğini gözlemlemek ve bunu uzmanla açıkça konuşmak, hem zamanınızı hem de bütçenizi en verimli şekilde kullanmanıza yardımcı olur.</p>\n'
EKLER['/cayyolu-psikolog-fiyatlari/']['tarih'] = '2026-11-23'


# 23 Kasım: /cayyolu-cocuk-psikologu/ iç bağlantı
EKLER.setdefault('/cayyolu-cocuk-psikologu/', {'html': '', 'tarih': '2026-11-23'})
EKLER['/cayyolu-cocuk-psikologu/']['html'] += '\n<p>Oyun terapisinin hangi çocuklara iyi gelebileceğini ve seansların nasıl ilerlediğini <a href="/oyun-terapisi-ankara/">Ankara\'da oyun terapisi</a> rehberimizde anlattık.</p>\n'


# 24 Kasım: /cocugum-tirnak-yiyor/ güçlendirme
EKLER.setdefault('/cocugum-tirnak-yiyor/', {'html': '', 'tarih': '2026-11-24'})
EKLER['/cocugum-tirnak-yiyor/']['html'] += '\n<h2>Okul, sınav ve yoğun dönemlerde tırnak yeme</h2>\n<p>Pek çok ailede tırnak yeme okul açıldığında, sınav haftalarında ya da ödev yükünün arttığı dönemlerde belirginleşir. Çocuk o anda kaygılandığını fark etmeyebilir; parmakları ağzına giderken aklı ders anlatımında, sınav kâğıdında ya da ekrandaki bir videodadır. Bu yüzden tırnak yeme çoğu zaman "odaklanırken" ya da "beklerken" ortaya çıkar.</p>\n<p>Bu dönemlerde çocuğun günlük düzenine bakmak işe yarar: Uyku saatleri, ekran süresi, hafta içi etkinliklerin yoğunluğu ve dinlenmeye ayrılan zaman. Gün içinde hareket etme, oyun oynama ve rahatlama fırsatı bulan çocuklarda gerginlik daha az birikir. Ödev yaparken ellerini meşgul edecek bir stres topu ya da yoğurma hamuru vermek de bazı çocuklara yardımcı olabilir.</p>\n<h2>Kardeş, taşınma ve aile içindeki değişimler</h2>\n<p>Yeni bir kardeşin doğması, yeni bir eve ya da okula geçmek, ebeveynlerin ayrılması ya da bir yakının kaybı gibi değişimler, çocukların kendini güvende hissetme duygusunu sarsabilir. Bazı çocuklar bu duyguları sözle anlatamaz; tırnak yeme, parmak emme ya da uykuya dalmakta zorlanma gibi davranışlarla gösterir.</p>\n<p>Böyle bir dönemde tırnak yemeye odaklanmak yerine, çocuğun değişime uyum sağlamasına yardım etmek daha etkilidir. Değişikliği çocuğun yaşına uygun bir dille anlatmak, günlük rutinleri mümkün olduğunca korumak ve çocukla baş başa kısa ama düzenli zaman geçirmek, güven duygusunu yeniden kurmaya yardım eder. Değişim sindirildikçe tırnak yeme de çoğu zaman kendiliğinden azalır.</p>\n<h2>Ebeveynin kendi kaygısı ve tepkileri</h2>\n<p>Çocuğunun tırnaklarını kanatana kadar yediğini görmek ebeveynde endişe, utanç ya da öfke uyandırabilir. "Başkaları ne düşünecek?" kaygısı ya da "ne kadar söylesem dinlemiyor" yorgunluğu, ebeveynin farkında olmadan sertleşmesine yol açabilir. Oysa çocuk, ebeveynin gerginliğini hemen hisseder; bu da tırnak yemeyi artıran bir döngü yaratabilir.</p>\n<p>Kendi tepkinizi fark etmek bu döngüyü kırmanın ilk adımıdır. Çocuğunuzun ellerine baktığınızda ne hissettiğinizi, hangi anlarda uyarı yapmadan duramadığınızı gözlemleyin. Eşinizle ortak bir tutum belirlemek ve uyarıları en aza indirmek, çocuğun üzerindeki baskıyı azaltır. Ebeveynlik yükünü konuşmak da başlı başına iyi gelebilir.</p>\n<h2>İlk görüşmede neler konuşulur?</h2>\n<p>Tırnak yeme için başvuran ailelerle ilk görüşme genellikle ebeveynlerle başlar. Tırnak yemenin ne zaman başladığı, hangi durumlarda arttığı, evde neler denendiği ve çocuğun genel olarak nasıl bir dönemden geçtiği konuşulur. Ardından çocukla, yaşına uygun biçimde oyun ve sohbet üzerinden tanışılır; çocuğun kendini nasıl hissettiği, okulu, arkadaşları ve ailesi hakkında neler düşündüğü anlaşılmaya çalışılır.</p>\n<p>Görüşmelerin sonunda aileyle birlikte evde uygulanabilecek küçük ve somut adımlar belirlenir. Bazı çocuklarda birkaç görüşme ve ebeveyn rehberliği yeterli olurken, kaygının daha geniş bir alana yayıldığı durumlarda süreç biraz daha uzun sürebilir. Çocuklarla yapılan görüşmeler hakkında genel bilgi için <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> sayfamıza göz atabilirsiniz.</p>\n'
EKLER['/cocugum-tirnak-yiyor/']['tarih'] = '2026-11-24'

EKLER.setdefault('/cayyolu-cift-terapisi/', {'html': '', 'tarih': '2026-11-25'})
EKLER['/cayyolu-cift-terapisi/']['html'] += '\n<h2>Okul çağında çocuğu olan çiftler: Program yöneten iki kişiye dönüşmek</h2>\n<p>Çayyolu ve Ümitköy\'deki ailelerin günü çoğu zaman bir program tablosu gibi işler: Sabah servis, akşam kurs ve antrenman, hafta sonu doğum günleri ve etütler. Bu yoğunlukta eşler birbirleriyle en çok "Bugün kim alıyor?", "Ödevini kontrol ettin mi?" gibi kısa mesajlarla konuşur. Bir süre sonra iki kişi iyi işleyen bir ekip olur; ama birbirinin ne hissettiğini bilmeyen bir ekip.</p>\n<p>Çift görüşmesine gelen pek çok çift büyük bir kriz anlatmaz; "Ne zaman bu kadar uzaklaştık, fark etmedik" der. Görüşmelerde haftanın içine yalnızca ikinize ait küçük alanlar açmanın, ebeveynlik kararlarında birbirinizi desteklemenin ve günlük koşuşturmaya rağmen birbirinize merak duymayı sürdürmenin yollarını konuşuruz. Çoğu zaman büyük değişiklikler değil, düzenli tekrarlanan küçük adımlar fark yaratır.</p>\n<h2>Batı yakasına taşınan çiftler: Yeni evde yeni bir düzen</h2>\n<p>Çayyolu, Yaşamkent ve İncek, son yıllarda şehrin merkezinden ya da başka şehirlerden taşınan pek çok genç ailenin yeni adresi oldu. Daha geniş bir ev ve çocuklar için daha sakin bir çevre beklentisiyle yapılan taşınma, beraberinde beklenmedik zorluklar da getirebilir: Uzayan iş yolu, aileden ve eski arkadaşlardan uzaklaşmak, eşlerden birinin işini değiştirmek zorunda kalması, ev kredisi gibi yeni sorumluluklar.</p>\n<p>Bu dönemde çiftlerden biri taşınma kararını daha çok istemiş, diğeri daha çok fedakârlık yapmış olabilir. Söylenmeyen bu dengesizlik, zamanla küçük tartışmalarda ortaya çıkar. Görüşmelerde taşınmanın ikiniz için ne anlama geldiğini, neleri kaybettiğinizi ve yeni çevrede ortak bir hayatı nasıl kurabileceğinizi birlikte konuşuruz.</p>\n<h2>Çocuklar tartışmalara tanık olduğunda</h2>\n<p>Çift görüşmesine başvuran ebeveynlerin en sık sorduğu sorulardan biri çocuklarla ilgilidir: "Kavgalarımızı duyuyorlar mı, onları nasıl etkiliyor?" Çocuklar ebeveynlerinin tartışmasını çoğu zaman sanıldığından daha iyi fark eder; kapı kapalı olsa da evdeki gerginliği hissederler. Ebeveynlerin anlaşmazlık yaşaması tek başına çocuk için zararlı değildir. Önemli olan tartışmanın nasıl yürütüldüğü, çocuğun taraf tutmak zorunda bırakılıp bırakılmadığı ve tartışmanın ardından evin yeniden sakinleşip sakinleşmediğidir.</p>\n<p>Görüşmelerde çocuğun önünde nasıl konuşulacağı, sert bir tartışmanın ardından çocuğa ne söylenebileceği ve çocuğun bu durumu kendi suçu gibi görmemesi için neler yapılabileceği de ele alınır. Çocuklarda tartışmaların ardından uyku, okul ya da davranış değişiklikleri fark ediyorsanız ebeveyn danışmanlığı da sürece eklenebilir; bu konuda <a href="/cayyolu-aile-terapisi/">Çayyolu aile terapisi</a> sayfamıza bakabilirsiniz.</p>\n<h2>Görüşme sırasında çocukların bakımı</h2>\n<p>Çayyolu ve çevresinden gelen çiftlerin pratik bir sorusu da görüşme saatinde çocukların kimde kalacağıdır. Çift görüşmeleri, iki kişinin dikkatini birbirine verebilmesi için çocuklar olmadan yapılır. Bu yüzden pek çok çift görüşmeyi çocukların okulda, kursta ya da antrenmanda olduğu saatlere ya da büyüklerin yardım edebildiği hafta sonlarına yerleştirir. Bazı haftalarda bu mümkün olmazsa çocuklar uyuduktan sonra evden birlikte online katılmak da bir seçenektir. Düzeni ilk görüşmede ailenizin programına göre birlikte belirleriz.</p>\n<p>Evde fiziksel şiddet, tehdit ya da korku varsa çift görüşmesi genellikle ilk adım değildir; önce güvenlik gelir. Böyle bir durumda vakit kaybetmeden 112\'yi arayın.</p>'
EKLER['/cayyolu-cift-terapisi/']['tarih'] = '2026-11-25'

EKLER.setdefault('/cayyolu-aile-terapisi/', {'html': '', 'tarih': '2026-11-26'})
EKLER['/cayyolu-aile-terapisi/']['html'] += '\n<h2>Ayrı yaşayan ebeveynlerde tatil ve yılbaşı düzeni</h2>\n<p>Boşanmış ya da ayrı yaşayan ebeveynler için yılbaşı ve yarıyıl tatili, takvimin en hassas dönemlerinden biridir. Çocuğun yılbaşı gecesini hangi evde geçireceği, tatilin nasıl bölüneceği ve büyük ailelerin ziyaretleri, ebeveynler arasında eski kırgınlıkları yeniden canlandırabilir. Çocuk ise çoğu zaman iki taraf arasında kalır; bir evde eğlenirken diğer ebeveyni yalnız bıraktığı için suçluluk duyabilir.</p>\n<p>Aile görüşmelerinde ebeveynlerin, ilişkileri bitmiş olsa da çocuk için ortak bir takvim ve ortak bir dil oluşturmasına yardım ederiz. Tatil planının çocuğa birkaç hafta önceden ve iki ebeveyn tarafından aynı biçimde anlatılması, çocuğun "hangi evde nereye gideceğini" bilmesi ve iki evde de bu özel günlerin kutlanabileceğini duyması, çocuğun kendini güvende hissetmesini kolaylaştırır. Çocuğun iki ebeveynini de sevmesine ve iki evde de mutlu olmasına izin verildiğini hissetmesi, bu dönemin en değerli koruyucusudur.</p>\n<h2>Ergen ve ebeveyn aynı görüşmede</h2>\n<p>Ergenlik döneminde aile görüşmeleri bazen ebeveynlerle ayrı, bazen gençle ayrı, bazen de birlikte yapılır. Ortak görüşmeler özellikle ev kuralları, telefon kullanımı, eve dönüş saatleri ya da okul başarısı gibi konularda tıkanan iletişimi yeniden açmak için işe yarar. Bu görüşmelerde uzman bir hakem gibi davranmaz; herkesin sözünün kesilmeden dinlendiği ve tartışmanın kişilere değil konuya odaklandığı bir ortam kurulmasına yardım eder.</p>\n<p>Gençler çoğu zaman ortak görüşmeye "yine bana kızacaklar" beklentisiyle gelir. Bu nedenle ilk ortak görüşmeden önce gençle kısa bir bireysel görüşme yapmak, onun ne söylemek istediğini ve hangi konuların kendisi için hassas olduğunu öğrenmek için faydalı olabilir.</p>\n<h2>Kardeşler arasında süren çatışmalar</h2>\n<p>Kardeşler arasındaki tartışmalar çoğu evde olağandır. Ancak bazı ailelerde bu çatışmalar evin bütün havasını belirleyecek kadar sıklaşır: Her gün aynı kavgalar, bir çocuğun sürekli "haksızlığa uğradığını" hissetmesi, ebeveynin kendini sürekli hakem rolünde bulması. Aile görüşmelerinde kardeşlerin birbirleriyle anlaşmazlıklarını nasıl çözebileceklerini, ebeveynlerin ne zaman müdahale edip ne zaman geri durabileceğini ve her çocuğun ailede kendine ait bir yeri olduğunu hissetmesi için evde nelerin değişebileceğini birlikte konuşuruz.</p>\n<h2>Aile görüşmesine çocukla birlikte gelmeden önce</h2>\n<p>Pek çok ebeveyn aile görüşmesine çocuğu nasıl getireceğini düşünürken kaygılanır. Çocuğa "sorun sensin, o yüzden gidiyoruz" mesajı vermemek için görüşmeyi ailenin birlikte yaptığı bir şey olarak anlatmak yardımcı olur: "Evde son zamanlarda hepimiz çok geriliyoruz; birlikte konuşabileceğimiz biriyle görüşmeye gideceğiz" gibi. Küçük çocuklar için ofiste oyuncaklar ve resim malzemeleri olduğunu söylemek, ergenler için ise söz hakkının olacağını ve dinleneceğini belirtmek ilk görüşmeyi kolaylaştırır. İlk aile görüşmesinden önce ebeveynlerle kısa bir ön görüşme yapmak da çoğu zaman sürecin daha sakin başlamasını sağlar.</p>\n<p>Ofisimize Ümitköy, Yaşamkent, İncek ve Konutkent\'ten gelen ailelerin çoğu bu ön görüşmeyi okul saatlerinde yapıp aile görüşmesini Cumartesi\'ye planlıyor; böylece çocuklar okul gününü kaçırmadan sürece katılabiliyor.</p>'
EKLER['/cayyolu-aile-terapisi/']['tarih'] = '2026-11-26'

EKLER.setdefault('/cayyolu-psikolojik-danismanlik-merkezi/', {'html': '', 'tarih': '2026-11-27'})
EKLER['/cayyolu-psikolojik-danismanlik-merkezi/']['html'] += '\n<h2>Aynı aileden birden fazla kişi görüşmeye geldiğinde</h2>\n<p>Merkezimizde bir aileden birden fazla kişinin farklı görüşmeler alması sık rastlanan bir durumdur: Çocuk oyun terapisine gelirken ebeveynlerden biri bireysel görüşme alabilir ya da ergen kendi görüşmelerini sürdürürken anne baba ebeveyn danışmanlığına katılabilir. Ailelerin en çok sorduğu soru, bu durumda gizliliğin nasıl korunacağıdır.</p>\n<p>Her danışanın görüşmede paylaştıkları yalnızca kendisine aittir; aynı aileden başka biri görüşme alıyor olsa da bu bilgiler onunla paylaşılmaz. Gerektiğinde aile üyelerinin farklı uzmanlarla çalışması planlanır; böylece herkes kendi alanında daha rahat konuşabilir. Uzmanlar arasında bilgi paylaşımı yalnızca ilgili danışanların açık onayıyla ve sürece katkı sağlayacak ölçüde yapılır. İlk görüşmede bu düzen ailece konuşularak netleştirilir.</p>\n<h2>Görüşmelere ara vermek ve yeniden başlamak</h2>\n<p>Aileler bazen sınav dönemi, taşınma, uzun bir seyahat ya da maddi nedenlerle görüşmelere ara vermek ister. Ara vermek sürecin başarısız olduğu anlamına gelmez. Önemli olan, aranın planlı yapılmasıdır: Son görüşmede o ana kadar neler değiştiği, ara süresince evde nelere dikkat edileceği ve hangi durumda yeniden başvurmanın iyi olacağı birlikte konuşulur.</p>\n<p>Aradan sonra yeniden başlamak isteyen aileler çoğu zaman aynı uzmanla devam etmeyi tercih eder; dosyanın ve sürecin bilinmesi yeniden başlamayı kolaylaştırır. Ara süresince aklınıza takılan bir soru olursa WhatsApp\'tan yazmanız yeterlidir.</p>\n<h2>Okullar ve kurumlarla iş birliği</h2>\n<p>Çayyolu, Ümitköy ve İncek\'teki pek çok okulun rehberlik servisi öğrencilerin desteklenmesinde ailelerle yakın çalışır. Ailenin yazılı onayıyla okul rehberlik servisiyle görüşmek, çocuğun okulda ve evde aynı yaklaşımla desteklenmesine yardım eder. Bu iletişimde yalnızca çocuğun desteklenmesi için gerekli bilgiler paylaşılır; görüşmelerin ayrıntıları gizli kalır.</p>\n<p>Okullar ve kurumlar için veli seminerleri ve öğretmen bilgilendirme toplantıları da düzenliyoruz; konular ve başvuru için <a href="/okul-veli-seminerleri/">okul ve veli seminerleri</a> sayfamıza bakabilirsiniz. Bu çalışmalar, ailelerin bir sorunu büyümeden fark etmesine ve gerektiğinde destek almaya daha erken karar vermesine katkı sağlar.</p>\n<h2>İlk kez başvuran aileler için sık sorular</h2>\n<p>İlk kez bir psikolojik danışmanlık merkezine başvuran aileler çoğu zaman benzer sorular sorar: Çocuğumu ilk görüşmeye getirmeli miyim? Görüşmeler ne sıklıkla yapılır? Süreç ne kadar sürer? Genellikle çocuklar için ilk görüşme yalnızca ebeveynlerle yapılır; çocuğun gelişim öyküsü, sizi endişelendiren durumlar ve evdeki düzen konuşulur. Ardından çocukla tanışma görüşmeleri planlanır. Görüşme sıklığı çoğu zaman haftada birdir; süre ise başvuru nedenine, çocuğun yaşına ve ailenin katılımına göre değişir ve süreç boyunca birlikte değerlendirilir.</p>\n<p>Yetişkinler için de ilk görüşme bir tanışmadır. Bu görüşmede sizi merkezimize getiren konu, ne zamandır sürdüğü ve günlük hayatınızı nasıl etkilediği konuşulur; görüşmenin sonunda devam edip etmemeye siz karar verirsiniz. Randevu almak için WhatsApp\'tan kimin için görüşme istediğinizi ve size uygun saat aralığını yazmanız yeterlidir.</p>'
EKLER['/cayyolu-psikolojik-danismanlik-merkezi/']['tarih'] = '2026-11-27'

EKLER.setdefault('/bireysel-danismanlik/', {'html': '', 'tarih': '2026-11-28'})
EKLER['/bireysel-danismanlik/']['html'] += '\n<h2>Ebeveynler kendileri için başvurduğunda</h2>\n<p>Merkezimize gelen ebeveynlerin çoğu ilk olarak çocukları için başvurur. Görüşmeler ilerledikçe bazıları kendi yorgunluklarını, kaygılarını ya da çocukluklarından taşıdıkları yükleri de konuşma ihtiyacı duyduklarını fark eder. "Çocuğum için buradayım, kendim için gelmek bencillik olur mu?" sorusu sık duyduğumuz bir sorudur.</p>\n<p>Ebeveynin kendi duygusal yükünü hafifletmesi, çocuğa da doğrudan yansır. Daha sakin ve kendini daha iyi tanıyan bir ebeveyn, çocuğunun zor duygularına daha sabırla eşlik edebilir. Bu nedenle ebeveynlerin kendi ihtiyaçları için bireysel görüşmeye başlaması, aile sürecinin bir parçası olarak da düşünülebilir. Çocuğunuz başka bir uzmanla çalışıyorsa sizin görüşmeleriniz farklı bir uzmanla planlanır; böylece iki sürecin de gizliliği korunur.</p>\n<h2>Batı yakasına yeni taşınan yetişkinler</h2>\n<p>Çayyolu, Yaşamkent ve İncek\'e son yıllarda şehrin başka semtlerinden ve başka şehirlerden taşınan pek çok yetişkin var. Yeni bir ev, daha sakin bir çevre ve çocuklar için daha iyi koşullar beklentisiyle yapılan taşınma, beraberinde beklenmedik bir yalnızlık da getirebilir. Eski arkadaşlardan ve aileden uzaklaşmak, yeni bir çevre kurmanın zaman alması ve uzayan iş yolu, kişinin kendini bir süre boşlukta hissetmesine yol açabilir.</p>\n<p>Bireysel görüşmelerde bu geçiş dönemini, yeni çevrede kendinize nasıl yer açabileceğinizi ve taşınmanın getirdiği kayıpları konuşmak için alan açarız. Yeni bir semtte ilk yıl çoğu zaman en zor yıldır; bu duyguların geçici olduğunu bilmek bile bazen rahatlatıcıdır.</p>\n<h2>İş ve ev arasında sıkışan çalışanlar</h2>\n<p>Batı yakasında yaşayan pek çok yetişkin, şehir merkezindeki ya da Eskişehir yolu üzerindeki işyerlerine her gün uzun bir yol gidip gelir. Akşam eve dönüldüğünde ise ev işleri, çocukların ödevleri ve ertesi günün hazırlığı başlar. Kişi gün boyunca hep birilerine yetişmeye çalışırken kendine ait hiçbir zaman kalmadığını fark eder.</p>\n<p>Görüşmelerde bu yoğunluğun içinde size ait küçük alanları nasıl yaratabileceğinizi, sınırlarınızı nasıl koyabileceğinizi ve yorgunluğun ardındaki beklentileri birlikte ele alırız. Görüşme saatlerini iş çıkışına ya da hafta sonuna planlamak mümkündür; ofise gelemeyeceğiniz haftalarda görüşmeler online da sürdürülebilir.</p>\n<h2>Yetişkinler için görüşmeleri planlamak</h2>\n<p>Yetişkinlerle yapılan bireysel görüşmeler genellikle haftada bir, yaklaşık 50 dakika sürer. İlk görüşmede sizi merkezimize getiren konu ve beklentileriniz konuşulur; sürecin ne sıklıkla ve ne kadar süreyle devam edeceğine birlikte karar verilir. İş ve aile programı yoğun olan danışanlarımız için görüşmeler sabah saatlerine, iş çıkışına ya da Cumartesi gününe planlanabilir. Bazı haftalarda yüz yüze, bazı haftalarda online görüşmek de mümkündür; önemli olan sizin için sürdürülebilir bir düzen kurmaktır. Görüşmelerde konuşulanlar gizli tutulur; aynı aileden başka biri merkezimizde görüşüyor olsa bile bu bilgiler paylaşılmaz. İlk görüşmenin sonunda devam edip etmemeye siz karar verirsiniz; bu karar için kendinize zaman tanımanız da olağandır. Randevu için WhatsApp\'tan size uygun gün ve saat aralığını yazmanız yeterlidir.</p>'
EKLER['/bireysel-danismanlik/']['tarih'] = '2026-11-28'

# 7 Ara 2026 (M kararı: para aramaları) – Eryaman: çocuk psikoloğu, klinik psikolog sorusu, Elvankent/Bağlıca, ilk arama, uzmandan gözlem
EKLER['/eryaman-psikolog/']['html'] += '''
<h2>Eryaman'da çocuk psikoloğu arayan aileler için</h2>
<p>Eryaman'dan bize ulaşan ailelerin önemli bir kısmı çocukları için arıyor. En sık duyduğumuz konular uyku ve yeme düzenindeki değişiklikler, kardeş kıskançlığı, okulda arkadaşlık sorunları, öfke nöbetleri ve ekran süresi üzerine yaşanan tartışmalardır. Küçük çocuklar yaşadıklarını çoğu zaman sözle anlatamaz; bu nedenle görüşmelerde oyun, resim ve hikâye gibi çocuğun kendi dilini kullanırız.</p>
<p>Çocukla çalışmaya başlamadan önce genellikle ebeveynlerle ayrı bir ilk görüşme yapılır. Bu görüşmede çocuğun gelişim öyküsü, evdeki ve okuldaki durumu, ailenin şimdiye kadar neleri denediği konuşulur. Ardından çocukla birkaç tanışma görüşmesi yapılır ve süreç ebeveyn görüşmeleriyle birlikte ilerler. Çocuğun değişimi büyük ölçüde evdeki küçük düzenlemelerle desteklendiği için ebeveynin sürece katılması önemlidir. Yaş gruplarına göre nasıl çalıştığımızı <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> ve <a href="/oyun-terapisi-ankara/">oyun terapisi</a> sayfalarımızda ayrıntılı anlattık.</p>
<h2>"Klinik psikolog mu, psikolog mu?" sorusu</h2>
<p>Eryaman'dan arayanların sık sorduğu sorulardan biri, aradıkları kişinin klinik psikolog olup olmadığıdır. Klinik psikoloji, psikoloji lisansının ardından alınan yüksek lisans eğitimiyle ilgili bir unvandır. Unvan sorusundan daha önemli olan, uzmanın sizin konunuzda, örneğin çocuklarla, ergenlerle ya da çiftlerle ne kadar deneyimli olduğu ve hangi yöntemlerle çalıştığıdır. İlk görüşmeden önce uzmanın eğitimini, çalıştığı yaş grubunu ve yaklaşımını sormaktan çekinmeyin; bu sorular size uygun kişiyi bulmanın en sağlam yoludur. Uzmanlarımızın eğitim ve çalışma alanlarını <a href="/uzmanlarimiz/">uzmanlarımız</a> sayfasında görebilirsiniz.</p>
<p>Psikolog ilaç yazmaz. İlaç tedavisi gerekebilecek durumlarda bir psikiyatriste başvurmanız gerekir; bu durumda görüşmeler psikiyatri takibiyle birlikte sürdürülebilir.</p>
<h2>Elvankent, Bağlıca ve Etimesgut'tan gelenler</h2>
<p>Eryaman'ın yanı sıra Elvankent, Bağlıca ve Etimesgut'tan da danışanlarımız var. Bu bölgelerden gelenlerin çoğu özel araçla ulaşıyor; ofisimizde ücretsiz otopark bulunuyor. Okul ve iş saatleri yoğun olan aileler akşam ya da hafta sonu saatlerini tercih edebiliyor. Her hafta gelmenin zor olduğu dönemlerde bazı görüşmeler online yapılabilir; ancak küçük çocuklarla yapılan oyun görüşmeleri için yüz yüze görüşme daha uygundur.</p>
<h2>İlk aradığınızda neler konuşulur?</h2>
<p>İlk aramada sizden uzun bir açıklama beklenmez. Genellikle görüşmenin kimin için olduğu (çocuğunuz, ergeniniz, kendiniz ya da çift olarak), konunun kısaca ne olduğu ve hangi gün ve saatlerin size uygun olduğu sorulur. Çocuğunuz için arıyorsanız çocuğun yaşını ve okulda ya da evde en çok neyin zorladığını söylemeniz yeterlidir. Bu bilgilerle size uygun uzman ve görüşme türü önerilir. Aklınızdaki soruları, örneğin görüşmenin ne kadar süreceğini, ebeveynin görüşmeye katılıp katılmayacağını ya da online seçeneği, bu aşamada sorabilirsiniz. Karar vermek için acele etmenize gerek yoktur; önce bilgi almak, sonra randevu planlamak da mümkündür.</p>
<h2>Uzmandan gözlem: "Biraz daha bekleyelim, geçer mi?"</h2>
<p>Eryaman'dan gelen ebeveynlerin ilk görüşmede en sık söylediği cümlelerden biri, "Geçer diye bekledik" oluyor. Çocuklarda bazı zorluklar gerçekten zamanla kendiliğinden azalır. Ancak sorun okul hayatını, arkadaşlıklarını ya da aile içindeki havayı birkaç aydır etkiliyorsa, bir uzmanla konuşmak hem ebeveyni rahatlatır hem de neyin beklenebileceğini, neyin destek gerektirdiğini netleştirir. Çoğu zaman tek bir ebeveyn görüşmesi bile evde neyin değişebileceğine dair somut adımlar verir.</p>
<p>Eryaman'dan görüşme planlamak için bize WhatsApp'tan yazabilir ya da arayabilirsiniz; size ve çocuğunuza uygun gün ve saati birlikte belirleriz.</p>
'''
EKLER['/eryaman-psikolog/']['tarih'] = '2026-12-07'

# 14 Ara 2026 (GSC: "oyun terapisi ankara çocuk psikiyatrisi" 138 gösterim; Google çocuk psikoloğu sayfasını seçiyor) – oyun terapisi / çocuk psikiyatrisi ayrımı
EKLER.setdefault('/oyun-terapisi-ankara/', {'html': '', 'tarih': '2026-12-14'})
EKLER['/oyun-terapisi-ankara/']['html'] += """
<h2>Oyun terapisi mi, çocuk psikiyatrisi mi?</h2>
<p>Ankara'da çocuğu için destek arayan ailelerin sık sorduğu sorulardan biri, oyun terapisine mi yoksa bir çocuk ve ergen psikiyatristine mi başvurmaları gerektiğidir. Çocuk ve ergen psikiyatristi tıp doktorudur; tıbbi değerlendirme yapar ve gerekli gördüğünde ilaç tedavisi başlatabilir. Oyun terapisi ise psikologlar tarafından yürütülen, ilaç kullanılmayan bir yöntemdir: Çocuk, yaşadıklarını oyun, resim ve hikâye yoluyla ifade eder; ebeveyn görüşmeleriyle birlikte ilerler.</p>
<p>İki yaklaşım birbirinin alternatifi değildir; bazı çocuklar için birlikte yürütülür. Uyku, yeme ya da dikkat sorunları çok yoğunsa, çocuk kendine zarar veriyorsa ya da günlük işlevselliği ciddi biçimde bozulduysa önce bir psikiyatri değerlendirmesi önerilir. Kaygı, korkular, öfke patlamaları, kardeş kıskançlığı, okul uyumu ya da zorlayıcı bir olay sonrası tepkiler gibi durumlarda oyun terapisiyle başlamak çoğu zaman uygundur. Yaş gruplarına göre nasıl çalıştığımızı <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> sayfamızda da anlattık.</p>
"""
EKLER['/oyun-terapisi-ankara/']['tarih'] = '2026-12-14'

# 23 Ara 2026 (para araması 'çocuk psikoloğu'; sayfa 1.505 kelime) – yaş grupları, kardeş, ayrılık, ekran, uzmandan gözlem
EKLER['/cayyolu-cocuk-psikologu/']['html'] += """
<h2>Hangi yaştaki çocuklarla çalışıyoruz?</h2>
<p>Çocuk görüşmeleri okul öncesi dönemden ergenliğe kadar geniş bir yaş aralığını kapsar; yöntem ise yaşa göre değişir. Üç-altı yaş arasındaki çocuklarda çalışma büyük ölçüde oyun ve ebeveyn görüşmeleri üzerinden yürür. Bu yaşta çocuk duygusunu sözle anlatmakta zorlanır; uyku, yemek, tuvalet alışkanlıkları ya da ayrılık anlarındaki tepkiler çoğu zaman ilk işaretlerdir. İlkokul çağında oyunun yanına konuşma, çizim ve günlük hayattan örneklerle çalışma eklenir. On iki yaşından sonra ise gencin kendi alanı ve mahremiyeti daha belirleyici hâle gelir; ebeveyn görüşmeleri devam eder ama gencin sesi öne çıkar.</p>
<h2>Kardeş geldiğinde ya da evde düzen değiştiğinde</h2>
<p>Yeni bir kardeşin doğumu, taşınma, okul değişikliği ya da ebeveynlerden birinin iş düzeninin değişmesi çocukların dengesini beklenenden fazla etkileyebilir. Bazı çocuklar daha küçük yaştaki davranışlara geri döner, bazıları öfkeli ya da içine kapanık görünür. Bu tepkiler çoğu zaman değişime uyum sürecinin parçasıdır. Haftalar geçtikçe azalmıyor, okul ya da arkadaşlık ilişkilerine yayılıyorsa bir uzmanla konuşmak ebeveynin ne yapacağını netleştirmesine yardımcı olur.</p>
<h2>Ayrılık ve boşanma sürecindeki çocuklar</h2>
<p>Ebeveynlerin ayrılık sürecinde çocuklar çoğu zaman suçluluk, sadakat çatışması ya da "bir daha birlikte olurlar mı" umuduyla yaşar. Görüşmelerde çocuğun bu duyguları güvenli bir ortamda anlatabilmesi ve iki ebeveynin de çocuğa aynı dili kullanabilmesi üzerinde çalışılır. Yetişkinlerin kendi süreçleri için <a href="/bosanma-sonrasi-danismanlik/">boşanma sonrası danışmanlık</a> sayfamızda daha fazla bilgi bulabilirsiniz.</p>
<h2>Ekran, tablet ve telefon</h2>
<p>Ailelerin en sık başvuru nedenlerinden biri ekran süresi ve bunun etrafında yaşanan kavgalardır. Görüşmelerde yalnızca süreyi azaltmaya değil, ekranın çocuğun gününde hangi ihtiyacı karşıladığına da bakılır: sıkılma, yalnızlık, kaygıdan kaçış ya da arkadaşlarla bağ kurma. Bu ihtiyaç anlaşıldığında kurallar da daha az çatışmayla uygulanabilir. Konuyla ilgili ayrıntılı yazımız: <a href="/cocuklar-ve-sosyal-medya/">çocuklar ve sosyal medya</a>.</p>
<h2>Uzmandan gözlem: "Bizde bir sorun yok, sadece öğrenmek istedik"</h2>
<p>Yaşamkent ofisimizde sık karşılaştığımız bir durum, ebeveynlerin bir sorundan çok bir merakla gelmesidir: "Çocuğumuz yaşına uygun mu gelişiyor, biz doğru mu yapıyoruz?" Bu tür görüşmeler çoğu zaman birkaç ebeveyn görüşmesiyle tamamlanır ve ailenin kendine güvenini artırır. Destek almak için bir krizin olması gerekmez; erken yapılan kısa bir değerlendirme, ileride büyüyebilecek zorlukların önüne geçebilir. Çocuğunuzun ya da sizin güvenliğinizle ilgili acil bir durum varsa beklemeden 112'yi arayın.</p>
"""
EKLER['/cayyolu-cocuk-psikologu/']['sss'] = EKLER['/cayyolu-cocuk-psikologu/'].get('sss', []) + [
    ["Çocuk psikoloğu kaç yaşından itibaren görüşme yapar?", "Okul öncesi dönemden itibaren görüşme yapılabilir. Üç-altı yaşta çalışma çoğunlukla oyun ve ebeveyn görüşmeleriyle yürür; yaş büyüdükçe çocukla doğrudan yapılan görüşmelerin payı artar."],
    ["Bir sorun olmadan da çocuk psikoloğuna gidilir mi?", "Evet. Çocuğunun gelişimini merak eden ya da ebeveynlik konusunda yol almak isteyen aileler için birkaç ebeveyn görüşmesi yeterli olabilir; destek almak için kriz beklemek gerekmez."]]
EKLER['/cayyolu-cocuk-psikologu/']['tarih'] = '2026-12-23'

# 25 Ara 2026 (kullanıcı: "semt sayfalarını geliştir") – her semte özgü tek konu + yeni çocuk psikoloğu sayfalarına bağlam bağlantısı
def _semt(p, html):
    EKLER.setdefault(p, {'html': '', 'tarih': '2026-12-25'})
    EKLER[p]['html'] += html
    EKLER[p]['tarih'] = '2026-12-25'

_semt('/umitkoy-psikolog/', """
<h2>Ümitköy'de yaşlanan anne babasına bakım verenler</h2>
<p>Ümitköy'den başvuran yetişkinlerin bir kısmı, kendi işi ve çocuklarıyla birlikte yaşlanan anne babasının bakımını da üstlenmiş kişilerdir. Doktor randevuları, ilaç takibi ve her gün değişen ihtiyaçlar arasında kişi kendine ayıracak zaman bulamaz; suçluluk, öfke ve yorgunluk aynı anda yaşanabilir. Görüşmelerde bakım yükünü kardeşlerle ve aileyle nasıl paylaşabileceğiniz, kendi sınırlarınızı nasıl koruyabileceğiniz ve bu dönemin getirdiği yas duygularıyla nasıl baş edebileceğiniz konuşulur.</p>
<p>Uzmandan gözlem: Bakım veren yetişkinler çoğu zaman "şikâyet etmeye hakkım yok" diye düşünerek yorgunluklarını kimseyle paylaşmaz. Bu duyguları dile getirebilmek bile çoğu kişi için ilk rahatlamadır.</p>
<p>Çocuğunuz için destek arıyorsanız <a href="/umitkoy-cocuk-psikologu/">Ümitköy çocuk psikoloğu</a> sayfamıza bakabilirsiniz.</p>
""")
_semt('/yasamkent-psikolog/', """
<h2>Yaşamkent'te ilk kez destek almaya karar veren erkekler</h2>
<p>Yaşamkent ofisimize başvuranlar arasında, hayatında ilk kez bir psikologla görüşmeye karar veren erkeklerin sayısı az değildir. Çoğu zaman bu karar uzun bir bekleyişin ardından gelir: İş yerindeki gerginlik, evdeki tartışmalar ya da uyku sorunları bir süre "idare edilir", sonra taşınamaz hâle gelir. Pek çok erkek ilk görüşmede ne anlatacağını bilemeyeceğinden, duygularını ifade etmekte zorlanacağından endişe eder. Görüşmeler bu konuda baskı kurmadan, somut sorunlardan başlayarak ilerler.</p>
<p>Uzmandan gözlem: Erkek danışanların sık kurduğu cümle "Ben aslında eşim istediği için geldim" olur. Birkaç görüşme sonra pek çoğu, kendisi için de konuşmaya değer konular olduğunu fark eder.</p>
<p>Çocuğunuz için destek arıyorsanız <a href="/yasamkent-cocuk-psikologu/">Yaşamkent çocuk psikoloğu</a> sayfamıza bakabilirsiniz.</p>
""")
_semt('/konutkent-psikolog/', """
<h2>Konutkent'te evden çalışanlar: sınırlar ve yalnızlık</h2>
<p>Konutkent'ten başvuran yetişkinlerin bir bölümü evden ya da karma düzende çalışıyor. Evden çalışmak yol yorgunluğunu azaltsa da iş ile özel hayat arasındaki sınırı bulanıklaştırabilir: Mesai saatleri uzar, mola verilmez, gün boyunca kimseyle yüz yüze konuşulmaz. Bir süre sonra kişi kendini hem yorgun hem yalnız hissedebilir. Görüşmelerde gün içinde iş ile dinlenme arasında net geçişler kurmak, sosyal temasın azalmasının etkilerini fark etmek ve aileyle aynı evde çalışırken ortaya çıkan gerginlikleri konuşmak üzerinde durulur.</p>
<p>Uzmandan gözlem: Evden çalışan danışanlar çoğu zaman yalnızlığı en son fark ettikleri sorun olarak anlatır; önce isteksizlik ve dikkat dağınıklığı fark edilir, yalnızlık ancak konuşurken ortaya çıkar.</p>
""")
_semt('/incek-psikolog/', """
<h2>İncek'te kuşaklar bir arada: büyükanne ve büyükbabayla yakın yaşamak</h2>
<p>İncek'ten gelen ailelerin bir kısmı, çocuk bakımında büyükanne ve büyükbabadan destek alıyor ya da onlarla aynı sitede, hatta aynı evde yaşıyor. Bu yakınlık büyük bir destek olduğu kadar zaman zaman gerginlik kaynağı da olabilir: Çocuk yetiştirmede farklı yaklaşımlar, ebeveynin kararlarının sorgulanması ya da çocuğun iki farklı kural düzeni arasında kalması gibi. Aile görüşmelerinde kuşaklar arasında saygılı bir iş bölümü kurmak ve çocuk için tutarlı bir düzen oluşturmak üzerine çalışılır.</p>
<p>Uzmandan gözlem: Bu konuda başvuran ebeveynler çoğu zaman "yardımlarına ihtiyacımız var, kırmak istemiyoruz" der. Sınır koymak ilişkiyi bozmak anlamına gelmez; çoğu zaman herkesin rolünü netleştirerek ilişkiyi rahatlatır.</p>
""")
_semt('/beysukent-psikolog/', """
<h2>Beysukent'te birlikte yaşamaya başlayan çiftler</h2>
<p>Beysukent ve çevresinden başvuran genç yetişkinlerin bir kısmı, partneriyle yeni birlikte yaşamaya başlamış ya da evliliğin ilk yılındaki çiftlerdir. Ayrı evlerde sorunsuz görünen ilişki, aynı çatı altında ev işleri, para, arkadaş ve aile ziyaretleri gibi konularda yeni tartışmalar getirebilir. Bu dönemde yaşanan anlaşmazlıklar çoğu zaman iki kişinin farklı aile alışkanlıklarını tek bir düzende birleştirme çabasıdır. Çift görüşmelerinde beklentileri açıkça konuşmak ve ortak kurallar oluşturmak üzerinde durulur.</p>
<p>Uzmandan gözlem: Genç çiftler sorunların "küçük" olduğunu düşünerek destek almayı erteler. Oysa ilk yıllarda kazanılan konuşma alışkanlığı, ileride gelecek büyük değişimlerde çiftin en güçlü dayanağı olur.</p>
""")
_semt('/bilkent-psikolog/', """
<h2>Bilkent'te başka şehirden ya da yurt dışından gelen öğrenciler</h2>
<p>Bilkent ve Beytepe çevresinden başvuran öğrencilerin önemli bir kısmı ailesinden uzakta, ilk kez kendi başına yaşıyor. Ev özlemi, yeni bir şehre ve kampüs hayatına uyum, arkadaş çevresi kurmanın zorluğu ve aileye "her şey yolunda" görüntüsü verme baskısı bu dönemde sık konuşulan konulardır. Uyum zorlukları çoğu zaman ilk dönemin sonunda, sınavlarla birlikte belirginleşir. Görüşmelerde öğrencinin yeni hayatında destek kaynaklarını çoğaltması ve kendi temposunu bulması üzerine çalışılır; görüşmeler ders programına göre yüz yüze ya da online planlanabilir.</p>
<p>Uzmandan gözlem: Ailesinden uzakta okuyan öğrenciler zorlandıklarını aileye söylemekten çoğu zaman kaçınır; "endişelenmesinler" diye düşünürler. Bu yükü kimseyle paylaşmamak, zorluğu olduğundan daha ağır hissettirebilir.</p>
""")
_semt('/alacaatli-psikolog/', """
<h2>Alacaatlı'da hamilelik ve doğum sonrası dönem</h2>
<p>Alacaatlı'dan başvuran genç ailelerin bir kısmı, ilk bebeğini bekleyen ya da yeni doğum yapmış ebeveynlerdir. Hamilelikte doğuma ve bebeğin sağlığına dair kaygılar, doğumdan sonra uykusuzluk, yetersizlik hissi ve eşler arasında değişen iş bölümü bu dönemin sık konuşulan konularıdır. Bu duyguların bir kısmı geçicidir; birkaç haftadan uzun süren belirgin çökkünlük, yoğun kaygı ya da bebeğe bağlanmakta zorlanma ise destek gerektirir. Gerektiğinde hekimle birlikte yürütülecek bir süreç önerilir.</p>
<p>Uzmandan gözlem: Yeni anneler çoğu zaman "mutlu olmam gerekirken neden böyle hissediyorum" diye kendini suçlar. Bu duyguların konuşulabilir olduğunu bilmek, yardım istemenin önündeki en büyük engeli kaldırır. Kendinize ya da bebeğinize zarar verme düşünceleri varsa beklemeden 112'yi arayın.</p>
""")
_semt('/eryaman-psikolog/', """
<h2>Vardiyalı ve düzensiz saatlerde çalışanlar</h2>
<p>Eryaman ve Etimesgut'tan başvuranlar arasında vardiyalı ya da düzensiz saatlerde çalışan yetişkinler de var. Değişen çalışma saatleri uyku düzenini bozar, aileyle geçirilen zamanı azaltır ve zamanla sinirlilik, yorgunluk ve isteksizlik olarak geri döner. Bu kişilerin en sık sorduğu soru, düzensiz bir programla düzenli görüşme yapılıp yapılamayacağıdır. Görüşmeler pazar dahil her gün 09:00–22:00 arasında planlanabildiği için vardiya değişikliklerine göre gün ve saat esnetilebilir; gerektiğinde online görüşmeyle süreklilik korunur.</p>
<p>Uzmandan gözlem: Vardiyalı çalışanlar çoğu zaman uyku sorunlarını işin doğal bir parçası olarak kabul eder. Uyku düzeni üzerine yapılan küçük değişiklikler bile ruh hâline beklenenden fazla yansıyabilir.</p>
""")
EKLER['/cayyolu-cocuk-psikologu/']['html'] += """
<p>Ümitköy, Yaşamkent ve Konutkent'ten gelen aileler için ayrıntılar: <a href="/umitkoy-cocuk-psikologu/">Ümitköy çocuk psikoloğu</a> · <a href="/yasamkent-cocuk-psikologu/">Yaşamkent çocuk psikoloğu</a> · <a href="/konutkent-cocuk-psikologu/">Konutkent çocuk psikoloğu</a>.</p>
"""
EKLER['/cayyolu-cocuk-psikologu/']['tarih'] = '2026-12-25'
EKLER['/eryaman-psikolog/']['tarih'] = '2026-12-26'

# 26 Ara 2026 – yeni semt sayfalarına ek özgün bölümler
EKLER.setdefault('/koru-psikolog/', {'html': '', 'tarih': '2026-12-26'})
EKLER['/koru-psikolog/']['html'] += """
<h2>Ekran, telefon ve ev kuralları üzerine pazarlık</h2>
<p>Koru'daki ailelerle yaptığımız görüşmelerde ekran kullanımı neredeyse her zaman gündeme geliyor. Kural koymak kolay, uygulamak zordur: Ebeveynler bir gün sıkı, ertesi gün yorgunluktan gevşek davrandığında çocuklar kuralın değil ebeveynin ruh hâlinin önemli olduğunu öğrenir. Görüşmelerde yalnızca süreyi azaltmaya değil, ekranın çocuğun gününde hangi ihtiyacı karşıladığına bakıyoruz: sıkılma, arkadaşlarla bağ kurma, kaygıdan uzaklaşma ya da sadece dinlenme. İhtiyaç anlaşıldığında, kurallar da daha az tartışmayla ve ailenin gerçek düzenine uygun biçimde konabiliyor.</p>
<h2>Okulla birlikte çalışmak</h2>
<p>Çocuğun zorlandığı konu okulda da görünüyorsa öğretmen ve okul rehberlik servisiyle iletişim süreci kolaylaştırır. Bu iş birliği yalnızca ailenin bilgisi ve onayıyla yapılır; görüşmelerin içeriği okulla paylaşılmaz, yalnızca çocuğa nasıl destek olunabileceğine dair genel öneriler konuşulur. Pek çok ailede evde ve okulda aynı dilin kullanılması, çocuğun kendini daha güvende hissetmesini sağlıyor. Okul değiştiren ya da yeni bir okula başlayan çocuklarda bu iş birliği özellikle ilk aylarda değerlidir.</p>
"""
EKLER['/koru-psikolog/']['tarih'] = '2026-12-26'

EKLER.setdefault('/mutlukent-psikolog/', {'html': '', 'tarih': '2026-12-26'})
EKLER['/mutlukent-psikolog/']['html'] += """
<h2>Emekliliğe yaklaşırken günlük düzen ve kimlik</h2>
<p>Emeklilik çoğu zaman uzun süredir beklenen bir dönemdir; ama işin sağladığı düzen, unvan ve sosyal çevre bir anda ortadan kalktığında kişi kendini boşlukta hissedebilir. Mutlukent'ten gelen bazı danışanlar ilk aylarda keyifle başlayan serbest zamanın birkaç ay içinde huzursuzluğa ve uyku sorunlarına dönüştüğünü anlatıyor. Eşlerin ikisinin de evde daha fazla vakit geçirmeye başlaması da yeni bir uyum gerektirir; kimin hangi alanda söz sahibi olduğu, ev içindeki rutinler ve birbirine ne kadar alan bırakıldığı yeniden konuşulur. Görüşmelerde bu geçişi planlamak, kişinin değer verdiği şeylere göre yeni bir gün düzeni kurmasına yardım eder.</p>
<h2>Sağlıkla ilgili kaygılar</h2>
<p>Yaş ilerledikçe kendi sağlığına ya da eşinin sağlığına dair kaygılar artabilir. Bazı kişiler bedenindeki her değişikliği uzun süre zihninde evirip çevirir, sık sık internette belirti araştırır ya da tersine doktora gitmekten kaçınır. Tıbbi değerlendirmenin yerini tutmasa da psikolojik görüşmeler, bu kaygının günlük hayatı ne ölçüde etkilediğini anlamaya ve kaygıyla daha sakin bir ilişki kurmaya yardımcı olur. Bedensel belirtiler yeniyse ya da şiddetleniyorsa önce bir hekim muayenesi önerilir.</p>
"""
EKLER['/mutlukent-psikolog/']['tarih'] = '2026-12-26'

EKLER.setdefault('/dodurga-psikolog/', {'html': '', 'tarih': '2026-12-26'})
EKLER['/dodurga-psikolog/']['html'] += """
<h2>Uzun iş yolu ve akşamları ailece kalan zaman</h2>
<p>Dodurga'ya taşınan pek çok ebeveyn için işe gidiş geliş süresi uzamış durumda. Akşam eve gelindiğinde çocukların yemek, ödev ve uyku saatine kısa bir zaman kalıyor; bu kısa zaman da çoğu zaman yorgunluk ve aceleyle geçiyor. Ebeveynler bunun suçluluğunu, çocuklar ise ilgisizliğini yaşayabiliyor. Görüşmelerde zamanın uzunluğundan çok niteliği üzerine çalışıyoruz: yatmadan önce on dakikalık telefonsuz bir sohbet, hafta sonu çocuğun seçtiği küçük bir etkinlik ya da sabah kahvaltısında birkaç dakikalık ortak an. Küçük ve düzenli ritüeller, çocuğun ebeveyniyle bağını güvende hissetmesine yardım eder.</p>
<h2>Ebeveyn tükenmişliği</h2>
<p>Küçük çocuk büyüten ebeveynlerde sürekli yorgunluk, çabuk sinirlenme ve "artık hiçbir şeye yetişemiyorum" duygusu sık görülür. Bu tablo çoğu zaman sevgi eksikliği değil, uzun süre dinlenmeden taşınan yükün sonucudur. Ebeveyn danışmanlığında hem çocukla ilgili kaygılar hem de ebeveynin kendi sınırları ele alınır. Eşler arasında iş bölümünü yeniden düzenlemek, destek isteyebileceği kişileri belirlemek ve kendine küçük de olsa ayrı bir zaman açmak bu yükü hafifletmenin ilk adımlarıdır.</p>
"""
EKLER['/dodurga-psikolog/']['tarih'] = '2026-12-26'

EKLER.setdefault('/angora-evleri-psikolog/', {'html': '', 'tarih': '2026-12-26'})
EKLER['/angora-evleri-psikolog/']['html'] += """
<h2>Uzakta okuyan ya da yaşayan çocuğu olan aileler</h2>
<p>Bu bölgeden gelen ailelerin bir kısmının çocukları başka bir şehirde ya da yurt dışında okuyor. Gencin uzakta yaşadığı ilk yıl hem gence hem aileye yeni bir uyum yükler: Ebeveyn haber alamadığında kaygılanır, sık aradığında gencin özerklik ihtiyacıyla çatışır. Bazı gençler zorlandığını aileyi üzmemek için saklar. Görüşmelerde ebeveynlerin bu kaygıyla nasıl baş edebileceği ve gençle güvene dayalı, boğmayan bir iletişim düzeninin nasıl kurulabileceği konuşulur. Gerektiğinde gencin kendisiyle de online görüşmeler planlanabilir.</p>
<h2>Online görüşmeyle süreklilik</h2>
<p>İş seyahatleri, yoğun dönemler ya da yaz aylarında şehir dışında geçirilen zamanlar düzenli görüşmeleri aksatabilir. Bu yüzden Angora Evleri'nden gelen danışanlarla en baştan, gerektiğinde online görüşmeye geçme seçeneğini konuşuyoruz. Online görüşmeler aynı uzmanla, aynı süre ve yapıda yürür; evde rahatça konuşulabilecek, sesin duyulmayacağı bir oda yeterlidir. Pek çok danışan yüz yüze başlayıp yoğun haftalarda online devam ederek süreci yarıda bırakmadan tamamlıyor.</p>
"""
EKLER['/angora-evleri-psikolog/']['tarih'] = '2026-12-26'
for _p in ('/umitkoy-psikolog/', '/yasamkent-psikolog/', '/konutkent-psikolog/', '/incek-psikolog/', '/beysukent-psikolog/', '/bilkent-psikolog/', '/alacaatli-psikolog/'):
    EKLER.setdefault(_p, {'html': '', 'tarih': '2026-12-26'})
    EKLER[_p]['tarih'] = '2026-12-26'

# 26 Ara: telefon odaklı açıklamalar (sonuçta numarayı görüp doğrudan arama)
ACIKLAMA.update({'/umitkoy-psikolog/': "Ümitköy'e birkaç dakika mesafede, ücretsiz otoparklı ofiste yetişkin, çift, çocuk ve ergen görüşmeleri; her gün 09–22. Randevu: 0552 418 79 73.", '/yasamkent-psikolog/': "Yaşamkent'te yüz yüze psikolojik danışmanlık: yetişkin, çift, aile, çocuk ve ergen. Ücretsiz otopark, her gün 09–22. Randevu: 0552 418 79 73.", '/konutkent-psikolog/': "Konutkent'te Dumlupınar Bulvarı ofisinde yetişkin, çift, çocuk ve ergen görüşmeleri; ücretsiz otopark, her gün 09–22. Randevu: 0552 418 79 73.", '/incek-psikolog/': "İncek'e yakın ofiste çocuk, ergen, aile, çift ve yetişkin görüşmeleri; ücretsiz otopark, yüz yüze ya da online. Randevu: 0552 418 79 73.", '/beysukent-psikolog/': "Beysukent'e yakın ofiste yetişkin, üniversite öğrencisi, çift ve ergen görüşmeleri; yüz yüze ya da online, her gün 09–22. Randevu: 0552 418 79 73.", '/bilkent-psikolog/': "Bilkent'ten gelenler için Konutkent ofisinde yüz yüze ya da online görüşme; öğrenci, yetişkin ve çift. Her gün 09–22. Randevu: 0552 418 79 73.", '/alacaatli-psikolog/': "Alacaatlı'ya yakın Konutkent ofisinde yetişkin, çift, çocuk ve ergen görüşmeleri; ücretsiz otopark, her gün 09–22. Randevu: 0552 418 79 73.", '/cayyolu-terapist/': "Çayyolu'nda terapist arıyorsanız: yetişkin, çift, çocuk ve aile görüşmeleri, Yaşamkent ofisi, her gün 09–22. Randevu: 0552 418 79 73.", '/koru-psikolog/': "Koru'dan psikolog arayanlar için Konutkent ofisinde yüz yüze ya da online görüşme; ücretsiz otopark, her gün 09–22. Randevu: 0552 418 79 73.", '/mutlukent-psikolog/': "Mutlukent'ten psikolog arayanlar için Konutkent ofisinde yüz yüze ya da online görüşme; ücretsiz otopark, her gün 09–22. Randevu: 0552 418 79 73.", '/dodurga-psikolog/': "Dodurga'dan psikolog arayanlar için Konutkent ofisinde yüz yüze ya da online görüşme; ücretsiz otopark, her gün 09–22. Randevu: 0552 418 79 73.", '/angora-evleri-psikolog/': "Angora Evleri'nden psikolog arayanlar için Konutkent ofisinde yüz yüze ya da online görüşme; her gün 09–22. Randevu: 0552 418 79 73.", '/eryaman-psikolog/': "Eryaman ve Etimesgut'tan online görüşme ya da Yaşamkent ofisinde yüz yüze (araçla ~20–30 dk, ücretsiz otopark). Randevu: 0552 418 79 73."})

# 28 Ara 2026 – Konutkent çocuk sayfasına çift yönlü bağlantılar
EKLER['/konutkent-psikolog/']['html'] += """
<p>Çocuğunuz için destek arıyorsanız aynı semtteki ofisimizde yapılan görüşmeleri <a href="/konutkent-cocuk-psikologu/">Konutkent çocuk psikoloğu</a> sayfamızda anlattık.</p>
"""
for _p, _ad in (('/umitkoy-cocuk-psikologu/', 'Ümitköy'), ('/yasamkent-cocuk-psikologu/', 'Yaşamkent')):
    EKLER.setdefault(_p, {'html': '', 'tarih': '2026-12-28'})
    EKLER[_p]['html'] += '\n<p>Ofisimiz Konutkent\'te olduğu için Konutkent\'ten gelen aileler için ayrı bir sayfa hazırladık: <a href="/konutkent-cocuk-psikologu/">Konutkent çocuk psikoloğu</a>.</p>\n'

# 28 Ara GSC: düşük TO blog açıklamaları
ACIKLAMA.update({'/cocugum-arkadas-edinemiyor/': 'Çocuğunuz arkadaş edinemiyorsa: utangaçlık mı, destek gerektiren bir durum mu? İşaretler ve evde yapılabilecekler. Çayyolu randevu: 0552 418 79 73', '/cocugum-tirnak-yiyor/': "Tırnak yemenin olası nedenleri, uyarmak yerine işe yarayan yaklaşımlar ve uzmana ne zaman başvurulmalı. Çayyolu'nda randevu: 0552 418 79 73", '/ergen-cocuk-odasindan-cikmiyor/': 'Odasından çıkmayan, konuşmayan ergen: olağan ergenlik ile destek gerektiren içe kapanmayı ayırt eden işaretler. Çayyolu randevu: 0552 418 79 73', '/cocugum-ders-calismak-istemiyor/': 'Çocuğunuz ders çalışmak istemiyorsa: olası nedenler, ödev saatini kavgaya çevirmeden yapılabilecekler ve ne zaman destek almalı. Randevu: 0552 418 79 73', '/cocugum-cok-utangac/': 'Yeni ortamlarda çok çekingen çocuk: utangaçlık ile kaygının farkı, evde yapılabilecekler, ne zaman uzmana gidilir. Çayyolu randevu: 0552 418 79 73'})
# 28 Ara: dizinde kalan kişilik sayfasına bağlantı (diğer kişilik sayfaları noindex oldu)
for _k in ('/bireysel-danismanlik/', '/yetiskinler-icin/'):
    EKLER[_k]['html'] += '\n<p>Kişilik özelliklerinin günlük hayattaki zorluklarla ilişkisini merak ediyorsanız <a href="/kisilik-orgutlenmesi-duzeyi-bozuklugun-siddeti/">kişilik örgütlenmesi ve düzeyleri</a> yazımıza göz atabilirsiniz.</p>'

# 28 Ara GSC paketi: Ümitköy SSS (ümitköy psikolog 8,7→9,6; sayfa 9,7→13,5)
EKLER['/umitkoy-psikolog/']['sss'] = EKLER['/umitkoy-psikolog/'].get('sss', []) + [
    ("Ümitköy'den ofisinize gelmek kolay mı?", "Yaşamkent ofisimiz Konutkent, Dumlupınar Bulvarı No:399'dadır; Ümitköy'e kısa bir mesafededir ve binada ücretsiz otopark vardır. Yoğun haftalarda aynı uzmanla online görüşme de yapılabilir."),
    ("Ümitköy'de çocuğum için de randevu alabilir miyim?", "Evet. Çocuk ve ergen görüşmeleri de yapılır; ayrıntılar Ümitköy çocuk psikoloğu sayfamızda. Randevu için 0552 418 79 73'ü arayabilir ya da WhatsApp'tan yazabilirsiniz."),
]
EKLER['/umitkoy-psikolog/']['tarih'] = '2026-12-28'

# 28 Ara: "oyun terapisi ankara" hedef sayfası güçlendirme (GSC 8,0 → 21,6)
EKLER['/oyun-terapisi-ankara/']['html'] += """
<h2>Oyun terapisi hangi yaşlarda yapılır?</h2>
<p>Oyun terapisi en çok 3 ile 12 yaş arasındaki çocuklarla kullanılır. Okul öncesi dönemde çocuk duygularını büyük ölçüde oyun sahneleri, oyuncak figürler ve çizimler üzerinden anlatır; bu yaşta konuşarak yapılan bir görüşme çoğu zaman yetersiz kalır. İlkokul çağında oyuna kurallı oyunlar, hikâye kurma ve duyguları adlandırma çalışmaları eklenir. Ergenliğe yaklaşan çocuklarda ise oyun yerini giderek konuşmaya ve ergenin ilgi alanlarına uygun yöntemlere bırakır; bu yaş grubunda süreç ergen görüşmesi biçiminde planlanır. Hangi yaklaşımın uygun olduğunu ilk görüşmede çocuğun gelişim düzeyine göre birlikte belirleriz.</p>
<h2>İlk görüşmede ebeveynle neler konuşulur?</h2>
<p>Oyun terapisi, çocukla değil ebeveynle yapılan bir ilk görüşmeyle başlar. Bu görüşmede çocuğun gelişim öyküsü, sizi kaygılandıran davranışların ne zamandan beri sürdüğü, evde ve okulda neler gözlemlediğiniz, ailede son dönemde yaşanan değişiklikler (taşınma, kardeş doğumu, ayrılık, kayıp gibi) konuşulur. Çocuğun yanında konuşulması uygun olmayan konular bu görüşmede rahatça ele alınabilir. Görüşmenin sonunda süreç için hedefler, görüşme sıklığı ve ebeveynle düzenli değerlendirme görüşmelerinin nasıl yapılacağı netleşir.</p>
<p>Çocuğunuzu ilk seansa hazırlarken "seni doktora götürüyoruz" yerine "duygular hakkında oyunlar oynayan, çocuklarla konuşan biriyle tanışacağız" gibi basit ve dürüst bir açıklama yeterlidir. Ödül ya da ceza diliyle anlatmamak, çocuğun gelişi bir sorunun cezası gibi algılamasını önler.</p>
<h2>Yaşamkent ofisinde oyun terapisi</h2>
<p>Oyun terapisi görüşmelerimiz Yaşamkent ofisimizde, çocuğun yaşına uygun oyun malzemeleriyle yürütülür. Ofis Konutkent'te, Dumlupınar Bulvarı No:399'dadır; binada ücretsiz otopark bulunur, bu da küçük çocukla gelen aileler için ulaşımı kolaylaştırır. Çayyolu, Ümitköy, Yaşamkent, İncek ve Konutkent'ten gelen aileler için randevular pazar dahil her gün 09:00–22:00 arasında, okul saatleri dışına denk gelecek şekilde planlanabilir.</p>
<p>Oyun terapisinin yüz yüze yapılması önerilir; küçük çocukla online görüşmenin sınırları vardır. Bununla birlikte ebeveyn danışmanlığı görüşmeleri ihtiyaç halinde online da yapılabilir. Süreci nasıl başlatacağınızı öğrenmek için bizi arayabilir ya da WhatsApp'tan yazabilirsiniz; ilk telefon görüşmesinde çocuğunuzun durumunu ayrıntılı anlatmanız gerekmez.</p>
"""
EKLER['/oyun-terapisi-ankara/']['sss'] = EKLER['/oyun-terapisi-ankara/'].get('sss', []) + [
 ("Ankara'da oyun terapisi için nasıl randevu alırım?", "0552 418 79 73'ü arayabilir ya da WhatsApp'tan yazabilirsiniz. İlk adım ebeveynle yapılan bir ön görüşmedir; uygun gün ve saat telefonda birlikte belirlenir."),
 ("Çocuk psikiyatristi misiniz, ilaç yazıyor musunuz?", "Hayır. Psikolojik danışmanlık ve oyun terapisi hizmeti veriyoruz; psikiyatri hizmeti vermiyoruz. Tıbbi değerlendirme ya da ilaç gerekebileceğini düşündüğümüz durumlarda çocuk ve ergen psikiyatristine yönlendiririz."),
 ("Oyun terapisi hangi yaştaki çocuklar için uygundur?", "En çok 3–12 yaş arası çocuklarla kullanılır. Daha büyük çocuklarda ve ergenlerde görüşme, yaşa uygun konuşma temelli yöntemlerle planlanır."),
 ("Oyun terapisi online yapılabilir mi?", "Küçük çocuklarla oyun terapisinin yüz yüze yapılması önerilir. Ebeveyn danışmanlığı görüşmeleri ise gerektiğinde online yapılabilir."),
]
EKLER['/oyun-terapisi-ankara/']['tarih'] = '2026-12-28'

# 28 Ara: "çocuk ve ergen danışmanlığı" (GSC 17,7 → 21,9; eski adres 301 ile bu sayfaya geliyor)
EKLER['/cayyolu-cocuk-psikologu/']['sss'] = EKLER['/cayyolu-cocuk-psikologu/'].get('sss', []) + [
 ("Çayyolu'nda çocuk ve ergen danışmanlığı nasıl başlar?", "Çocuk ve ergen danışmanlığı, ebeveynle yapılan bir ön görüşmeyle başlar; ardından çocuk ya da ergen kendi alanında görülür. Yaşamkent ofisimizde (Konutkent, ücretsiz otopark) her gün 09:00–22:00 arasında randevu verilir; bilgi için 0552 418 79 73'ü arayabilir ya da WhatsApp'tan yazabilirsiniz."),
 ("Çocuk ve ergen danışmanlığında ebeveyn de görüşmelere katılır mı?", "Evet, belirli aralıklarla ebeveyn görüşmeleri yapılır. Çocuğun ya da ergenin güvenini korumak için görüşme içeriği ayrıntılı paylaşılmaz; ancak genel gidişat, evde yapılabilecekler ve güvenlikle ilgili konular ebeveynle konuşulur."),
]
EKLER['/cayyolu-cocuk-psikologu/']['tarih'] = '2026-12-28'
EKLER.setdefault('/konutkent-cocuk-psikologu/', {'html': '', 'tarih': '2026-12-28'})
EKLER['/konutkent-cocuk-psikologu/']['html'] += '\n<p>Küçük yaştaki çocuklarla çalışmada oyunun nasıl kullanıldığını, hangi durumlarda iyi gelebileceğini ve seansların nasıl ilerlediğini <a href="/oyun-terapisi-ankara/">Ankara\'da oyun terapisi</a> rehberimizde ayrıntılı anlattık.</p>\n'
EKLER['/konutkent-cocuk-psikologu/']['tarih'] = '2026-12-28'

# 28 Ara: resmî profiller ve kitap sayfaları kutusu
EKLER.setdefault('/psikolog-rojin-nazik/', {'html': '', 'sss': [], 'tarih': '2026-12-28'})
EKLER['/psikolog-rojin-nazik/']['html'] += '\n<h2>Rojin Nazik\'i takip edin ve kitapları</h2>\n<p>Rojin Nazik\'in paylaşımlarını ve yayınlarını resmî hesaplarından takip edebilirsiniz: <a href="https://www.instagram.com/psikologrojinnazik/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.youtube.com/@psikologrojinnazik" target="_blank" rel="noopener">YouTube</a> · <a href="https://www.tiktok.com/@psikologrojinnazik" target="_blank" rel="noopener">TikTok</a> · <a href="https://www.facebook.com/psikologrojinnzk" target="_blank" rel="noopener">Facebook</a> · <a href="https://www.threads.com/@psikologrojinnazik" target="_blank" rel="noopener">Threads</a> · <a href="https://tr.linkedin.com/in/rojin-nazik-a96137209" target="_blank" rel="noopener">LinkedIn</a>.</p>\n<p>Yazıları: <a href="https://psychologytimes.com.tr/yazar/rojinazik/" target="_blank" rel="noopener">Psychology Times yazar sayfası</a>. Kitapları: <a href="https://www.kitapyurdu.com/yazar/rojin-nazik/239101.html" target="_blank" rel="noopener">Kitapyurdu</a> · <a href="https://www.dr.com.tr/yazar/rojin-nazik/s=10109762" target="_blank" rel="noopener">D&amp;R</a> · <a href="https://www.bkmkitap.com/rojin-nazik" target="_blank" rel="noopener">BKM Kitap</a> · <a href="https://1000kitap.com/yazar/rojin-nazik" target="_blank" rel="noopener">1000Kitap</a> · <a href="https://www.goodreads.com/author/show/27881064.Rojin_Nazik" target="_blank" rel="noopener">Goodreads</a>.</p>\n'
EKLER['/psikolog-rojin-nazik/']['tarih'] = '2026-12-28'


# 28 Aralık: 10 eski sayfa — tıklanabilir meta açıklama + içerikte iç bağlantı (HIZLI ZİRVE, Aşama 3)
ACIKLAMA.update({'/cift-iliski-terapisi/': "Çayyolu ve Yaşamkent'te çift ve ilişki terapisi: iletişim sorunları, güven, kıskançlık, aldatılma sonrası süreç. Yüz yüze veya online randevu: 0552 418 79 73.", '/bosanma-sonrasi-danismanlik/': "Boşanma sonrası danışmanlık: yeni yaşam düzenine uyum, yas, suçluluk, sınır koyma ve yeniden ilişki kurma. Çayyolu'nda yüz yüze veya online görüşme.", '/cocuk-ergen-danismanligi/': "Çocuk ve ergen danışmanlığı: okul uyumu, kaygı, öfke, arkadaşlık ve ergenlik dönemi zorlukları. Çayyolu'nda aile ve ebeveyn görüşmeleriyle birlikte yürütülür.", '/evlilik-oncesi-danismanlik/': "Evlilik öncesi danışmanlık: beklentiler, para yönetimi, aile sınırları ve çatışma çözme becerileri. Çayyolu'nda çift görüşmesi veya online randevu alın.", '/kaygi-sorunlari/': "Kaygı sorunları için destek: yaygın kaygı, panik atak, sosyal kaygı, sürekli endişe ve bedensel belirtiler. Çayyolu'nda yüz yüze veya online görüşme.", '/yetiskinler-icin/': "Yetişkinler için bireysel terapi: kaygı, stres, tükenmişlik, özgüven, ilişki sorunları ve yaşam geçişleri. Çayyolu'nda yüz yüze veya online randevu alın.", '/online-terapi/': "Online terapi ile Çayyolu, Ankara ve Türkiye'nin her yerinden psikolog görüşmesi. Kaygı ve ilişki sorunları için görüntülü seans; randevu: 0552 418 79 73.", '/kisilik-orgutlenmesi-duzeyi-bozuklugun-siddeti/': 'Kişilik örgütlenmesi düzeyi nedir? Sağlıklı, nevrotik ve sınır kişilik örgütlenmesi; bozukluğun şiddeti ve savunma mekanizmaları üzerine rehber.', '/konferanslar/': 'RN Psikoloji uzmanlarının duygu odaklı terapi, aile danışmanlığı ve ebeveynlik üzerine konferans ve seminer kayıtları; güncel etkinlikler ve videolar.', '/onerilenler/': 'Psikoloji, ilişkiler ve ebeveynlik üzerine RN Psikoloji ekibinin önerdiği filmler ve kitaplar; kaygı, bağlanma, yas ve çocuk gelişimi için seçki.'})
for _y, _h in {'/cift-iliski-terapisi/': '<p>Yaşamkent ofisimizde çift görüşmelerinin nasıl ilerlediğini <a href="/cayyolu-cift-terapisi/">Çayyolu çift terapisi</a> sayfamızda anlattık; farklı şehirlerdeyseniz <a href="/online-terapi/">online görüşme</a> de mümkün. Randevu için <a href="/iletisim/">iletişim</a> sayfamızdan bize ulaşabilirsiniz.</p>', '/bosanma-sonrasi-danismanlik/': '<p>Boşanma çocukları da etkilediği için <a href="/cayyolu-aile-terapisi/">Çayyolu aile terapisi</a> görüşmeleri bu dönemde ebeveynlere yol gösterebilir. Yüz yüze ya da <a href="/online-terapi/">online</a> randevu için <a href="/iletisim/">bize ulaşın</a>.</p>', '/cocuk-ergen-danismanligi/': '<p>Küçük yaş grubu için <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> sayfamızda ilk görüşmenin nasıl planlandığını bulabilirsiniz; randevu ve sorularınız için <a href="/iletisim/">iletişim</a> sayfamızı kullanabilirsiniz.</p>', '/evlilik-oncesi-danismanlik/': '<p>Evlilik öncesi görüşmeler çoğu zaman <a href="/cayyolu-cift-terapisi/">çift terapisi</a> çalışmalarıyla aynı becerilere dayanır. Yaşamkent ofisimizde ya da <a href="/online-terapi/">online</a> görüşme için <a href="/iletisim/">iletişim</a> sayfasından randevu alabilirsiniz.</p>', '/kaygi-sorunlari/': '<p>Bireysel görüşmelerin nasıl yürüdüğünü <a href="/yetiskinler-icin/">yetişkin terapisi</a> sayfamızda anlattık; ofise gelmeniz zorsa <a href="/online-terapi/">online görüşme</a> de mümkün. Randevu için <a href="/iletisim/">bize ulaşın</a>.</p>', '/yetiskinler-icin/': '<p>Kaygı ağırlıklı yakınmalar için <a href="/kaygi-sorunlari/">kaygı sorunları</a> sayfamıza göz atabilirsiniz. Ofise gelmeniz zorsa <a href="/online-terapi/">online terapi</a> seçeneği var; randevu için <a href="/iletisim/">iletişim</a> sayfasını kullanabilirsiniz.</p>', '/online-terapi/': '<p>Yüz yüze görüşmeyi tercih ederseniz Yaşamkent ofisimizdeki <a href="/yetiskinler-icin/">yetişkin</a> ve <a href="/cayyolu-cift-terapisi/">çift</a> görüşmelerine de katılabilirsiniz. Ön görüşme için <a href="/iletisim/">iletişim</a> sayfamızdan bize ulaşın.</p>', '/kisilik-orgutlenmesi-duzeyi-bozuklugun-siddeti/': '<p>Kişilik özelliklerinin gündelik ilişkileri ve iş hayatını zorladığını düşünüyorsanız <a href="/yetiskinler-icin/">yetişkinler için bireysel terapi</a> sayfamıza göz atabilirsiniz; randevu için <a href="/iletisim/">iletişim</a> sayfamızı kullanabilirsiniz.</p>', '/konferanslar/': '<p>Ebeveynlik konularında birebir destek için <a href="/cayyolu-aile-terapisi/">Çayyolu aile terapisi</a> sayfamızı inceleyebilir, sorularınız için <a href="/iletisim/">bize ulaşabilirsiniz</a>.</p>', '/onerilenler/': '<p>Okuduğunuz bir kitap ya da izlediğiniz bir film kendi yaşadıklarınızı düşündürdüyse bunu bir uzmanla konuşmak iyi gelebilir: <a href="/yetiskinler-icin/">yetişkinler için bireysel terapi</a> ve <a href="/cocuk-ergen-danismanligi/">çocuk ve ergen danışmanlığı</a> sayfalarımıza göz atabilir, randevu için <a href="/iletisim/">iletişim</a> sayfamızı kullanabilirsiniz.</p>'}.items():
    EKLER.setdefault(_y, {"html": "", "tarih": "2026-12-28"})
    EKLER[_y]["html"] += "\n" + _h
    EKLER[_y]["tarih"] = "2026-12-28"

# ---- 28 Ara 2026 (akşam): son girişler — mevcut sayfalara bölümler ve yeni sayfalara iç bağlantılar
def _ek(yol, html, sss=None):
    EKLER.setdefault(yol, {'html': '', 'tarih': '2026-12-28'})
    EKLER[yol]['html'] += '\n' + html
    if sss: EKLER[yol]['sss'] = EKLER[yol].get('sss', []) + sss
    EKLER[yol]['tarih'] = '2026-12-28'

_ek('/oyun-terapisi-ankara/', """<h2>Çayyolu'nda oyun terapisi: Çayyolu, Ümitköy ve Yaşamkent'teki aileler için</h2>
<p>Çayyolu ve çevresindeki ailelerin büyük kısmı oyun terapisine bir öğretmen geri bildirimi ya da evde uzun süredir çözülemeyen bir zorlanma sonrası başvuruyor: okula giderken her sabah yaşanan ayrılık gözyaşları, yeni kardeşle birlikte artan öfke, taşınma sonrası içe kapanma ya da geceleri yalnız uyuyamama. Yaşamkent'teki ofisimiz Çayyolu, Ümitköy, Konutkent ve İncek'ten gelen aileler için okul çıkışına sığdırılabilecek bir mesafede; bu da haftalık görüşmelerin sürekliliğini kolaylaştırıyor. Binada ücretsiz otopark bulunuyor ve randevular pazar dahil her gün 09:00–22:00 arasında planlanabiliyor.</p>
<p>Ofisimizde çocuklarla oyun terapisi yaklaşımıyla <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> çalışır. Süreç her zaman bir ebeveyn görüşmesiyle başlar: çocuğunuzun gelişim öyküsü, zorlanmanın ne zaman başladığı, evde ve okulda neler gözlemlendiği konuşulur. Ardından çocukla oyun odasında tanışılır; ilk seanslarda amaç bir sorunu "çözmek" değil, çocuğun kendini güvende hissettiği bir ilişki kurmaktır. Belirli aralıklarla yapılan ebeveyn görüşmeleri, oyun odasında fark edilenlerin evde nasıl desteklenebileceğini konuşmak için ayrılır.</p>
<p>Aileler bize sık sık "pedagog mu, çocuk psikoloğu mu?" diye soruyor. RN Psikoloji'de pedagog unvanıyla hizmet vermiyoruz; çocuk ve ergen görüşmelerini psikologlarımız yürütür. Farkı <a href="/cayyolu-pedagog/">Çayyolu'nda pedagog mu, çocuk psikoloğu mu?</a> sayfamızda açıkça anlattık. Oyun terapisi genellikle okul öncesi ve ilkokul çağındaki çocuklar içindir; 12 yaşından büyük gençler için görüşmelerin nasıl yürüdüğünü <a href="/cayyolu-ergen-terapisti/">Çayyolu ergen terapisti</a> sayfamızda bulabilirsiniz. Çocuklarla ilgili tüm hizmetlerimiz için <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> sayfamıza bakabilirsiniz.</p>
<p>Ücretin görüşme türüne ve süresine göre nasıl belirlendiğini <a href="/cayyolu-psikolog-fiyatlari/">Çayyolu psikolog fiyatları</a> sayfamızda anlattık; güncel bilgi ve uygun gün için 0552 418 79 73'ü arayabilir ya da WhatsApp'tan yazabilirsiniz.</p>""",
    [("Çayyolu'nda oyun terapisini kim yürütüyor?", 'Yaşamkent ofisimizde çocuklarla oyun terapisi yaklaşımıyla Psikolog Elif Erdoğan çalışır. Süreç ebeveyn görüşmesiyle başlar.'),
     ('Oyun terapisi için pedagoga mı gitmeliyim?', "RN Psikoloji'de pedagog unvanıyla hizmet vermiyoruz; çocuk ve ergen görüşmelerini psikologlarımız yürütür. Duygu ve davranışla ilgili zorlanmalarda çocuklarla çalışan bir psikolog uygun başlangıçtır.")])

_ek('/cayyolu-cocuk-psikologu/', """<h2>Oyun terapisi seanslarda nasıl işler?</h2>
<p>Küçük çocuklarla yapılan görüşmelerde oyun, çocuğun dilidir. Seanslar oyuncaklar, resim malzemeleri ve hikâyelerin bulunduğu bir odada yapılır; uzman çocuğun oyununu izler, ona eşlik eder ve oyunda tekrar eden temaları fark eder. Ebeveynler her seansa girmez, ama belirli aralıklarla yapılan ebeveyn görüşmeleriyle sürecin içinde kalır. Ayrıntılı anlatım için <a href="/oyun-terapisi-ankara/">oyun terapisi</a> sayfamıza bakabilirsiniz.</p>
<p>Netlik için belirtelim: RN Psikoloji'de pedagog unvanıyla hizmet vermiyoruz; çocuk ve ergen görüşmelerini psikologlarımız yürütür. Pedagog ile çocuk psikoloğu arasındaki farkı <a href="/cayyolu-pedagog/">bu sayfada</a> anlattık. 12–18 yaş arasındaki gençler için <a href="/cayyolu-ergen-terapisti/">Çayyolu ergen terapisti</a> sayfamızı hazırladık.</p>""")

_ek('/cayyolu-cift-terapisi/', """<h2>Tek başına gelmek mümkün mü?</h2>
<p>Evet. Eşlerden biri henüz hazır değilse ya da görüşmeye gelmek istemiyorsa, ilişkiyle ilgili görüşmelere tek başına başlamak mümkündür. Bu görüşmelerde ilişkide sizi zorlayan döngüleri, kendi tepkilerinizi ve eşinizle konuşma biçiminizi ele alırız. Bir kişinin değişmesi bile ilişkideki dengeyi etkileyebilir; bazen eşin görüşmeye katılma isteği de bu süreçte ortaya çıkar. Tek başına başlamak "ilişkiden vazgeçmek" anlamına gelmez; ilişki için ilk adımı atmaktır.</p>
<h2>Online çift terapisi</h2>
<p>Eşlerden birinin şehir dışında çalıştığı, çocuk bakımı nedeniyle birlikte evden çıkmanın zor olduğu ya da yoğun haftalarda çift görüşmeleri online da yapılabilir. Görüntülü görüşmede iki eşin aynı odada ve aynı ekranın karşısında olması önerilir; sessiz bir oda, iyi bir internet bağlantısı ve kulaklık yeterlidir. İlk görüşmenin yüz yüze yapılması çoğu çift için güven ilişkisini kolaylaştırır; sonrasında görüşmeler online ya da dönüşümlü sürdürülebilir. Ayrıntılar için <a href="/online-terapi/">online terapi</a> sayfamıza bakabilirsiniz.</p>
<p>Çift görüşmelerini kurucumuz <a href="/psikolog-rojin-nazik/">Psikolog ve Aile Danışmanı Rojin Nazik</a> ve <a href="/psikolog-elif-erdogan/">Psikolog Elif Erdoğan</a> yürütür. Çocukların da etkilendiği durumlarda <a href="/cayyolu-aile-terapisi/">aile görüşmeleri</a> planlanabilir. Uygun gün için <a href="/iletisim/">iletişim</a> sayfamızdan ya da 0552 418 79 73'ten bize ulaşabilirsiniz.</p>""",
    [('Eşim gelmek istemiyor, tek başıma başlayabilir miyim?', 'Evet. İlişkiyle ilgili görüşmelere tek başınıza başlayabilirsiniz; eşinizin katılımı ileride, hazır olduğunda planlanabilir.')])

_ek('/cayyolu-psikolog-fiyatlari/', """<h2>Çayyolu'nda psikolog ücretleri neden farklı? Fiyatı belirleyen 6 etken</h2>
<p>Çayyolu ve çevresinde farklı merkezlerin ücretlerini karşılaştırırken rakamların neden birbirinden ayrıldığını bilmek, doğru karşılaştırma yapmanızı kolaylaştırır:</p>
<ol>
<li><b>Görüşme türü:</b> Bireysel, çift, aile ve çocuk görüşmeleri farklı hazırlık ve süre gerektirir.</li>
<li><b>Seans süresi:</b> Görüşmenin kaç dakika sürdüğü; çift ve aile görüşmeleri bazen daha uzun planlanır.</li>
<li><b>Ebeveyn görüşmeleri:</b> Çocuk ve ergen çalışmasında çocukla yapılan seansların yanında ebeveyn görüşmeleri de sürecin parçasıdır.</li>
<li><b>Uzmanın deneyimi ve çalışma alanı:</b> Uzmanın hangi alanda ve ne kadar süredir çalıştığı.</li>
<li><b>Görüşme biçimi:</b> Yüz yüze ya da online görüşme.</li>
<li><b>Ofis ve ulaşım kolaylığı:</b> Ofisin konumu, otopark ve randevu saatlerinin esnekliği gibi koşullar.</li>
</ol>
<p>Karşılaştırma yaparken yalnızca rakama değil, görüşmenin süresine, kimin yürüttüğüne ve ebeveyn görüşmelerinin dahil olup olmadığına da bakmanızı öneririz. Çocuklar için <a href="/cayyolu-cocuk-psikologu/">Çayyolu çocuk psikoloğu</a> ve <a href="/oyun-terapisi-ankara/">oyun terapisi</a>, çiftler için <a href="/cayyolu-cift-terapisi/">Çayyolu çift terapisi</a> sayfalarımıza bakabilirsiniz. Güncel ücreti öğrenmek için <a href="/iletisim/">bize ulaşın</a>; telefonda görüşme türünüze göre bilgi veririz.</p>""")

_ek('/eryaman-psikolog/', """<p>Bağlıca'dan gelen danışanlarımız için ayrıca <a href="/baglica-psikolog/">Bağlıca psikolog</a> sayfamızı hazırladık. Etimesgut'tan gelen aileler için ergenlerle görüşmelerin nasıl yürüdüğünü <a href="/cayyolu-ergen-terapisti/">ergen terapisti</a> sayfamızda, küçük çocuklar için oyunun nasıl kullanıldığını <a href="/oyun-terapisi-ankara/">oyun terapisi</a> sayfamızda anlattık. Etimesgut'tan gelmenin zor olduğu haftalarda yetişkin ve çift görüşmeleri online da sürdürülebilir.</p>""")

_ek('/online-terapi/', """<p>Ergenlik çağındaki gençlerle bazı görüşmeler online yürütülebilir; ayrıntılar için <a href="/cayyolu-ergen-terapisti/">Çayyolu ergen terapisti</a> sayfamıza bakabilirsiniz. Online görüşmenin size uygun olup olmadığını konuşmak için 0552 418 79 73'ü arayın ya da <a href="/iletisim/">iletişim</a> sayfamızdan bize yazın; kısa bir ön görüşmeyle birlikte karar verelim.</p>""")

# 31 Ara: /bilkent-psikolog/ güçlendirme — GSC: "bilkent psikolog randevu" (56 gösterim, ~7. sıra, 0 tık), "psikolog fiyatları bilkent", "bilkent psikolojik danışmanlık", "beytepe psikolog" (~11,8)
_ek('/bilkent-psikolog/', """<h2>Bilkent ve Beytepe'den randevu: kısa yol</h2>
<p>Randevu için 0552 418 79 73'ü aramanız ya da WhatsApp'tan "Bilkent'ten yazıyorum" diye kısa bir mesaj bırakmanız yeterli. Telefonu Selda Hanım açar; kimin için görüşme istediğinizi ve ders ya da iş programınıza uyan gün aralığını sorar. Beytepe yerleşkesinden, ODTÜ'den ya da Bilkent'teki sitelerden gelenler aynı Konutkent ofisinde görüşür; binada ücretsiz otopark vardır. Sınav haftalarında ya da dönem arasında görüşmelere online devam edilebilir. Aramanız sizi randevuya bağlamaz; yalnızca bilgi almak için de arayabilirsiniz.</p>""", [
  ["Bilkent'ten psikolog randevusu nasıl alınır?", "0552 418 79 73'ü arayabilir ya da WhatsApp'tan yazabilirsiniz. Telefonu Selda Hanım açar; görüşme türünü ve size uyan gün aralığını konuşup randevuyu birlikte planlarsınız. Aramak sizi randevuya bağlamaz."],
  ["Bilkent'ten başvuranlar için psikolog ücretleri nasıl öğrenilir?", "Ücret; görüşmenin türüne (bireysel, çift, çocuk ya da ergen), yüz yüze ya da online olmasına göre değişir. Güncel ücreti telefonda ya da WhatsApp'tan sorabilirsiniz; ücreti belirleyen etkenleri fiyat sayfamızda anlattık."],
  ["Psikolojik danışmanlık ile terapi arasında fark var mı?", "Günlük kullanımda iki ifade çoğu zaman aynı anlamda kullanılır. Görüşmelerimizde kaygı, stres, ilişki ve uyum gibi konularda yapılandırılmış, düzenli görüşmeler yürütülür; ilaç tedavisi gerekebilecek durumlarda psikiyatri değerlendirmesi önerilir."],
])
ACIKLAMA['/bilkent-psikolog/'] = "Bilkent ve Beytepe'den öğrenci, akademisyen ve yetişkinler için Konutkent'te yüz yüze ya da online görüşme; ücretsiz otopark. Randevu: 0552 418 79 73."

# Bilkent sayfasına bağlam içi bağlantılar (31 Ara)
_ek('/online-terapi/', """<p>Yerleşkeye ya da ofise uzak oturanlar için online görüşme sık tercih ediliyor: Bilkent ve Beytepe'de okuyan öğrenciler sınav haftalarında görüşmelerine çoğu zaman online devam ediyor; yüz yüze seçenek için <a href="/bilkent-psikolog/">Bilkent ve Beytepe psikolog</a> sayfamıza bakabilirsiniz. Eryaman ve Etimesgut'tan başvuranların bir kısmı ise ilk görüşmeyi ofiste yapıp sonrasında online ya da dönüşümlü devam ediyor; bu düzeni <a href="/eryaman-psikolog/">Eryaman ve Etimesgut psikolog</a> sayfamızda anlattık.</p>""")
_ek('/kaygi-sorunlari/', """<p>Üniversite yıllarında kaygı çoğu zaman sınav ve gelecek belirsizliğiyle birlikte artar; Bilkent ve Beytepe'den gelen öğrencilerin sık getirdiği konuları <a href="/bilkent-psikolog/">Bilkent'teki öğrenciler için hazırladığımız sayfada</a> anlattık.</p>""")
_ek('/yetiskinler-icin/', """<p>Akademisyenler ve araştırmacılar için iş yükü, yayın baskısı ve tükenmişlik üzerine görüşmeleri <a href="/bilkent-psikolog/">Bilkent psikolog</a> sayfamızda ayrıca ele aldık.</p>""")
_ek('/ortak-yazili-sinav-kaygisi/', """<p>Üniversiteye geçince sınav kaygısı kimi zaman yeni bir biçim alır. Bilkent ve Beytepe'de okuyan gençler için yüz yüze ve online görüşme seçeneklerini <a href="/bilkent-psikolog/">bu sayfada</a> bulabilirsiniz.</p>""")

# 31 Ara: /eryaman-psikolog/ güçlendirme — GSC: "eryaman psikolog" 290 gösterim ~10,3; tavsiye 61, çocuk 31, pedagog 13, oyun terapisi 9, "etimesgut psikolog" ~16
_ek('/eryaman-psikolog/', """<h2>Eryaman'dan başvuranlar için pratik düzen</h2>
<p>Ofisimiz Eryaman'da değil, Konutkent'te; bu yüzden Eryaman, Etimesgut ve Elvankent'ten başvuranlarla çoğu zaman esnek bir düzen kuruyoruz. İlk görüşme isteyenler için ofiste yüz yüze yapılır; sonrasında görüşmeler online ya da dönüşümlü sürebilir. Çocuk başvurularında ilk görüşme ebeveynle yapılır ve çocuğun yaşına göre yüz yüze görüşmeler planlanır. Akşam ve hafta sonu saatleri de randevuyla açıktır. Size uyan düzeni ilk telefonda birlikte belirleriz; WhatsApp'tan "Eryaman'dan yazıyorum" demeniz yeterli.</p>""", [
  ["Eryaman'da psikolog tavsiyesi ararken nelere bakmalıyım?", "Uzmanın eğitimi ve çalıştığı alanlar, görüşmelerin yüz yüze mi online mı yapılabildiği, ilk görüşmenin nasıl ilerlediği ve ücretin nasıl belirlendiği konusunda net bilgi alıp alamadığınıza bakmanızı öneririz. Kısa bir telefon görüşmesi bu soruları cevaplamak için yeterlidir; aramanız sizi randevuya bağlamaz."],
  ["Eryaman'dan çocuğum için pedagog ya da oyun terapisi arıyorum, nasıl ilerliyor?", "RN Psikoloji'de pedagog unvanıyla hizmet verilmez; çocuk ve ergen görüşmelerini psikologlarımız yürütür. İlk görüşme ebeveynle yapılır; küçük yaştaki çocuklarda oyun temelli görüşmeler planlanabilir. Ayrıntılar için oyun terapisi ve çocuk psikoloğu sayfalarımıza bakabilirsiniz."],
  ["Etimesgut ve Elvankent'ten de görüşme yapılıyor mu?", "Evet. Etimesgut ve Elvankent'ten başvuranlar Konutkent'teki ofisimizde yüz yüze ya da online görüşebilir; binada ücretsiz otopark vardır. Size uygun düzeni telefonda birlikte planlayabiliriz."],
])
ACIKLAMA['/eryaman-psikolog/'] = "Eryaman, Etimesgut ve Elvankent'ten online görüşme ya da Konutkent ofisinde yüz yüze; ücretsiz otopark, akşam saatleri. Randevu: 0552 418 79 73."

# Eryaman sayfasına bağlam içi bağlantılar (31 Ara)
_ek('/oyun-terapisi-ankara/', """<p>Eryaman ve Etimesgut'tan başvuran aileler için ilk görüşmenin ve sonraki düzenin nasıl planlandığını <a href="/eryaman-psikolog/">Eryaman psikolog</a> sayfamızda anlattık.</p>""")
_ek('/cocuk-ergen-danismanligi/', """<p>Batı Ankara'nın daha uzak semtlerinden, örneğin Eryaman'dan gelen aileler için ebeveyn ön görüşmesi ve dönüşümlü düzen seçeneklerini <a href="/eryaman-psikolog/">bu sayfada</a> bulabilirsiniz.</p>""")

# 31 Ara: semt sayfaları — GSC 4–20. sıra; bağlam içi bağlantılar + eksik niyet SSS (title'lara dokunulmadı)
_ek('/yasamkent-psikolog/', "", [
  ["Yaşamkent'te psikiyatrist mi, psikolog mu aramalıyım?", "Psikiyatrist tıp doktorudur; tanı koyar ve gerektiğinde ilaç tedavisi düzenler. Psikolog ise ilaç yazmaz; görüşmeler yoluyla kaygı, stres, ilişki ve aile konularında destek verir. RN Psikoloji'de psikologlar görüşür; ilaç gerekebilecek durumlarda psikiyatri değerlendirmesi öneririz. Hangisinin size uygun olduğunu kısa bir telefon görüşmesinde birlikte düşünebiliriz."],
])
ACIKLAMA['/umitkoy-psikolog/'] = "Ümitköy'e komşu Konutkent'te, ücretsiz otoparklı ofiste yetişkin, çift, çocuk ve ergen görüşmeleri; her gün 09–22. Randevu: 0552 418 79 73."
_ek('/bireysel-danismanlik/', """<p>Bireysel görüşmeler için batı Ankara'dan sık başvuru alıyoruz: <a href="/umitkoy-psikolog/">Ümitköy</a>, <a href="/konutkent-psikolog/">Konutkent</a> ve <a href="/incek-psikolog/">İncek</a> sayfalarımızda o semtlerden gelenlerin sık getirdiği konuları ve ofise ulaşımı anlattık. Genel bilgi için <a href="/">Çayyolu psikolog</a> sayfamıza da göz atabilirsiniz.</p>""")
_ek('/oyun-terapisi-ankara/', """<p>Ümitköy ve Yaşamkent'teki aileler oyun temelli görüşmeler için çoğunlukla ofisimize yüz yüze geliyor; o semtlere özel bilgileri <a href="/umitkoy-psikolog/">Ümitköy psikolog</a> ve <a href="/yasamkent-psikolog/">Yaşamkent psikolog</a> sayfalarımızda bulabilirsiniz.</p>""")
_ek('/kaygi-sorunlari/', """<p>Ümitköy'den başvuranlar kaygı görüşmelerine çoğu zaman iş çıkışı akşam saatlerinde geliyor; <a href="/umitkoy-psikolog/">Ümitköy'den gelenler için hazırladığımız sayfada</a> randevu düzenini anlattık.</p>""")
_ek('/yetiskinler-icin/', """<p>Ofisimizin bulunduğu semtte yaşayanlar için ayrıntılar <a href="/yasamkent-psikolog/">Yaşamkent'te psikolog</a> sayfamızda.</p>""")
_ek('/cocuk-ergen-danismanligi/', """<p>İncek'teki aileler için çocuk ve ergen görüşmelerinin nasıl planlandığını <a href="/incek-psikolog/">İncek psikolog</a> sayfamızda, tüm hizmetlerimizi ise <a href="/">psikolog Çayyolu</a> ana sayfamızda bulabilirsiniz.</p>""")
