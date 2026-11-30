import re
import unittest
from datetime import date, datetime, timedelta
from pathlib import Path

import validate_stage_1 as stage_1
import validate_stage_2 as stage_2
import validate_stage_3 as stage_3


TESTS = Path(__file__).parent
SAMPLES = TESTS / "stage-7/samples"
TEMPLATE = stage_1.SKILL / "assets/stage-7-outputs.md"
METHOD = stage_1.SKILL / "references/stage-7-notices-requests-contracts.md"
REPORT_DATE = date(2026, 11, 30)
DATE = re.compile(r"\b\d{2}\.\d{2}\.\d{4}\b")
HANDOFF = "Devir ve hazırlık"
INHERITED = "Devralınan kayıtlar"
NOTICE = "Aydınlatma içeriği"
TIMING = "Aydınlatma kanalı, zamanı ve ispatı"
REQUESTS = "İlgili kişi başvuruları"
ANSWERS = "Başvuru kararı, yanıt ve teslim"
RETENTION = "Saklama ve imha açıklamalarının karşılaştırılması"
RECIPIENTS = "Üçüncü kişi bildirimi ve işlem takibi"
CONTRACTS = "Sağlayıcı sözleşmesi ve fiilî uygulama"
GAPS = "Açık kayıtlar ve sonraki aşamaya devir"
DEADLINES = "Cevap ve şikâyet süreleri"
SOURCES = "Hukuki kaynak kaydı"
COUNSEL = "Hukukçu karar kaydı"
DECISIONS = ("Kabul", "Kısmi kabul", "Ret", "Kısmi ret", "Karar yok")
PROCEDURE = ("Usulüne uygun", "Eksik", "Doğrulanamadı")
DECISION = "Esasa ilişkin karar, tarih ve iç gerekçe"
CHANNEL = "Kanal, özgülenmiş yöntem ve Tebliğ m. 5/1 dayanağı"
ELEMENTS = "Zorunlu unsurlar ve ekler · m. 5/2–3"
FIRST_RECEIPT = "İlk ulaşma veya tebliğ"
VALID_APPLICATION = "Hukuken geçerli başvuru tarihi ve dayanağı"
RESPONSE_LAST = "m. 13 cevap son günü · takvim hesabı"
COMPLAINT_OPEN = "m. 14 şikâyet açılışı · takvim hesabı"
COMPLAINT_LAST = "m. 14 şikâyet son günü · takvim hesabı"
CONDITIONAL = "İlk tarihe göre koşullu takip"
APPLICABLE = "Tatilden etkilenen uygulanabilir tarihler ve hukukçu kararı"
DAY_NAMES = {5: "Cumartesi", 6: "Pazar"}
HOLIDAY_FIXTURES = {
    date(2026, 5, 27): "Çarşamba, Kurban Bayramı",
    date(2026, 5, 28): "Perşembe, Kurban Bayramı",
    date(2026, 10, 28): "Çarşamba, yarım gün tatil 13.00’ten itibaren",
    date(2026, 10, 29): "Perşembe, Cumhuriyet Bayramı",
    date(2027, 1, 1): "Cuma, yılbaşı tatili",
}


def dates(value):
    return [datetime.strptime(item, "%d.%m.%Y").date() for item in DATE.findall(value)]


class StageSevenExamples(unittest.TestCase):
    def setUp(self):
        self.template = TEMPLATE.read_text(encoding="utf-8")
        self.sample = (SAMPLES / "notices-and-requests-stage-7-draft.md").read_text(encoding="utf-8")
        self.requests = (SAMPLES / "requests-and-deadlines-stage-7-draft.md").read_text(encoding="utf-8")

    def table(self, sample, section):
        header, *rows = stage_3.upstream_table(sample, section)
        expected, *_ = stage_3.upstream_table(self.template, section)
        self.assertEqual(header, expected)
        return [dict(zip(header, row, strict=True)) for row in rows]

    def test_limited_role_decisions_and_missing_target_do_not_expand_restricted_scope(self):
        sample = (SAMPLES / "phase-1.5-stage-7-intake.md").read_text(encoding="utf-8")
        second = (TESTS / "stage-2/samples/manual-and-incomplete-stage-2.md").read_text(encoding="utf-8")
        third = (TESTS / "stage-3/samples/phase-1.5-to-stage-3.md").read_text(encoding="utf-8")
        self.assertFalse(any(row["Hedef inceleme"] == "Aşama 7"
                             for row in stage_3.named_upstream_rows(second, stage_2.HANDOFF)))
        decisions = {
            (row["Faaliyet"], row["Faaliyet kapsamı"]): row
            for row in stage_3.named_upstream_rows(third, stage_3.HANDOFF)
            if row["Hedef aşama"] == "Aşama 7"
        }
        handoff = self.table(sample, HANDOFF)
        inherited = self.table(sample, INHERITED)
        scopes = [tuple(row["Faaliyet, operasyon, ortam ve taraf"].split(" · ", 2)[:2]) for row in handoff]
        self.assertCountEqual(scopes, decisions)
        for scope, row in zip(scopes, handoff, strict=True):
            upstream = decisions[scope]
            self.assertEqual(row["Aşama 2 hedef kararı"], "Aşama 7 kararı bulunmuyor")
            self.assertEqual(row["Aşama 3 esaslı devir kararı"],
                             f"{upstream['Geçiş durumu']} / {upstream['Esaslı değerlendirmeye devir']}")
            self.assertEqual(row["Aşama 7 devir durumu"], "Bekletilir")
            role_records, = [item for item in inherited if item["Devir no."] == row["Devir no."]
                             and item["Kaynak rapor, dosya yolu, tarih ve sürüm"].startswith("Aşama 3")]
            self.assertEqual(stage_3.ids(role_records["Kaynak kimlikleri"]),
                             stage_3.ids(upstream["Kanıt"] + " " + upstream["Açık kayıt"]))
        for section in (NOTICE, TIMING, REQUESTS, ANSWERS, RETENTION, RECIPIENTS, CONTRACTS):
            self.assertEqual(stage_3.upstream_rows(sample, section), [])

    def test_notice_keeps_actual_recipient_indirect_timing_and_consent_evidence(self):
        notice, = [row for row in self.table(self.sample, NOTICE) if row["Devir no."] == "4"]
        timeline, = [row for row in self.table(self.sample, TIMING) if row["Devir no."] == "4"]
        self.assertIn("Takvim işletmecisi", notice["Alıcı grubu ve aktarım amacı"])
        finding = notice["Fiilî karşılaştırma, kaynak ve açık kayıt"]
        self.assertIn("SMS sağlayıcısı", finding)
        self.assertEqual(stage_3.ids(finding, "E"), {"E-101"})
        self.assertTrue(timeline["Elde etme kaynağı ve zamanı"].startswith("Dolaylı"))
        self.assertIn("İlk aktarım 13.11", timeline["Yeni amaç, ilk iletişim veya ilk aktarım"])
        self.assertIn("İlk iletişim 13.11", timeline["Yeni amaç, ilk iletişim veya ilk aktarım"])
        self.assertIn("İlk gösterim 14.11", timeline["Kanal, sunulan sürüm ve zaman"])
        self.assertIn("tek onay", timeline["Aydınlatma ve açık rıza olayları"])
        status = timeline["Kanıt kapsamı, durum ve açık kayıt"]
        self.assertEqual(stage_3.ids(status, "E"), {"E-102", "E-103"})
        self.assertIn("H-105", stage_3.ids(status, "H"))

    def test_retention_notice_and_configuration_keep_their_own_evidence_limits(self):
        record, = self.table(self.sample, RETENTION)
        self.assertIn("30 gün", record["Metindeki beyan ve sürüm"])
        self.assertIn("90 gün gizleme", record["Aşama 6 politika veya yapılandırma kaydı"])
        self.assertIn("14 gün ayarı", record["Aşama 6 politika veya yapılandırma kaydı"])
        self.assertNotRegex(record["Fiilî olgu, ortam ve kopya"], r"\b(?:30|90|14) gün\b")
        self.assertIn("üretim imhası açık", record["Karşılaştırma, kanıt sınırı ve açık kayıt"])

    def test_request_outcome_method_reason_and_delivery_keep_separate_evidence(self):
        requests = self.table(self.sample, REQUESTS)
        answer_rows = self.table(self.sample, ANSWERS)
        self.assertCountEqual(
            [(row["Başvuru no."], row["Hak ve talep kapsamı"]) for row in answer_rows],
            [(row["Başvuru no."], row["Hak ve talep kapsamı"]) for row in requests],
        )
        answers = {row["Başvuru no."]: row for row in answer_rows}
        omitted_reason = answers["2"]
        pending_delivery = answers["3"]
        unexplained_rejection = answers["4"]
        self.assertTrue(omitted_reason[DECISION].startswith("Kabul"))
        self.assertIn("yöntem gerekçesi açıklanmamış", omitted_reason["İmha yöntemi ve açıklanan gerekçesi"])
        self.assertIn("gerekçe", pending_delivery["Yanıt içeriği ve gönderim"].lower())
        self.assertIn("Teslim ve öğrenme kanıtı açık", pending_delivery["Teslim veya öğrenme"])
        self.assertTrue(unexplained_rejection[DECISION].startswith("Ret"))
        self.assertIn("ret gerekçesi yok", unexplained_rejection["İlgili kişiye açıklanan karar gerekçesi"])
        for number, gap in (("2", "E-021"), ("3", "E-022"), ("4", "E-105")):
            self.assertEqual(stage_3.ids(answers[number]["Kanıt kapsamı, durum ve açık kayıt"], "E"), {gap})

    def test_recipient_delivery_and_contract_do_not_close_recipient_operation(self):
        notification, = self.table(self.sample, RECIPIENTS)
        contract, = self.table(self.sample, CONTRACTS)
        self.assertEqual(notification["Devir no."], contract["Devir no."])
        self.assertEqual(stage_3.ids(notification["Bildirimin kapsamı, gönderim ve teslim"], "K"), {"K-014"})
        self.assertIn("fiilî işlem bilinmiyor", notification["Alıcı işlemi ve doğrulama"])
        self.assertIn("yedek ve geri yüklenen", contract["Sözleşme sürümü, hüküm ve kapsam"])
        self.assertIn("gözlenmedi", contract["Fiilî uygulama ve kanıt sınırı"])
        self.assertEqual(stage_3.ids(notification["Takip ve açık kayıt"], "E"), {"E-011"})
        self.assertEqual(stage_3.ids(contract["Fark, istenecek kanıt ve açık kayıt"], "E"), {"E-011"})

    def test_inherited_gaps_stay_with_the_original_report_and_environment(self):
        inherited = self.table(self.sample, INHERITED)
        gaps = self.table(self.sample, GAPS)
        scenarios = (
            ("1", "KurguArşiv Aşama 6", "backup-stage-6-draft.md", {"E-004", "E-009"}),
            ("2", "KurguAtölye Aşama 6", "disposal-method-stage-6-draft.md", {"E-011"}),
            ("3", "Kanıt sınırları Aşama 6", "evidence-limits-stage-6-draft.md", {"E-021", "E-022"}),
            ("5", "KurguArşiv Aşama 6", "backup-stage-6-draft.md", {"E-006"}),
        )
        for number, label, filename, expected in scenarios:
            with self.subTest(report=label):
                upstream = (TESTS / "stage-6/samples" / filename).read_text(encoding="utf-8")
                record, = [row for row in inherited if row["Devir no."] == number]
                source = record["Kaynak rapor, dosya yolu, tarih ve sürüm"]
                self.assertIn(label, source)
                self.assertIn("27.11.2026", source)
                self.assertIn("Rapor sürümü belirtilmedi", source)
                self.assertLessEqual(expected, stage_3.ids(upstream, "E"))
                self.assertLessEqual(expected, stage_3.ids(record["Kaynak kimlikleri"], "E"))
                scope_gap, = [row for row in gaps if row["Devir no."] == number
                              and label in row["Açık kayıt ve kaynak"]]
                self.assertEqual(stage_3.ids(scope_gap["Açık kayıt ve kaynak"], "E"), expected)
        provider, = [row for row in self.table(self.sample, HANDOFF) if row["Devir no."] == "5"]
        self.assertEqual(provider["Aşama 7 devir durumu"], "Bekletilir")
        recipient, = [row for row in inherited if row["Devir no."] == "2"]
        self.assertIn("yalnız ortam 3 alıcı kopyasının", recipient["Devralınan durum, kanıt sınırı ve etkisi"])
        self.assertIn("E-011’e dahil değildir", recipient["Devralınan durum, kanıt sınırı ve etkisi"])

    def test_notice_lists_data_categories_and_flags_combined_consent(self):
        notice = {row["Devir no."]: row for row in self.table(self.sample, NOTICE)}["4"]
        categories = notice["İşlenen kişisel veriler ve kategorileri"]
        self.assertIn("listelenmemiş", categories)
        self.assertEqual(stage_3.ids(categories, "E"), {"E-108"})
        timeline = {row["Devir no."]: row for row in self.table(self.sample, TIMING)}["4"]
        separation = timeline["2026/347 metin ve beyan ayrımı"]
        self.assertIn("karşılamıyor", separation)
        self.assertIn("H-105", stage_3.ids(separation, "H"))
        method = METHOD.read_text(encoding="utf-8")
        for rule in ("ayrı beyan", "okunduğuna ilişkin geri bildirimi açık rıza olarak kaydetme"):
            self.assertIn(rule, method)

    def test_consent_is_not_requested_as_a_backup_to_another_processing_condition(self):
        method = METHOD.read_text(encoding="utf-8")
        self.assertNotIn("ayrıca açık rıza istenmesini fark olarak kaydet", method)
        for rule in ("Önce açık rıza dışındaki işleme şartlarını", "yedek veya alternatif hukuki sebep",
                     "her amacın hukuki sebebini ayrı", "başka bir işleme şartı bulunmadığında",
                     "Aşama 4 kaydıyla çelişen rıza talebi için ayrı açık kayıt"):
            self.assertIn(rule, method)
        timeline = {row["Devir no."]: row for row in self.table(self.sample, TIMING)}["6"]
        self.assertIn("karşılanıyor", timeline["2026/347 metin ve beyan ayrımı"])
        request = timeline["Rıza talebi ve Aşama 4 işleme şartı"]
        self.assertTrue(request.startswith("Uygun değil"))
        self.assertIn("m. 5/2-c", request)
        self.assertEqual(stage_3.ids(request, "E"), {"E-112"})
        self.assertIn("H-106", stage_3.ids(request, "H"))

    def test_general_notice_and_vague_recipient_wording_are_flagged(self):
        method = METHOD.read_text(encoding="utf-8")
        self.assertIn("tek ve genel bir amaç açıklaması", method)
        self.assertIn("“üçüncü kişilere aktarım”", method)
        notice = {row["Devir no."]: row for row in self.table(self.sample, NOTICE)}["6"]
        self.assertIn("Üç faaliyet tek amaç", notice["Amaç ve kapsadığı faaliyetler"])
        self.assertEqual(stage_3.ids(notice["Amaç ve kapsadığı faaliyetler"], "E"), {"E-110"})
        self.assertIn("“üçüncü kişilere aktarılabilir”", notice["Alıcı grubu ve aktarım amacı"])
        self.assertEqual(stage_3.ids(notice["Alıcı grubu ve aktarım amacı"], "E"), {"E-111"})
        source, = [row for row in self.table(self.sample, SOURCES) if row["Kaynak kimliği"] == "H-106"]
        self.assertIn("Mart 2026", source["Yayım ve sürüm"])
        self.assertEqual(stage_3.ids(source["Erişim durumu ve işlem tarihi kontrolü"], "E"), {"E-115"})

    def test_official_guide_sections_are_verified_and_source_gap_is_closed(self):
        guide, = [row for row in self.table(self.sample, SOURCES) if row["Kaynak kimliği"] == "H-106"]
        guide_requests, = [row for row in self.table(self.requests, SOURCES) if row["Kaynak kimliği"] == "H-203"]
        gap, = [row for row in self.table(self.sample, GAPS) if row["Açık kayıt ve kaynak"].startswith("E-115")]
        pdf = "https://www.kvkk.gov.tr/SharedFolderServer/CMSFiles/d077b665-66b6-4615-975a-249f93e084ba.pdf"
        for sample, row in ((self.sample, guide), (self.requests, guide_requests)):
            source, = [line for line in sample.splitlines() if line.startswith(f"| {row['Kaynak kimliği']} |")]
            self.assertIn(f"]({pdf})", source)
            self.assertIn("42, 44–45", row["Erişilen hüküm"])
            self.assertIn("doğrulandı", row["Erişim durumu ve işlem tarihi kontrolü"])
        self.assertIn("Kapandı", gap["Açık kayıt ve kaynak"])

    def test_complaint_periods_follow_decision_2019_9(self):
        method = METHOD.read_text(encoding="utf-8")
        self.assertNotIn("başvurudan itibaren 60 gün üst sınırını kontrol et", method)
        self.assertIn("Cevap yoksa veya cevap geç verilmişse açılış, cevap süresinin son gününü izler", method)
        for sample in (self.sample, self.requests):
            for row in self.table(sample, DEADLINES):
                if row[VALID_APPLICATION].startswith("Belirlenmedi"):
                    continue
                with self.subTest(application=row["Başvuru no."], status=row["Cevap durumu"]):
                    filed, = dates(row[VALID_APPLICATION])
                    status = row["Cevap durumu"]
                    opened = row[COMPLAINT_OPEN]
                    last = row[COMPLAINT_LAST]
                    self.assertEqual(dates(row[RESPONSE_LAST]), [filed + timedelta(30)])
                    if status.startswith("Süresinde cevap"):
                        learned, *_ = dates(row["Öğrenme tarihi ve kanıtı"])
                        self.assertEqual(dates(opened), [learned])
                        self.assertEqual(dates(last), [learned + timedelta(30)])
                        self.assertIn("60 gün sınırı uygulanmaz", last)
                    elif status.startswith(("Cevap yok", "Süre sonrası cevap")):
                        self.assertEqual(dates(opened), [filed + timedelta(31)])
                        self.assertGreater(dates(opened)[0], dates(row[RESPONSE_LAST])[0])
                        self.assertEqual(dates(last), [filed + timedelta(60)])
                        self.assertLessEqual(filed + timedelta(30), REPORT_DATE)
                    elif status.startswith("Teslim kanıtı yok"):
                        self.assertEqual(dates(row["Öğrenme tarihi ve kanıtı"]), [])
                        self.assertIn("başlatılmadı", opened)
                        self.assertEqual(dates(last), [])
                    else:
                        self.assertTrue(status.startswith("Süre devam ediyor"))
                        self.assertGreater(filed + timedelta(30), REPORT_DATE)
                        self.assertEqual((opened, last), ("Başlamadı", "Başlamadı"))
        rows = self.table(self.requests, DEADLINES)
        statuses = {row["Cevap durumu"].split(" · ")[0] for row in rows}
        self.assertLessEqual({"Süresinde cevap", "Süre sonrası cevap", "Cevap yok",
                              "Süre devam ediyor", "Teslim kanıtı yok"}, statuses)
        late, = [row for row in rows if row["Cevap durumu"].startswith("Süre sonrası")]
        self.assertIn("bekleme zorunluluğu yok", late[COMPLAINT_OPEN])

    def test_procedurally_incomplete_receipt_only_sets_conditional_tracking(self):
        for sample, numbers in ((self.sample, ("1", "2", "3")), (self.requests, ("1", "3", "7", "8"))):
            rows = {row["Başvuru no."]: row for row in self.table(sample, DEADLINES)}
            unresolved = {number for number, row in rows.items() if row[VALID_APPLICATION].startswith("Belirlenmedi")}
            self.assertEqual(unresolved, set(numbers))
            for number in numbers:
                with self.subTest(application=number):
                    row = rows[number]
                    received, = dates(row[FIRST_RECEIPT])
                    self.assertEqual(dates(row[VALID_APPLICATION]), [])
                    for field in (RESPONSE_LAST, COMPLAINT_OPEN, COMPLAINT_LAST):
                        self.assertEqual(row[field], "Belirlenmedi")
                    self.assertEqual(dates(row["Öğrenme tarihi ve kanıtı"]), [])
                    self.assertTrue(row["Cevap durumu"].startswith("Süre başlangıcı belirlenmedi"))
                    self.assertTrue(row[CONDITIONAL].startswith("Koşullu takip"))
                    self.assertEqual(dates(row[CONDITIONAL]), [received + timedelta(days) for days in (30, 31, 60)])

    def test_renewed_application_uses_new_receipt_for_30_and_60_day_calculations(self):
        rows = {row["Başvuru no."]: row for row in self.table(self.requests, DEADLINES)}
        renewed = rows["9"]
        received, = dates(renewed[FIRST_RECEIPT])
        filed, = dates(renewed[VALID_APPLICATION])
        self.assertGreater(filed, received)
        self.assertEqual(stage_3.ids(renewed[FIRST_RECEIPT], "K"), {"K-215"})
        self.assertEqual(stage_3.ids(renewed[VALID_APPLICATION], "K"), {"K-216"})
        self.assertEqual(dates(renewed[CONDITIONAL]), [received + timedelta(days) for days in (30, 31, 60)])
        self.assertEqual(dates(renewed[RESPONSE_LAST]), [filed + timedelta(30)])
        self.assertEqual(dates(renewed[COMPLAINT_OPEN]), [filed + timedelta(31)])
        self.assertEqual(dates(renewed[COMPLAINT_LAST]), [filed + timedelta(60)])
        self.assertTrue(renewed["Cevap durumu"].startswith("Cevap yok"))
        accepted = rows["2"]
        self.assertEqual(dates(accepted[VALID_APPLICATION]), dates(accepted[FIRST_RECEIPT]))
        self.assertEqual(accepted[CONDITIONAL], "—")

    def test_calendar_end_dates_flag_weekends_full_holidays_and_half_days(self):
        holidays_seen = set()
        weekends_seen = set()
        for sample, gap in ((self.sample, "E-114"), (self.requests, "E-204")):
            open_gap, = [row for row in self.table(sample, GAPS) if row["Açık kayıt ve kaynak"].startswith(gap)]
            self.assertNotIn("Kapandı", open_gap["Açık kayıt ve kaynak"])
            for row in self.table(sample, DEADLINES):
                tracked = dates(row[CONDITIONAL])
                deadlines = [(day, row[column]) for column in (RESPONSE_LAST, COMPLAINT_LAST)
                             for day in dates(row[column])]
                deadlines.extend((day, row[CONDITIONAL]) for day in tracked[::2])
                for day, cell in deadlines:
                    if day in HOLIDAY_FIXTURES:
                        holidays_seen.add(day)
                        label = HOLIDAY_FIXTURES[day]
                    elif day.weekday() in DAY_NAMES:
                        weekends_seen.add(day.weekday())
                        label = DAY_NAMES[day.weekday()]
                    else:
                        continue
                    with self.subTest(application=row["Başvuru no."], date=day):
                        self.assertIn(f"{day:%d.%m.%Y} · {label}", cell)
                        self.assertIn(gap, stage_3.ids(cell + " " + row[APPLICABLE], "E"))
        self.assertEqual(holidays_seen, set(HOLIDAY_FIXTURES))
        self.assertEqual(weekends_seen, set(DAY_NAMES))

    def test_holiday_adjustment_requires_a_separate_scoped_counsel_record(self):
        rows = {row["Başvuru no."]: row for row in self.table(self.requests, DEADLINES)}
        for number in ("4", "9"):
            self.assertIn("Koşullu", rows[number][COMPLAINT_OPEN])
            self.assertTrue(rows[number][APPLICABLE].startswith("Belirlenmedi"))
            self.assertEqual(dates(rows[number][APPLICABLE]), [])
        self.assertEqual(dates(rows["6"][COMPLAINT_OPEN]), [date(2026, 11, 13)])
        self.assertEqual(dates(rows["6"][COMPLAINT_LAST]), [date(2026, 12, 13)])
        self.assertEqual(dates(rows["6"][APPLICABLE]), [])
        half_day = rows["10"]
        self.assertEqual(dates(half_day[RESPONSE_LAST]), [date(2026, 10, 28)])
        self.assertEqual(dates(half_day[COMPLAINT_LAST]), [date(2026, 10, 29)])
        self.assertIn("m. 13 son günü belirlenmedi", half_day[APPLICABLE])
        self.assertIn("Yalnız sentetik karar S-1", half_day[APPLICABLE])
        decision, = self.table(self.requests, COUNSEL)
        self.assertIn("S-1", decision["Tarih, inceleyen ve belge"])
        self.assertIn("Başvuru 10", decision["Devir no., faaliyet, ortam ve taraf"])
        self.assertIn("m. 14 şikâyet son günü", decision["Sonuç, koşul ve yeniden inceleme"])
        self.assertEqual(dates(half_day[APPLICABLE]), dates(decision["Sonuç, koşul ve yeniden inceleme"]))
        self.assertEqual(dates(half_day[APPLICABLE]), [date(2026, 10, 30)])

    def test_channels_designated_method_and_mandatory_elements(self):
        method = METHOD.read_text(encoding="utf-8")
        for channel in ("yazılı başvuru", "kayıtlı elektronik posta (KEP)", "güvenli elektronik imza", "mobil imza",
                        "sisteminde kayıtlı elektronik posta adresi",
                        "başvuru amacına yönelik geliştirilmiş yazılım veya uygulama"):
            self.assertIn(channel, method)
        for rule in ("katı bir geçerlilik filtresi gibi uygulama", "ilgili kişiye bildirilmiş mi",
                     "erişim güçlüğü veya fiilî imkânsızlık", "yazılı başvuruda imzayı",
                     "tebligata esas yerleşim yeri veya iş yeri adresini", "konuya ilişkin bilgi ve belgeleri",
                     "gereksiz ek kişisel veri istenmesini haklı kılmaz", "otomatik zorunlu tutma"):
            self.assertIn(rule, method)
        requests = {row["Başvuru no."]: row for row in self.table(self.requests, REQUESTS)}
        answers = {row["Başvuru no."]: row for row in self.table(self.requests, ANSWERS)}
        self.assertIn("erişilebilir", requests["1"][CHANNEL])
        self.assertTrue(answers["1"]["Usul yönünden durum"].startswith("Eksik"))
        self.assertIn("erişim yok", requests["2"][CHANNEL])
        self.assertTrue(answers["2"]["Usul yönünden durum"].startswith("Usulüne uygun"))
        self.assertIn("alternatif yöntem", answers["2"]["Usul yönünden durum"])
        self.assertIn("İmza yok", requests["7"][ELEMENTS])
        self.assertIn("adres yok", requests["8"][ELEMENTS])
        self.assertIn("yetkisi doğrulanamadı", requests["3"]["Kimlik veya temsil kontrolü ve maskeleme"])
        portal = [row for row in self.table(self.sample, REQUESTS) if "Test portalı" in row[CHANNEL]]
        self.assertEqual(len(portal), 2)
        self.assertTrue(all("E-109" in stage_3.ids(row["Kanıt ve açık kayıt"], "E") for row in portal))

    def test_incomplete_applications_get_a_delivered_procedural_reply(self):
        method = METHOD.read_text(encoding="utf-8")
        self.assertIn("Eksik veya usule uygun olmayan başvuruyu yanıtsız bırakma", method)
        for sample in (self.sample, self.requests):
            for row in self.table(sample, ANSWERS):
                self.assertTrue(row["Usul yönünden durum"].startswith(PROCEDURE))
                self.assertTrue(row[DECISION].startswith(DECISIONS))
        answers = {row["Başvuru no."]: row for row in self.table(self.requests, ANSWERS)}
        for number, kind in (("1", "Gerekçeli usul cevabı"), ("3", "Eksiklik bildirimi"),
                             ("7", "Gerekçeli usul reddi"), ("8", "Eksiklik bildirimi")):
            with self.subTest(application=number):
                row = answers[number]
                self.assertFalse(row["Usul yönünden durum"].startswith("Usulüne uygun"))
                self.assertTrue(row["Usul bildirimi, gönderim ve teslim"].startswith(kind))
                self.assertIn("teslim", row["Usul bildirimi, gönderim ve teslim"])
                self.assertEqual(len(dates(row["Usul bildirimi, gönderim ve teslim"])), 1)
                self.assertTrue(row[DECISION].startswith("Karar yok"))
                self.assertNotEqual(row["Yanıt içeriği ve gönderim"], "Yanıt yok")

    def test_each_request_gets_its_own_decision_and_third_party_data_is_separated(self):
        multiple = [row for row in self.table(self.requests, ANSWERS) if row["Başvuru no."] == "6"]
        self.assertEqual({row[DECISION].split(" · ")[0] for row in multiple}, {"Kısmi kabul", "Kabul", "Ret"})
        partial, = [row for row in multiple if row[DECISION].startswith("Kısmi kabul")]
        self.assertIn("maskelendi", partial["Ayrıştırma veya maskeleme olanağı"])
        rejection = {row["Başvuru no."]: row for row in self.table(self.sample, ANSWERS)}["4"]
        self.assertTrue(rejection["Ayrıştırma veya maskeleme olanağı"].startswith("Araştırılmadı"))
        gap, = [row for row in self.table(self.sample, GAPS) if row["Açık kayıt ve kaynak"].startswith("E-105")]
        self.assertIn("kısmi cevap", gap["Eksik olgu veya değerlendirme"])

    def test_official_tebligh_text_is_usable_while_archive_and_amendment_checks_stay_open(self):
        method = METHOD.read_text(encoding="utf-8")
        self.assertIn("resmî metne dayanan incelemeyi durdurmaz", method)
        self.assertIn("değişiklik notu görülmemesini değişiklik yapılmadığının kanıtı sayma", method)
        source, = [row for row in self.table(self.sample, SOURCES) if row["Kaynak kimliği"] == "H-103"]
        status = source["Erişim durumu ve işlem tarihi kontrolü"]
        self.assertIn("30356", status)
        self.assertIn("m. 5–6 incelemesi bu resmî nüsha üzerinden yapılır", status)
        self.assertIn("değişiklik yokluğunun kanıtı değildir", status)
        self.assertEqual(stage_3.ids(status, "E"), {"E-107", "E-113"})
        gaps = {row["Açık kayıt ve kaynak"].split(" · ")[0]: row for row in self.table(self.sample, GAPS)}
        self.assertIn("durdurmaz", gaps["E-107"]["Sorumlu taraf, hedef aşama ve devam koşulu"])
        self.assertNotIn("kesin sonuç verilmez", gaps["E-107"]["Sorumlu taraf, hedef aşama ve devam koşulu"])
        self.assertIn("değişiklik yoktur kaydı oluşturulmaz", gaps["E-113"]["Sorumlu taraf, hedef aşama ve devam koşulu"])
        requests = {row["Başvuru no."]: row for row in self.table(self.sample, REQUESTS)}
        self.assertNotIn("E-107", stage_3.ids(requests["4"]["Kanıt ve açık kayıt"], "E"))

    def test_skill_routes_stage_seven_to_factual_preparation_only(self):
        skill = (stage_1.SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('stage-7: "factual-preparation"', skill)
        self.assertIn('version: "0.9.2"', skill)
        routing, = [line for line in skill.splitlines() if "references/stage-7-intake.md" in line]
        self.assertIn("olgusal hazırlık", routing)
        self.assertIn("Esaslı değerlendirme taslağı yalnız sentetik metodoloji incelemesinde", routing)
        intake = (stage_1.SKILL / "references/stage-7-intake.md").read_text(encoding="utf-8")
        self.assertIn("Gerçek dosyada esaslı değerlendirme taslağı onaylanmadı", intake)
        self.assertIn("yalnız ortam 3 alıcı kopyasına", intake)

    def test_new_stage_seven_ids_do_not_collide_across_reports(self):
        opened = {}
        for path in sorted(SAMPLES.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            new = set()
            for row in stage_3.named_upstream_rows(text, GAPS):
                if "· Aşama 7" in row["Açık kayıt ve kaynak"]:
                    new |= stage_3.ids(row["Açık kayıt ve kaynak"], "E")
            for row in stage_3.named_upstream_rows(text, "Kanıt kaydı"):
                new |= stage_3.ids(row["Kanıt kimliği"], "K")
            for row in stage_3.named_upstream_rows(text, SOURCES):
                new |= stage_3.ids(row["Kaynak kimliği"], "H")
            opened[path.name] = new
        self.assertEqual(len(opened), 3)
        names = sorted(opened)
        for index, first in enumerate(names):
            for second in names[index + 1:]:
                with self.subTest(first=first, second=second):
                    self.assertEqual(opened[first] & opened[second], set())
