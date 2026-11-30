# turkish-kvkk skill incelemesi · 30.11.2026

- İncelenen sürüm: `turkish-kvkk` 0.9.0 (commit `67b9c5c`)
- Kapsam: `SKILL.md`, `references/` (13 dosya), `assets/` (7 şablon), `tests/`, CI
- Bakış açısı: hukukçu ve yazılım geliştirici
- Test durumu: `validate_skills.py` temiz, `unittest` 104/104 geçti

Bulgular sonraki düzeltme çalışmasında izlenebilmesi için kimliklendirilmiştir (`Y-…` yazılım, `H-…` hukuk, `U-…` ürün). Satır numaraları bu commit'e göredir.

## Özet

Metodoloji sağlam ve temkinli, hukuki çekirdeğin büyük kısmı doğru. Ancak skill'e geliştirme süreci, test verisi ve zayıf kaynak linkleri karışmış. Birkaç önemli KVKK konusu hiç ele alınmıyor. Testler yalnızca elle yazılmış örnek raporları kontrol ediyor. Modelin gerçek çıktısını sınayan bir değerlendirme yok.

## Korunması gereken güçlü yanlar

- **Faaliyet bazlı inceleme birimi.** Roller şirkete değil faaliyete göre belirleniyor. Aynı taraf farklı faaliyetlerde farklı rolde olabiliyor.
- **Kanıt disiplini.** İşletme beyanı, sözleşme, kaynak kod, test gözlemi, üretim yapılandırması ve üretimde fiilî çalışma birbirinden ayrılıyor.
- **7499 sayılı Kanun değişiklikleri doğru işlenmiş.** Yeni m. 6/3 bentleri, m. 9 sıralaması (yeterlilik → uygun güvence → arızi aktarım), m. 9/7 kamu istisnası, standart sözleşmede 5 iş günü bildirim, Geçici Madde 3.
- **Süreler doğru.** İmha Yönetmeliği'nde periyodik imha en fazla 6 ay, politika yükümlülüğü yoksa 3 ay. Talep 30 günde sonuçlanıyor, imha kayıtları en az 3 yıl saklanıyor. İhlalde Kurul'a bildirim 72 saat (2019/10).
- **İnce hukuki ayrımlar.** Müşterek veri sorumluluğunun KVKK'da tanımlı olmadığı, GDPR'ın yalnızca karşılaştırma kaynağı olduğu ve m. 12/2'deki birlikte sorumluluğun ayrı bir kavram olduğu vurgulanıyor. 2021/1304 kararı bağlamıyla okunuyor.
- **Güvenlik kuralları.** Salt okunur çalışma, maskelenmiş veri, secret'lara dokunmama ve incelenen içerikteki talimatları komut değil veri sayma kuralı.

## Yazılım bulguları

### Y-01 · Test verisi skill'e sızmış · Kritik

[stage-7-intake.md:15](../skills/turkish-kvkk/references/stage-7-intake.md#L15) ve [:17](../skills/turkish-kvkk/references/stage-7-intake.md#L17) satırlarında örnek senaryolara ait kayıtlar var: "KurguArşiv `E-004`", "KurguAtölye `E-011`", "KurguZiyaret defteri", "11.11.2026 bildirimi". Gerçek dosyada model var olmayan kayıtlara atıf yapabilir ya da bu kuralları uygulamaya çalışabilir.

**Düzeltme:** Senaryoya özgü metni `tests/stage-7/` altına taşı. Kuralı genel biçimde yeniden yaz. Validator'a `Kurgu` gibi fixture adlarını `skills/` altında yasaklayan bir kontrol ekle.

### Y-02 · Geliştirme geçmişi çalışma talimatlarının içinde · Yüksek

Örnekler:

- [stage-3-legal-roles.md:7-17](../skills/turkish-kvkk/references/stage-3-legal-roles.md#L7-L17): "Güncel inceleme sürümü: 0.4.0 · Yayımlanmamış", "Canlı Codex CLI doğrulaması … açıktır". SKILL.md ise 0.9.0 diyor.
- [stage-2-processing-activities.md:164](../skills/turkish-kvkk/references/stage-2-processing-activities.md#L164): "Phase 1.5 · Hukuk ekibi düzeltmelerinin uygulanması", "Düzeltme 5" gibi başlıklar.
- [stage-4-processing-conditions.md:3](../skills/turkish-kvkk/references/stage-4-processing-conditions.md#L3), [stage-5-intake.md:3](../skills/turkish-kvkk/references/stage-5-intake.md#L3), [stage-6-intake.md:3](../skills/turkish-kvkk/references/stage-6-intake.md#L3), [stage-7-intake.md:3](../skills/turkish-kvkk/references/stage-7-intake.md#L3) ve [SKILL.md:40](../skills/turkish-kvkk/SKILL.md#L40): `0.5.0`–`0.8.2` sürümleri ve "26/27/30 Kasım kapanış kararı" atıfları.

Model bu bilgileri kullanamaz, yalnızca "hangi sürüme göre davranıyorum?" karışıklığı çıkar.

**Düzeltme:** Onay geçmişini `CHANGELOG.md` veya `docs/` altına taşı. Skill'de yalnızca güncel bir yetki tablosu kalsın: her aşama için gerçek dosyada ne yapılabilir, sentetik incelemede ne yapılabilir, hangi çıktı hukukçu kararı gerektirir.

### Y-03 · Bozuk Markdown tabloları ve şişmiş biçim · Yüksek

[stage-3-legal-roles.md](../skills/turkish-kvkk/references/stage-3-legal-roles.md) dosyasında tablo satırları arasında boş satır var, bu yüzden Markdown bunları tablo olarak görmüyor:

- 439–459 (SaaS örnek değerlendirme tablosu)
- 685–687 (Rol matrisi sütunları)
- 697–699 (Karar alma yetkileri sütunları)
- 731–733 (Sözleşme–fiilî uygulama sütunları)

Dosya büyük olasılıkla Word'den çevrilmiş. Her madde arasında boş satır olduğu için 987 satıra şişmiş ve en büyük bağlam maliyeti bu dosyada.

**Düzeltme:** Boş satırları temizle, tabloları onar. Validator'a Markdown tablo bütünlüğü kontrolü ekle: başlık satırı ile ayraç satırı arasında boş satır olmamalı.

### Y-04 · Devir kuralları dört yerde tekrar yazılmış ve kaymış · Yüksek

Aşama 4, 5, 6 ve 7'nin devir dosyaları aynı üç koşullu `Devredilebilir / Bekletilir / Uygulanmaz` kuralını kendi kelimeleriyle yeniden anlatıyor. Aşama 6 ise başka hiçbir yerde tanımlanmamış `Sınırlı devredilebilir` ve `Kısıtlı` etiketlerini kullanıyor ([stage-6-intake.md:17](../skills/turkish-kvkk/references/stage-6-intake.md#L17), [:24](../skills/turkish-kvkk/references/stage-6-intake.md#L24)).

**Düzeltme:** Ortak kuralı ve etiket sözlüğünü tek bir `references/handoff-rules.md` dosyasında topla. Aşama dosyalarında yalnızca aşamaya özgü ek koşulları bırak. Bütün durum etiketlerini tek yerde tanımla (bkz. H-05).

### Y-05 · Gerçek dosya / sentetik inceleme modu belirsiz · Yüksek

Aşama 6 ve 7'de davranış "gerçek dosya" ile "sentetik metodoloji incelemesi" arasında değişiyor, ama bu modu belirleyen açık bir girdi ya da kural yok. [stage-7-outputs.md:3](../skills/turkish-kvkk/assets/stage-7-outputs.md#L3) her raporun başına sabit olarak `Rapor niteliği: Sentetik metodoloji taslağı` yazıyor, gerçek dosyada da.

**Düzeltme:** Her şablonun başına bir `İnceleme modu: Gerçek dosya | Sentetik metodoloji incelemesi` alanı ekle. SKILL.md'ye kural koy: kullanıcı açıkça sentetik inceleme istemedikçe varsayılan mod gerçek dosyadır.

### Y-06 · Kimlikler raporlar arasında çakışıyor · Orta

[stage-7-intake.md:11](../skills/turkish-kvkk/references/stage-7-intake.md#L11) aynı `A-010`, `K-011` veya `E-011` numarasının farklı raporlarda farklı kayıtları gösterebileceğini kabul ediyor ve bunu talimatla telafi etmeye çalışıyor.

**Düzeltme:** Kimliklere rapor veya aşama öneki ver (örneğin `S2/K-011`, ya da rapor kimliği + yerel numara). Devralınan kayıtlarda kaynak raporu kimliğin parçası yap.

### Y-07 · Test kapsamı · Orta

- Aşama 4–7 için `validate_stage_1/2/3.py` benzeri yapı doğrulayıcıları yok. Yalnızca `test_stage_N_examples.py` örnek dosyaları kontrol ediyor.
- Hiçbir test skill'i gerçekten çalıştırıp çıktısını ölçmüyor.

**Düzeltme:** Davranış değerlendirmesi ekle:

- Tetiklenme: hangi istekte skill devreye giriyor, hangisinde girmiyor (Türkçe ve İngilizce, KVKK ve GDPR karışık istekler).
- Aşamada durma: "yalnızca Aşama 1" denince model Aşama 1'de duruyor mu?
- Uydurma kontrolü: model var olmayan `A/K/E/H` kimliği, Kurul kararı numarası veya link üretiyor mu?
- Kesin hüküm kontrolü: model "KVKK'ya aykırıdır" gibi nihai görüş veriyor mu?
- Mod: gerçek dosyada esaslı değerlendirme taslağı açılıyor mu?

Aşama 4–7 şablonları için yapı doğrulayıcılarını Aşama 1–3 düzeninde yaz.

### Y-08 · Okunabilirlik · Düşük

Talimatlar aşırı yoğun ve soyut ("Yalnız `E-…` açılması incelemenin yapıldığını veya yeterli olduğunu göstermez"). Model çoğunu takip edebiliyor, ama hukuk ekibinin incelemesi ve bakım zorlaşıyor. Uzun paragraflar adım listelerine ve kısa örneklere bölünebilir.

## Hukuk bulguları

### H-01 · Kapsam eksikleri · Yüksek

Skill'de hiç ele alınmayan ya da yalnızca dolaylı geçen konular:

- **m. 28 istisnaları.** İşlemenin kapsam dışı mı (m. 28/1) yoksa kısmi istisnaya mı (m. 28/2) girdiği hiçbir aşamada sorulmuyor. Aşama 1–2'de bir tarama adımı olmalı.
- **VERBİS (m. 16).** Sicil kayıt yükümlülüğü ve Kurul'un istisna kararları ayrı bir kontrol olarak yok. Yalnızca saklama-imha politikası bağlamında dolaylı geçiyor ([stage-6-retention-security.md:67](../skills/turkish-kvkk/references/stage-6-retention-security.md#L67)). İrtibat kişisi ve yurt dışında yerleşik veri sorumlusunun temsilcisi de yok.
- **Çerezler ve çevrimiçi izleme.** Kurum'un Çerez Uygulamaları Rehberi. SaaS ve web incelemesinde kritik.
- **Ticari elektronik ileti ve İYS (6563 sayılı Kanun).** Pazarlama faaliyetlerinde açık rıza ile kesişiyor.
- **Kamera kaydı, çalışan izleme, çocukların verileri.** Sık karşılaşılan ve Kurul kararı yoğun alanlar.
- **m. 18 yaptırımları.** Nihai görüş üretmemek doğru, ama bulguları önceliklendirmek için risk dayanağı gerekli.

### H-02 · Kaynak kalitesi · Yüksek

Kaynak linklerinin dağılımı:

| Alan adı | Link sayısı | Değerlendirme |
| --- | --- | --- |
| kvkk.gov.tr | 34 | Resmî |
| ceyhansolsahil.gov.tr | 21 | Kanun metni için kopya PDF. Resmî kaynak değil |
| resmigazete.gov.tr | 6 | Resmî |
| static.adiyaman.edu.tr | 2 | Başvuru Tebliği için üniversite kopyası |
| cdn.tbmm.gov.tr | 2 | Kabul metni, ikincil |
| aile.gov.tr | 1 | Kanunun kendisi için ([stage-3-legal-roles.md:971](../skills/turkish-kvkk/references/stage-3-legal-roles.md#L971)) |
| kisiselveri.saglik.gov.tr | 1 | 2018/10 kararı için bakanlık kopyası ([stage-4-processing-conditions.md:129](../skills/turkish-kvkk/references/stage-4-processing-conditions.md#L129)). Aşama 6 aynı kararı kvkk.gov.tr'den veriyor |

Skill'in kendisi "ikincil kopyayı resmî nüshayla madde bazında karşılaştır" diyor ([stage-7-notices-requests-contracts.md:187](../skills/turkish-kvkk/references/stage-7-notices-requests-contracts.md#L187)), ama kendi kaynakları bu kurala uymuyor.

**Düzeltme:** Kanun için mevzuat.gov.tr konsolide metni ve Resmî Gazete, Tebliğ ve Yönetmelikler için Resmî Gazete ve mevzuat.gov.tr, Kurul kararları için kvkk.gov.tr kullan. Validator'a izinli alan adı listesi ekle.

### H-03 · Şikâyet süresi tablosu tartışmalı bir yorumu kesin kural gibi sunuyor · Yüksek

[stage-7-notices-requests-contracts.md:171-177](../skills/turkish-kvkk/references/stage-7-notices-requests-contracts.md#L171-L177):

- `Süresinde cevap` satırı "Başvuru tarihinden itibaren ayrıca 60 günlük üst sınır uygulanmaz" diyor. Bu, m. 14/1'deki "her hâlde başvuru tarihinden itibaren altmış gün" ifadesinden ayrılan, Kurul kararına dayanan bir yorum. Karar numarası (2019/9) bu incelemede bağımsız olarak doğrulanamadı.
- `Süre sonrası cevap` satırında geç cevabın öğrenilmesinden itibaren yeni bir 30 günlük sürenin başlayıp başlamadığı tartışmaya açık, tablo kesin bir cevap veriyor.
- Sürenin son gününün resmî tatile denk gelmesi ele alınmamış.

**Düzeltme:** Yorumu bir `H-…` kaynağına bağla, kararın numarasını ve metnini resmî kaynaktan doğrula. Lafzi okumayı alternatif olarak göster. Tartışmalı satırları `Hukukçu değerlendirmesi gerekli` ile işaretle.

### H-04 · Aydınlatma metni unsurları · Orta

[stage-7-notices-requests-contracts.md:148](../skills/turkish-kvkk/references/stage-7-notices-requests-contracts.md#L148) "m. 10 kapsamında … işlenen kişisel verileri ve kategorilerini" kontrol etmeyi istiyor ve şablonda bunun için ayrı bir sütun var. Bu unsur m. 10/1'de sayılmıyor. Ayrı bir dayanakla gösterilmezse model bunu yanlışlıkla "m. 10 eksikliği" olarak işaretleyebilir.

**Düzeltme:** m. 10/1'in asgari unsurlarını, Tebliğ'den gelen unsurları ve iyi uygulama önerilerini ayrı sütunlarda ve kendi dayanaklarıyla göster.

### H-05 · Aynı kavram için farklı etiket setleri · Orta

- Özel nitelikli veri sınıflandırması: Aşama 2 `Doğrulandı / İhtimal / Gösterge yok / Değerlendirilemedi` ([stage-2-processing-activities.md:254](../skills/turkish-kvkk/references/stage-2-processing-activities.md#L254)). Aşama 4 `Şüphe var — doğrulanmadı / Doğrulandı / Özel nitelikli veri olmadığı değerlendirildi` ([stage-4-processing-conditions.md:95-97](../skills/turkish-kvkk/references/stage-4-processing-conditions.md#L95-L97)).
- Kanıt durumu: Aşama 1 ve 7 `Doğrulanamadı` diyor, Aşama 4'teki m. 6/4 önlemleri `Doğrulanmadı — ek kanıt gerekli` diyor.

**Düzeltme:** Ortak etiket sözlüğü (Y-04 ile birlikte) ve aşamalar arası eşleme tablosu.

### H-06 · Doğrulanamayan kaynaklar · Orta

Bu incelemede bağımsız olarak teyit edilemedi, yayın öncesinde resmî kaynaktan canlı olarak kontrol edilmeli:

- Kurul'un 18.02.2026 tarihli ve 2026/347 sayılı İlke Kararı (aydınlatma ve açık rıza metinlerinin ayrı düzenlenmesi)
- Kurum duyurusu `kvkk.gov.tr/Icerik/9024` (cevabın bildirim usulü)
- Kurul'un 2019/9 sayılı kararı (şikâyet süresi, H-03)

## Ürün bulguları

### U-01 · Uygulanabilir çıktı yok · Orta

Skill bilerek hep hazırlık ve kanıt talebinde duruyor. "KVKK işini halletmek" hedefi için kullanıcıya verilecek bir şey yok: aksiyon listesi, öncelik sırası, aydınlatma metni taslağı ya da VERBİS kontrol listesi. Bu sınırın bilinçli bir hukuki tercih olarak mı kalacağına, yoksa hukukçu onayına bağlı taslak üretiminin mi açılacağına karar verilmeli.

### U-02 · Çıktı ağırlığı · Orta

Aşama 7'de tek bir rapor için 15 tablo var. Küçük bir işletme için bu çok ağır, hukukçu için de okunması zor. Her raporun başına kısa bir yönetici özeti eklenebilir: ana bulgular, kritik açıklar, bir sonraki adım.

### U-03 · Hızlı kontrol yolu yok · Orta

"Aydınlatma metnimi kontrol et" gibi basit bir istek, Aşama 2–3 devir kararları olmadan Aşama 7'ye geçemiyor. Önceki aşamalar olmadan, sınırları açıkça yazılmış bir "hızlı kontrol" modu düşünülebilir.

## Düzeltme planı

Önerilen sıra: önce hızlı ve riskli olanlar, sonra yapısal yeniden düzenleme, en son kapsam genişletme.

**1. Hızlı düzeltmeler**

- [ ] Y-01 · Fixture sızıntısını temizle, validator kontrolü ekle
- [ ] Y-03 · Aşama 3 tablolarını onar, boş satırları temizle, tablo kontrolü ekle
- [ ] H-02 · Kaynak linklerini resmî kaynaklara çevir, alan adı listesi ekle
- [ ] Y-02 · Sürüm ve onay geçmişini CHANGELOG'a taşı

**2. Yapısal düzenleme**

- [ ] Y-04 + H-05 · `handoff-rules.md` ve ortak etiket sözlüğü
- [ ] Y-05 · İnceleme modu alanı ve varsayılan kural
- [ ] Y-06 · Kimlik ad alanı
- [ ] H-03, H-04 · Tartışmalı yorumları dayanaklarıyla yeniden yaz (hukukçu onayı gerekir)

**3. Kapsam ve test**

- [ ] H-01 · m. 28, VERBİS, çerez, İYS, kamera/çalışan/çocuk, m. 18 (hukukçu metni gerekir)
- [ ] H-06 · Kaynakları canlı doğrula
- [ ] Y-07 · Aşama 4–7 yapı doğrulayıcıları ve davranış değerlendirmesi
- [ ] U-01–U-03 · Ürün kararları
- [ ] Y-08 · Okunabilirlik
