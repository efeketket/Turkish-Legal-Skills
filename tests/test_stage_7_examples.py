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
DECISIONS = ("Kabul", "Kısmi kabul", "Ret", "Kısmi ret", "Karar yok")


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
        notice, = self.table(self.sample, NOTICE)
        timeline, = self.table(self.sample, TIMING)
        self.assertEqual(notice["Devir no."], timeline["Devir no."])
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
        self.assertTrue(omitted_reason["Karar, tarih ve iç gerekçe"].startswith("Kabul"))
        self.assertIn("yöntem gerekçesi açıklanmamış", omitted_reason["İmha yöntemi ve açıklanan gerekçesi"])
        self.assertIn("gerekçe", pending_delivery["Yanıt içeriği ve gönderim"].lower())
        self.assertIn("Teslim ve öğrenme kanıtı açık", pending_delivery["Teslim veya öğrenme"])
        self.assertTrue(unexplained_rejection["Karar, tarih ve iç gerekçe"].startswith("Ret"))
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
        notice, = self.table(self.sample, NOTICE)
        categories = notice["İşlenen kişisel veriler ve kategorileri"]
        self.assertIn("listelenmemiş", categories)
        self.assertEqual(stage_3.ids(categories, "E"), {"E-108"})
        timeline, = self.table(self.sample, TIMING)
        separation = timeline["2026/347 metin ve beyan ayrımı"]
        self.assertIn("karşılamıyor", separation)
        self.assertIn("H-105", stage_3.ids(separation, "H"))
        method = METHOD.read_text(encoding="utf-8")
        for rule in ("ayrı beyan", "başka bir hukuki sebebe",
                     "okunduğuna ilişkin geri bildirimi açık rıza olarak kaydetme"):
            self.assertIn(rule, method)

    def test_complaint_periods_follow_decision_2019_9(self):
        method = METHOD.read_text(encoding="utf-8")
        self.assertNotIn("başvurudan itibaren 60 gün üst sınırını kontrol et", method)
        for sample in (self.sample, self.requests):
            for row in self.table(sample, DEADLINES):
                with self.subTest(application=row["Başvuru no."], status=row["Cevap durumu"]):
                    filed, = dates(row["Başvuru tarihi"])
                    status = row["Cevap durumu"]
                    period = row["Şikâyet süresi"]
                    self.assertEqual(dates(row["Cevap süresinin sonu"]), [filed + timedelta(30)])
                    if status.startswith("Süresinde cevap"):
                        learned, *_ = dates(row["Öğrenme tarihi ve kanıtı"])
                        self.assertLessEqual(learned, filed + timedelta(30))
                        self.assertEqual(dates(period), [learned + timedelta(30)])
                        self.assertIn("60 gün sınırı uygulanmaz", period)
                    elif status.startswith(("Cevap yok", "Süre sonrası cevap")):
                        self.assertEqual(dates(period), [filed + timedelta(30), filed + timedelta(60)])
                        self.assertLessEqual(filed + timedelta(30), REPORT_DATE)
                    elif status.startswith("Teslim kanıtı yok"):
                        self.assertEqual(dates(row["Öğrenme tarihi ve kanıtı"]), [])
                        self.assertIn("başlatılmadı", period)
                    else:
                        self.assertTrue(status.startswith("Süre devam ediyor"))
                        self.assertGreater(filed + timedelta(30), REPORT_DATE)
                        self.assertIn("başlamadı", period)
        rows = self.table(self.requests, DEADLINES)
        statuses = {row["Cevap durumu"].split(" · ")[0] for row in rows}
        self.assertLessEqual({"Süresinde cevap", "Süre sonrası cevap", "Cevap yok"}, statuses)
        late, = [row for row in rows if row["Cevap durumu"].startswith("Süre sonrası")]
        self.assertIn("bekleme zorunluluğu yok", late["Şikâyet süresi"])

    def test_channels_and_representation_are_checked_before_a_decision(self):
        method = METHOD.read_text(encoding="utf-8")
        for channel in ("yazılı başvuru", "kayıtlı elektronik posta (KEP)", "güvenli elektronik imza", "mobil imza",
                        "sisteminde kayıtlı elektronik posta adresi",
                        "başvuru amacına yönelik geliştirilmiş yazılım veya uygulama"):
            self.assertIn(channel, method)
        self.assertIn("otomatik zorunlu tutma", method)
        requests = {row["Başvuru no."]: row for row in self.table(self.requests, REQUESTS)}
        answers = {row["Başvuru no."]: row for row in self.table(self.requests, ANSWERS)}
        deadlines = {row["Başvuru no."]: row for row in self.table(self.requests, DEADLINES)}
        for number, gap in (("1", "E-201"), ("2", "E-202"), ("3", "E-203")):
            with self.subTest(application=number):
                self.assertEqual(stage_3.ids(requests[number]["Kanıt ve açık kayıt"], "E"), {gap})
                self.assertTrue(answers[number]["Karar, tarih ve iç gerekçe"].startswith("Karar yok"))
        self.assertIn("Kayıtlı olmayan e-posta", requests["1"]["Kanal ve Tebliğ m. 5 dayanağı"])
        self.assertIn("belirsiz", requests["2"]["Kanal ve Tebliğ m. 5 dayanağı"])
        self.assertIn("Doğrulanamadı", requests["3"]["Kimlik veya temsil kontrolü ve maskeleme"])
        for number in ("1", "2"):
            self.assertIn("Koşullu", deadlines[number]["Cevap süresinin sonu"])
        portal = [row for row in self.table(self.sample, REQUESTS)
                  if "Test portalı" in row["Kanal ve Tebliğ m. 5 dayanağı"]]
        self.assertEqual(len(portal), 2)
        self.assertTrue(all("E-109" in stage_3.ids(row["Kanıt ve açık kayıt"], "E") for row in portal))

    def test_each_request_gets_its_own_decision_and_third_party_data_is_separated(self):
        for sample in (self.sample, self.requests):
            for row in self.table(sample, ANSWERS):
                self.assertTrue(row["Karar, tarih ve iç gerekçe"].startswith(DECISIONS))
        multiple = [row for row in self.table(self.requests, ANSWERS) if row["Başvuru no."] == "6"]
        self.assertEqual({row["Karar, tarih ve iç gerekçe"].split(" · ")[0] for row in multiple},
                         {"Kısmi kabul", "Kabul", "Ret"})
        partial, = [row for row in multiple if row["Karar, tarih ve iç gerekçe"].startswith("Kısmi kabul")]
        self.assertIn("maskelendi", partial["Ayrıştırma veya maskeleme olanağı"])
        rejection = {row["Başvuru no."]: row for row in self.table(self.sample, ANSWERS)}["4"]
        self.assertTrue(rejection["Ayrıştırma veya maskeleme olanağı"].startswith("Araştırılmadı"))
        gap, = [row for row in self.table(self.sample, GAPS) if row["Açık kayıt ve kaynak"].startswith("E-105")]
        self.assertIn("kısmi cevap", gap["Eksik olgu veya değerlendirme"])

    def test_tebligh_source_comparison_stays_open_until_article_level_check(self):
        source, = [row for row in self.table(self.sample, SOURCES) if row["Kaynak kimliği"] == "H-103"]
        status = source["Erişim durumu ve işlem tarihi kontrolü"]
        self.assertIn("30.11.2026", status)
        self.assertIn("30356", status)
        self.assertIn("madde bazında karşılaştırma", status)
        self.assertEqual(stage_3.ids(status, "E"), {"E-107"})
        gap, = [row for row in self.table(self.sample, GAPS) if row["Açık kayıt ve kaynak"].startswith("E-107")]
        self.assertIn("kesin sonuç verilmez", gap["Sorumlu taraf, hedef aşama ve devam koşulu"])

    def test_skill_routes_stage_seven_to_factual_preparation_only(self):
        skill = (stage_1.SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn('stage-7: "factual-preparation"', skill)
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
