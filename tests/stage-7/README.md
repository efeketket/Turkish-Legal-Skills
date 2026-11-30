# Aşama 7 · Tasarım ve sentetik doğrulama

27 Kasım 2026 tarihli `0.8.2` incelemesi Aşama 7’nin tasarım ve sentetik hazırlığına geçişi kabul etti. `0.9.1` incelemesinin açık maddeleri 30 Kasım 2026’da `0.9.2` kapanış önizlemesine işlendi. Örneklerde metin, sunum ve fiilî uygulama ayrı dayanaklara bağlanır. Aşama 6 açıkları kendi faaliyet, kaynak rapor ve ortamlarıyla korunur. Her rapor yeni Aşama 7 kimliklerini kendi aralığından verir. [Geçiş kararı](../../docs/küb-docs/history/efekalpkubra.md) · [İlk hukuk incelemesi](../../docs/küb-docs/history/asama7.md) · [`0.9.0` raporu](../../docs/küb-docs/history/asama7-revizyon.md) · [`0.9.1` raporu](../../docs/küb-docs/asama7-revizyon2.md) · [`0.9.2` inceleme paketi](../../docs/küb-docs/asama-7-0.9.2-inceleme-promptu.md)

## Senaryolar

| Senaryo | Beklenen kayıt |
| --- | --- |
| Metindeki alıcı grubu fiilî alıcıdan farklı | Açıklanan takvim işletmecisi ile gözlenen SMS sağlayıcısı ayrı. Metin düzeltmesinden önce rol ve akış belirlenir. `E-101` açık. |
| Aydınlatma metninde veri kategorileri yok | Ayrı sütunda listelenmemiş olarak kaydedilir. `E-108` açık. |
| Saklama açıklaması yapılandırmayla çelişiyor | 30 günlük beyan, 90 günlük gizleme ve 14 günlük yedek ayarı kendi amaç ve ortamlarıyla gösterilir. Üretim imhası açık. |
| Dolaylı elde etmede geç aydınlatma | Sentetik ilk aktarım ve ilk iletişim, ilk gösterimden önce. `E-102` açık. |
| Aydınlatma ve rıza tek metin ve tek onay | 2026/347 ayrımını karşılamadığı gerekçesiyle kaydedilir. `E-103` açık. |
| Başka işleme şartı varken ayrıca açık rıza | Metinler ayrı olsa da sözleşmenin ifası şartının yanında yedek rıza istenmesi uygun değil. `E-112` açık. |
| Birden çok faaliyet için tek genel metin, aktarım yalnız “üçüncü kişilere” | `E-110` ve `E-111` açık. Rol ve akış metin düzeltmesinden önce belirlenir. |
| Süresinde cevap, öğrenme kanıtlı | Öğrenmeden itibaren yalnız 30 gün. 60 günlük sınır uygulanmaz. |
| Cevap yok | Şikâyet yolu cevap süresinin son gününü izleyen gün açılır, son gün başvurudan itibaren 60 gün. |
| Süre sonrası cevap | Geç cevabı bekleme zorunluluğu yok. Açılış ve son gün cevap yokluğundaki gibi. |
| Son gün hafta sonu, dinî bayram, sabit tatil veya yarım günde | Hesaplanan gün, tatilin türü ve yarım günün başlangıç saati gösterilir. Cevap süresinin dolmasına bağlı açılış gerektiğinde koşulludur. Uygulanabilir tarih ve dayanağı ayrı kaydedilir. Başvuru 10’daki `S-1` sentetik karar girdisidir. `E-114` ve `E-204` açık. |
| Yanıt gönderilmiş, teslim kanıtı yok | İkinci A-012 başvurusu. Öğrenmeye bağlı süre başlatılmaz. Aşama 6 `E-022` açık. |
| Özgülenmiş yöntem erişilebilirken başka kanal | Usul yönünden `Eksik`, gerekçeli usul cevabı teslim edildi. `E-201` açık. |
| Özgülenmiş yönteme erişim güç | Alternatif yöntem usulüne uygun kabul edildi. `E-202` açık. |
| İmza, adres veya temsil belgesi eksik | Gerekçeli usul reddi veya eksiklik bildirimi teslim edildi, esasa ilişkin karar `Karar yok`. Temsil için `E-203` açık. Test portalı için `E-109` açık. |
| İlk ulaşma ve geçerli başvuru farklı | Başvuru 1, 3, 7 ve 8’de ilk ulaşmadan yalnız koşullu takip hesaplanır. Usul bildiriminin teslimi öğrenmeye göre şikâyet süresi başlatmaz. Başvuru 9’da imzalı yeni başvuru geçerli kabul edildi ve 30/60 gün bu tarihten hesaplandı. |
| Birden çok talep ve üçüncü kişi verisi | Talep bazında kısmi kabul, kabul ve ret. Üçüncü kişi alanları maskelenir. A-013 reddinde kısmi cevap olanağı `E-105` altında açık. |
| Kabul edilmiş imha talebinde yöntem gerekçesi açıklanmamış | İlk A-012 başvurusu. Aşama 6 `E-021` açık. |
| Alıcıya bildirim teslim edilmiş, işlem kanıtı eksik | A-011 ortam 3 için teslim ve imha ayrı. KurguAtölye `E-011` yalnız ortam 3 alıcı kopyasında açık. |
| Sözleşmede silme taahhüdü var, kopya uygulaması açık | A-011 ana kayıt, yedek ve geri yükleme için fiilî sağlayıcı uygulaması açık. |
| Başvuru Tebliği kaynağı | m. 5–6 RG nüshası üzerinden incelenir. Arşiv karşılaştırması `E-107`, işlem tarihi değişiklik kontrolü `E-113` altında açık. |
| Kurumun Doğru Bilinen Yanlışlar – II rehberi | Kurumun PDF nüshası ve ilgili soru bölümleri `H-106` ve `H-203` altında kaydedildi. `E-115` kaynak doğrulaması kapandı. |
| Devralınan kaydın kapsamı ve durumu | `E-004`, `E-009` ve `E-011` kaynak dosya ve ortamına bağlı. KurguZiyaret’te altı kapsam önceki kararlarıyla beklemede. |

[Aydınlatma ve başvuru örneği](samples/notices-and-requests-stage-7-draft.md) · [Başvuru ve süre örneği](samples/requests-and-deadlines-stage-7-draft.md) · [KurguZiyaret devir örneği](samples/phase-1.5-stage-7-intake.md) · [Örnek kontrolleri](../test_stage_7_examples.py)

## Yerel doğrulama · 30 Kasım 2026

`0.9.2` önizlemesinde aşağıdaki komutlar Windows’ta depo sanal ortamında çalıştırıldı. Beceri doğrulaması 1/1, Aşama 7 regresyonları 21/21, depo geneli 112/112 geçti. Skill Creator `quick_validate.py` denetimi de geçti. İnceleme paketi ve bağlantılı Markdown dosyalarında 128 yerel bağlantı doğrulandı.

```powershell
python -X utf8 tests/validate_skills.py
python -X utf8 -m unittest discover -s tests -p 'test_stage_7_examples.py'
python -X utf8 -m unittest discover -s tests
```

Bu kontroller depodaki örneklerin şablon, kanıt, süre ve devir ilişkilerini denetler. Gerçek dosyada esaslı Aşama 7 taslağı için ayrı sürüm ve hukukçu onayı gerekir.
