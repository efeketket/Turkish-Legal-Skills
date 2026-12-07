Turkish-Legal-Skills — Aşama 7 0.9.2 Metodoloji Kapanış İnceleme Raporu

İnceleme tarihi: 07.12.2026
İncelenen sürüm: turkish-kvkk 0.9.2
İnceleme kapsamı: Aşama 7 metodolojisi, devir yönergesi, çıktı şablonu, sentetik süre örnekleri, regresyon testleri ve arşiv bağlantıları.

Genel karar: Aşama 7 metodoloji kapanışı kabul edilmiştir.

1. Karar özeti

0.9.1 raporunda açık bırakılan iki temel metodoloji konusu 0.9.2 sürümünde yeterli biçimde ele alınmıştır:

1. İlk ulaşma/tebliğ tarihi ile hukuken geçerli başvuru tarihi ayrılmıştır.
2. Hafta sonu ve resmî tatil günlerine rastlayan sürelerde hesaplanan takvim tarihi ile uygulanabilir hukuki tarih birbirinden ayrılmıştır.

Kaynak doğrulaması ve sentetik örnekler de önceki sürüme göre tamamlanmıştır.

Aşama 7’nin metodoloji tasarımı kapanış için yeterlidir. Bununla birlikte, belirli bir başvuruda tatil uzamasının uygulanıp uygulanmayacağına ilişkin hukukçu kararı, metodoloji kapanışından bağımsız olarak açık kalabilir.

2. Süre başlangıcı ve geçerli başvuru tarihi

Sonuç: Karşılandı

Dayanak: stage-7-notices-requests-contracts.md — “İlk ulaşma ve geçerli başvuru”; “Cevap ve şikâyet süreleri”. K-215, K-216, E-201, E-203, E-205.

Yeni metodoloji doğru biçimde üç olayı ayırıyor:

* İlk ulaşma veya yazılı başvurunun tebliği,
* Hukuken geçerli başvuru tarihi,
* Usul eksikliği nedeniyle yalnızca koşullu takipte kullanılan ilk tarih.

Özellikle şu yaklaşım yerinde:

* İlk başvuru usulüne uygunsa ilk ulaşma ve geçerli başvuru tarihleri aynı kabul ediliyor.
* Kanal, zorunlu unsur veya temsil sorunu varsa geçerli başvuru tarihi kendiliğinden belirlenmiyor.
* Sonradan giderme veya yeniden başvuru hâlinde tarih, gerekçe ve kanıt birlikte kaydediliyor.
* Usul bildiriminin teslimi, tek başına m. 13 cevabı veya m. 14 süresinin başlangıcı sayılmıyor.

Başvuru 9 örneği bu ayrımı iyi gösteriyor. 27.04.2026 tarihli imzasız ilk başvuru (K-215) ile 28.04.2026 tarihli yeni ve imzalı başvuru (K-216) ayrı tutulmuş; geçerli kabul edilen ikinci tarih üzerinden cevap ve şikâyet hesapları yapılmış.

test_procedurally_incomplete_receipt_only_sets_conditional_tracking ve test_renewed_application_uses_new_receipt_for_30_and_60_day_calculations testleri de bu ayrımı doğrudan kontrol ediyor.

Karar: Bu konuda ek düzeltme gerekmiyor.

3. Hafta sonu ve resmî tatil uygulaması

Sonuç: Karşılandı — metodoloji düzeyinde

Dayanak: Metodoloji — “Cevap ve şikâyet süreleri”; H-202, H-204, E-114, E-204, S-1.

Bu başlıkta önceki rapordaki yaklaşımımı şu şekilde netleştiriyorum:

KVKK m. 13 ve m. 14 süreleri için uygulanabilirliği ayrıca doğrulanmamış bir uzama kuralını sistemin otomatik uygulamaması doğrudur. Ancak bu, her durumda uzama olmayacağı yönünde kesin bir hukuki sonuç da değildir.

İYUK m. 8, kendi kapsamındaki idari yargılama süreleri için tatil günlerini ve son günün tatile rastlaması hâlindeki uzamayı düzenler. HMK m. 93 de medeni usul sürelerine ilişkindir. Bu hükümler, KVKK m. 13 başvurusu veya m. 14 Kurul şikâyeti için kapsam değerlendirmesi yapılmadan doğrudan uygulanamaz.

TBK m. 93’teki tatil gününe rastlayan ifa zamanı kuralı da ayrıca değerlendirilmelidir. Hükmün borcun ifasına ilişkin niteliği nedeniyle, KVKK’daki kamusal başvuru ve şikâyet sürelerine otomatik aktarılması güvenli değildir. Bu hükmün somut süreye uygulanması veya kıyasen dikkate alınması için ayrıca gerekçe gerekir.

Bu nedenle 0.9.2’deki koşullu takip yaklaşımını metodoloji kapanışı için yeterli buluyorum.

3.1. Üç sürenin ayrı değerlendirilmesi

Süre	Metodolojide uygulanması gereken yaklaşım	0.9.2 değerlendirmesi
m. 13 — 30 günlük cevap süresinin son günü	Hukuken geçerli başvuru tarihinden itibaren takvim hesabını yap. Tatil gününe rastlayan hesaplanan tarihi göster. Uzama uygulanabilirliği belirlenmemişse hukuken geçerli son günü kesinleştirme.	Uygun. Başvuru 9 ve 10 örneklerinde uygulanabilir tarih belirlenmemiş.
m. 14 — şikâyet yolunun açıldığı tarih	Cevap yokluğu veya geç cevapta, m. 13 cevap süresinin hukuken geçerli sona erme tarihini esas al. Şikâyet yolunun açılışı bu tarihin sonrasına bağlanmalı. m. 13 son günü tatil nedeniyle değişebiliyorsa açılış tarihi de koşullu kalmalı.	Uygun; ancak koşullu +31 tarihi kesin açılış tarihi gibi sunulmamalı.
m. 14 — şikâyet için son gün	Cevap yokluğu/geç cevapta geçerli başvuru tarihinden itibaren 60 gün; süresinde cevapta öğrenme tarihinden itibaren 30 gün hesaplanmalı. Bu son günün tatil etkisi, m. 13 ve açılış tarihinden bağımsız değerlendirilmelidir.	Uygun. Hesaplanan tarih korunuyor; uygulanabilir tarih hukukçu kararı gelene kadar belirlenmiyor.

3.2. Örneklerin değerlendirilmesi

Başvuru 4 — K-207

* Geçerli başvuru: 01.10.2026
* m. 13 takvim hesabı: 31.10.2026 Cumartesi
* m. 14 takvim hesabındaki aday açılış: 01.11.2026
* m. 14 60 günlük takvim sonu: 30.11.2026

31 Ekim’in tatil olması nedeniyle m. 13 son gününün uzayıp uzamadığı belirlenmemiştir. Bu nedenle 1 Kasım, kesin şikâyet açılış tarihi değil, uzama uygulanmadığı varsayımındaki takvim hesabıdır. m. 13 son günü hukuken sonraki bir tarihe taşınırsa m. 14 açılışı da yeniden hesaplanmalıdır.

Başvuru 6 — K-209, K-210

* Geçerli başvuru: 03.11.2026
* Öğrenme tarihi: 13.11.2026
* m. 14 30 günlük takvim hesabı: 13.12.2026 Pazar

Burada m. 13 cevap süresi değil, m. 14’te öğrenme tarihinden başlayan şikâyet süresi tatil gününe rastlamaktadır. Bu nedenle m. 13’teki cevap süresinden bağımsız bir uygulanabilirlik kararı gerekir. E-204 altında bu tarihin kesinleştirilmemesi doğrudur.

Başvuru 9 — K-215, K-216

* İlk ulaşma: 27.04.2026
* Geçerli yeni başvuru: 28.04.2026
* m. 13 takvim hesabı: 28.05.2026
* m. 14 takvim hesabındaki aday açılış: 29.05.2026
* m. 14 60 günlük takvim sonu: 27.06.2026

28 Mayıs Kurban Bayramı tatiline rastlamaktadır. Bu nedenle 29 Mayıs, uzama uygulanmadığı varsayımındaki takvim hesabıdır; kesin açılış tarihi olarak kullanılmamalıdır. m. 13 son günü uzatılırsa m. 14 açılış tarihi de buna bağlı olarak değişir. 60 günlük son gün ise ayrıca değerlendirilmelidir.

Başvuru 10 — K-217, K-218, S-1

* Geçerli başvuru: 28.09.2026
* m. 13 takvim hesabı: 28.10.2026, yarım gün
* m. 14 öğrenme tarihi: 29.09.2026
* m. 14 30 günlük takvim hesabı: 29.10.2026, Cumhuriyet Bayramı
* S-1 sentetik karar girdisindeki varsayımsal m. 14 son günü: 30.10.2026

Bu örnek, m. 13 son günü ile m. 14 son gününün birbirinden bağımsız değerlendirilmesi gerektiğini gösteriyor. S-1 yalnızca sentetik test girdisidir. Gerçek bir hukuki karar veya diğer başvurulara uygulanabilecek genel uzama kuralı olarak kullanılamaz.

3.3. Koşullu takip için nihai ölçüt

Metodoloji kapanışı bakımından aşağıdaki dört koşul yeterlidir:

1. Kanuni takvim hesabı korunur; tatil günleri gün sayımından çıkarılmaz.
2. Hesaplanan tarih, uygulanabilir hukuki tarih gibi gösterilmez.
3. m. 13 cevap son günü, m. 14 açılış ve m. 14 son günü ayrı değerlendirilir. Birindeki olası uzama diğer tarihlere etkisi incelenmeden otomatik aktarılmaz.
4. Hukukçu kararı bulunmadığında uygulanabilir tarih Belirlenmedi veya ilgili açılış için Koşullu olarak kalır. Sistem kesin süre aşımı, kesin şikâyet başlangıcı veya hak kaybı sonucu üretmez.

0.9.2 bu yaklaşımın esasını karşılıyor. İleride gerçek dosya çıktılarında koşullu tarihin yanına açıkça “uzama uygulanmadığı varsayımındaki takvim hesabı” açıklamasının eklenmesini öneriyorum. Bu, mevcut metodoloji kapanışını engelleyen bir eksiklik değil, çıktı açıklığını artıran bir iyileştirmedir.

4. Kaynak doğrulaması

Sonuç: Karşılandı

Dayanak: H-106, H-203, E-115; sentetik kaynak kaydı.

Kurumun Mart 2026 tarihli “Doğru Bilinen Yanlışlar – II” PDF nüshası ve ilgili soru bölümleri H-106 ve H-203 altında kaydedilmiştir. E-115’in kapatılması, önceki rapordaki kaynak doğrulama açığını gideriyor.

H-106’nın açık rıza dışındaki işleme şartları, genel aydınlatma, alıcı bilgisi ve başvuru usulüne ilişkin soru bölümleriyle ilişkilendirilmesi de yerinde.

Bu kaynak, Kanun, Tebliğ ve Kurul kararlarının yerine geçen bir mevzuat kaynağı olarak değil, Kurumun açıklayıcı rehberi olarak kullanılmalıdır. Metodolojinin birincil hukuki dayanakları ayrı tutması doğru.

Karar: E-115’in yeniden açılmasına gerek yok.

5. Regresyon testleri ve doğrulama

Sonuç: Karşılandı — test kapsamı bakımından

Dayanak: tests/test_stage_7_examples.py; tests/stage-7/README.md.

Yeni testler önceki rapordaki açıkları doğrudan hedefliyor:

* test_procedurally_incomplete_receipt_only_sets_conditional_tracking
* test_renewed_application_uses_new_receipt_for_30_and_60_day_calculations
* test_calendar_end_dates_flag_weekends_full_holidays_and_half_days
* test_holiday_adjustment_requires_a_separate_scoped_counsel_record
* test_complaint_periods_follow_decision_2019_9

Özellikle tatil testinin E-204 açık kaydını kapatmaması ve S-1 kararını yalnız Başvuru 10 ile sınırlaması doğru. Testler, takvim aritmetiğini ve koşullu kayıt ayrımını denetliyor; uygulanabilir uzama kuralının hukukî doğruluğunu kendiliğinden kanıtlamıyor.

tests/stage-7/README.md, yerel doğrulama sonuçlarını şu şekilde bildiriyor:

* Beceri doğrulaması: 1/1
* Aşama 7 regresyonları: 21/21
* Depo geneli: 112/112
* Skill Creator quick_validate.py: başarılı
* Yerel bağlantı kontrolü: 128 bağlantı

Bu incelemede test komutlarını bağımsız olarak çalıştırmadım. Dolayısıyla bu sayılar depo README’sinde bildirilen yerel sonuçlardır; benim tarafımdan yeniden üretilmiş test sonucu değildir.

6. Arşiv bağlantısı

Sonuç: Düzeltme gerekli — metodoloji kapanışına engel değil

Dayanak: docs/küb-docs/asama-7-0.9.2-inceleme-promptu.md; tests/stage-7/README.md; GitHub main dalındaki arşiv dizini.

0.9.1 raporunun gerçek konumu:

docs/küb-docs/history/asama7-revizyon2.md

Ancak 0.9.2 inceleme promptu ve tests/stage-7/README.md bağlantıları docs/küb-docs/asama7-revizyon2.md yolunu işaret ediyor. Bu yol depoda bulunmuyor.

Bağlantılar şu hedefe yöneltilmelidir:

history/asama7-revizyon2.md

Bu, arşiv izlenebilirliği bakımından düzeltilmesi gereken bir dokümantasyon hatasıdır. Aşama 7’nin hukuki metodoloji yeterliliğini etkilemediği için metodoloji kapanışını bloke etmemelidir.

7. Nihai karar

İnceleme alanı	Sonuç
İlk ulaşma ve geçerli başvuru tarihi ayrımı	Karşılandı
Usul eksikliğinde koşullu takip	Karşılandı
m. 13 cevap süresinin tatil etkisi	Metodoloji yeterli; somut uygulanabilir tarih hukukçu kararına bağlı
m. 14 şikâyet açılışının tatil etkisi	Metodoloji yeterli; m. 13 son gününe bağlı olarak koşullu
m. 14 şikâyet son gününün tatil etkisi	Metodoloji yeterli; bağımsız hukukçu değerlendirmesine bağlı
H-106 ve H-203 kaynak doğrulaması	Karşılandı
E-115	Kapatılabilir
Regresyon testlerinin tasarımı	Karşılandı
Testlerin yerel çalıştırma beyanı	README’de bildirildi; bağımsız tekrar yapılmadı
Arşiv bağlantısı	Düzeltme gerekli — metodoloji dışı

Kapanış kararı

Aşama 7 0.9.2 metodolojisi kapanış için kabul edilmiştir.

E-114 ve E-204 kayıtları, belirli sürelerin somut olayda tatil nedeniyle uzayıp uzamadığına ilişkin hukukçu kararları için açık kalabilir. Bunların açık olması artık metodoloji tasarımının eksik olduğu anlamına gelmez. Metodoloji, belirsizliği doğru biçimde kaydetmekte ve otomatik hukuki sonuç üretmemektedir.

Kapanışın kapsamı:

* Aşama 7 metodoloji tasarımı ve sentetik doğrulama kapanmıştır.
* Gerçek dosyada önceki aşamaların izin verdiği kapsamda devir, olgusal hazırlık ve kanıt talebi üretilebilir.
* Gerçek dosyada esaslı değerlendirme taslağı üretimine izin verilmemiştir.
* Her somut başvurunun geçerli tarihi, cevap süresi ve şikâyet süreleri kendi kanıtları ve uygulanabilir hukukçu değerlendirmesiyle belirlenmelidir.
* S-1 sentetik karar girdisi gerçek dosyalara taşınamaz.
* Arşiv bağlantısı düzeltilmelidir.
* İleride gerçek dosyada esaslı taslak üretimine geçilmesi için yeni sürüm ve ayrı belgelenmiş hukukçu onayı gerekir.

Sonuç: 0.9.2 ile Aşama 7 metodoloji kapanışı kabul edilmiştir. Bu karar, gerçek dosyada esaslı hukuki değerlendirme yetkisi vermez.
