# Aşama 7 · Tasarım ve sentetik doğrulama

27 Kasım 2026 tarihli `0.8.2` incelemesi Aşama 7’nin tasarım ve sentetik hazırlığına geçişi kabul etti. 30 Kasım 2026 tarihli hukuk incelemesinin zorunlu düzeltmeleri `0.9.0` önizlemesine işlendi. Örneklerde metin, sunum ve fiilî uygulama ayrı dayanaklara bağlanır. Aşama 6 açıkları kendi faaliyet, kaynak rapor ve ortamlarıyla korunur. Her rapor yeni Aşama 7 kimliklerini kendi aralığından verir. [Geçiş kararı](../../docs/küb-docs/history/efekalpkubra.md) · [İlk hukuk incelemesi](../../docs/küb-docs/asama7.md) · [Revizyon inceleme paketi](../../docs/küb-docs/asama-7-revizyon-inceleme-promptu.md)

## Senaryolar

| Senaryo | Beklenen kayıt |
| --- | --- |
| Metindeki alıcı grubu fiilî alıcıdan farklı | Açıklanan takvim işletmecisi ile gözlenen SMS sağlayıcısı ayrı. Metin düzeltmesinden önce rol ve akış belirlenir. `E-101` açık. |
| Aydınlatma metninde veri kategorileri yok | Ayrı sütunda listelenmemiş olarak kaydedilir. `E-108` açık. |
| Saklama açıklaması yapılandırmayla çelişiyor | 30 günlük beyan, 90 günlük gizleme ve 14 günlük yedek ayarı kendi amaç ve ortamlarıyla gösterilir. Üretim imhası açık. |
| Dolaylı elde etmede geç aydınlatma | Sentetik ilk aktarım ve ilk iletişim, ilk gösterimden önce. `E-102` açık. |
| Aydınlatma ve rıza tek metin ve tek onay | 2026/347 ayrımını karşılamadığı gerekçesiyle kaydedilir. `E-103` açık. |
| Süresinde cevap, öğrenme kanıtlı | Öğrenmeden itibaren yalnız 30 gün. 60 günlük sınır uygulanmaz. |
| Cevap yok | 30 günlük cevap süresinin dolmasıyla şikâyet yolu açılır, sınır başvurudan itibaren 60 gün. |
| Süre sonrası cevap | Geç cevabı bekleme zorunluluğu yok, sınır başvurudan itibaren 60 gün. |
| Yanıt gönderilmiş, teslim kanıtı yok | İkinci A-012 başvurusu. Öğrenmeye bağlı süre başlatılmaz. Aşama 6 `E-022` açık. |
| Kayıtlı olmayan e-posta, niteliği belirsiz uygulama, doğrulanamayan temsil | `Karar yok` ve koşullu süreler. `E-201`, `E-202`, `E-203` açık. Test portalı için `E-109` açık. |
| Birden çok talep ve üçüncü kişi verisi | Talep bazında kısmi kabul, kabul ve ret. Üçüncü kişi alanları maskelenir. A-013 reddinde kısmi cevap olanağı `E-105` altında açık. |
| Kabul edilmiş imha talebinde yöntem gerekçesi açıklanmamış | İlk A-012 başvurusu. Aşama 6 `E-021` açık. |
| Alıcıya bildirim teslim edilmiş, işlem kanıtı eksik | A-011 ortam 3 için teslim ve imha ayrı. KurguAtölye `E-011` yalnız ortam 3 alıcı kopyasında açık. |
| Sözleşmede silme taahhüdü var, kopya uygulaması açık | A-011 ana kayıt, yedek ve geri yükleme için fiilî sağlayıcı uygulaması açık. |
| Başvuru Tebliği kaynağı | RG nüshasına erişim ve okunan hükümler kaydedildi. Arşiv kopyasıyla madde bazında karşılaştırma `E-107` altında açık. |
| Devralınan kaydın kapsamı ve durumu | `E-004`, `E-009` ve `E-011` kaynak dosya ve ortamına bağlı. KurguZiyaret’te altı kapsam önceki kararlarıyla beklemede. |

[Aydınlatma ve başvuru örneği](samples/notices-and-requests-stage-7-draft.md) · [Başvuru ve süre örneği](samples/requests-and-deadlines-stage-7-draft.md) · [KurguZiyaret devir örneği](samples/phase-1.5-stage-7-intake.md) · [Örnek kontrolleri](../test_stage_7_examples.py)

```powershell
python -X utf8 tests/validate_skills.py
python -X utf8 -m unittest discover -s tests -p 'test_stage_7_examples.py'
python -X utf8 -m unittest discover -s tests
```

Bu kontroller depodaki örneklerin şablon, kanıt, süre ve devir ilişkilerini denetler. Gerçek dosyada esaslı Aşama 7 taslağı için ayrı sürüm ve hukukçu onayı gerekir.
