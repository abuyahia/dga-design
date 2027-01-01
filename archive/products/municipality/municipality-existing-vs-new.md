# موقع أمانة V1 — خريطة الموجود والجديد

الحالة: **معتمدة ومنفذة**. الانحرافات أثناء التنفيذ موثقة في القسم 9 من خطة البناء (E2 أُلغي، E3 صار مصيّرًا خاصًا بالأمانة). تطبق مبدأ AGENTS.md: إعادة استخدام ← امتداد آمن ←
إنشاء. مبنية على فحص مباشر لـ `docs/component-registry.md` و`scripts/*_markup.py`
و`scripts/build_site.py` ومنتج الهيئة.

## 1. خلاصة القرار

- **لا تعديل على الغلاف المقفل** (الختم، الهيدر، الفوتر، Page Intro، Breadcrumb،
  التوكنز).
- **12 نوعًا من 26 تُبنى بإعادة استخدام مباشرة** بتهيئة وبيانات فقط.
- **8 امتدادات آمنة على قدرات مشتركة**، كلها متوافقة للخلف ومغطاة باختبارات
  الهيئة الحالية.
- **6 مصيّرات جديدة خاصة بالأمانة** (البلديات، الإعلانات، أبلغ عن ملاحظة،
  الاستشارات، الشفافية، الرئيسية).
- **مكوّن Foundation جديد واحد مرشح: Table** — يحتاج مرجع Figma قبل إنشائه.
- المشاريع تُبنى **كامتداد لعقد Portfolio المشترك** لأن منتج الهيئة يخطط
  لـ Projects (development) — المستهلك الثاني ثابت.

## 2. جدول الأنواع المطلوبة

| # | النوع | القرار | الأساس |
|---:|---|---|---|
| 1 | Home | **NEW** (مصيّر منتج) | نمط `authority-home`؛ Hero وCard وService Card من Foundation |
| 2 | About | REUSE | `heavy-content` |
| 3 | Mayor Profile | ADAPT (ترقية) | Executive Profile من الهيئة ← قدرة مشتركة (E7) |
| 4 | Organization | REUSE | `organization` |
| 5 | Municipalities Directory | **NEW** | بنية `record-collection` + Card + Text Input |
| 6 | Municipality Detail | **NEW** | `record-detail__metadata` + بطاقات السجلات المرتبطة |
| 7 | Services Catalogue | ADAPT | `service-catalog` + بُعد `task` (E5) |
| 8 | Service Detail | ADAPT | `service-overview` + قنوات الخدمة وhandoff (E5) |
| 9 | Report an Issue | **NEW** | Card + Link + Inline Alert + List |
| 10 | Notices Listing | **NEW** | `record-collection` + Tag (status) + Select + Text Input |
| 11 | Notice Detail | **NEW** | `record-detail__metadata` + Inline Alert + Download Item |
| 12 | Projects Listing | ADAPT | `portfolio-listing` + kind `project` (E3) |
| 13 | Project Detail | ADAPT | `portfolio-detail` + امتداد project + Progress Indicator status (E3، E6) |
| 14 | News Listing | ADAPT | `editorial-listing` + تسميات قابلة للتهيئة (E1) + `municipality_ids` (E2) |
| 15 | News Detail | ADAPT | `editorial-detail` (E1، E2) |
| 16 | E-Participation Hub | REUSE | `heavy-content` بكتل روابط + Card (أو `page-intro` + بطاقات) |
| 17 | Consultations Listing | **NEW** | `record-collection` |
| 18 | Consultation Detail | **NEW** | Progress Indicator status (E6) + metadata + Download Item |
| 19 | You Said, We Did | **NEW** (نفس مصيّر 17) | مولدة من `outcome` |
| 20 | Transparency | **NEW** | مؤشرات + Table (**فجوة**) + Download Item |
| 21 | Open Data | REUSE + E4 | `resource-listing` بنوع `dataset` الموجود |
| 22 | Regulations Library | ADAPT | `resource-listing` + أنواع `regulation`/`circular` (E4) + تسميات (E1) |
| 23 | Regulation Detail | ADAPT | `resource-detail` (E1، E4) |
| 24 | Contact | REUSE | `contact` (قنوات من البيانات) |
| 25 | FAQ | REUSE | `faq` |
| 26 | Search Results | REUSE + adapter | `search-results` + adapter أمانة جديد |

## 3. إعادة الاستخدام المباشر

- **الغلاف:** `templates/government/page.html`، Digital Stamp، Navigation Header،
  Footer — عبر `navigation.json` و`footer.json` فقط.
- **المقدمات:** Page Intro وBreadcrumb متغير العمق في كل الصفحات الداخلية.
- **المحتوى:** Heavy Content (نبذة، سياسات، المشاركة)، TOC، List، Divider.
- **التفاعل:** Contact section، FAQ + Accordion، Page Feedback، Search Results.
- **الأسطح:** Card، Service Card، Button، Link، Tag (بما فيه Status Tag)، Chip،
  Inline Alert، Select، Text Input، Pagination، Avatar.
- **أنماط الصفحات:** `styles/composites/content-collections.css`
  (`record-collection`، `record-card`، `record-detail__metadata`) وسلوك التصفية
  في `content-collections.js` — تُستخدم أساسًا لكل القوائم الجديدة بدل CSS جديد.

## 4. الامتدادات الآمنة على القدرات المشتركة

كل امتداد: قيمة افتراضية تحافظ على مخرجات الهيئة والوزارة حرفيًا، واختبار
انحدار عبر `tests/test_authority_*.py` و`browser-authority-v1.mjs`.

| ID | الامتداد | الملفات | التوافق |
|---|---|---|---|
| **E1** | تسمية ومسار القائمة الأم في الـBreadcrumb من إعداد الصفحة بدل نص الهيئة الثابت | `scripts/editorial_markup.py`، `resource_markup.py`، `portfolio_markup.py` | القيمة الافتراضية = النص الحالي |
| **E2** | حقل اختياري `municipality_ids` في سجلات Editorial وPortfolio + فلتر اختياري في القائمة | نفس الملفات | `FIELDS` يصبح required ∪ optional؛ غيابه = السلوك الحالي |
| **E3** | Portfolio: kind جديد `project` بمسار `project-<id>.html` وكتلة اختيارية `project` (stage، schedule، estimated_value، contractor، scope، milestones، updates، gallery، consultation_id، domain)؛ فلاتر القائمة من إعداد الصفحة | `scripts/portfolio_markup.py`، `sections/portfolio-detail/template.html` (فتحة اختيارية) | الأنواع program/initiative بلا تغيير |
| **E4** | Resource: أنواع `regulation` و`circular` في `KINDS` | `scripts/resource_markup.py` | إضافة فقط |
| **E5** | Service: حقول اختيارية `task` (ادفع/اطلب/بلّغ/استعلم)، `handoff_platform`، `channel_cards[]`، `proactive`؛ الكتالوج يضيف فلتر `task` عند وجوده؛ التفاصيل تعرض قنوات الخدمة واسم المنصة الخارجية | `scripts/service_markup.py`، `sections/service-catalog/template.html`، `templates/service/service.js`، `build_site.py` (`PRODUCT_SERVICE_RECORD_FIELDS` كحقول اختيارية) | الخدمات دون الحقول تعرض كما هي |
| **E6** | Progress Indicator: متغير `progress-indicator--status` بغلاف غير تنقلي (`div role="group"` + `aria-label` من البيانات)، بلا JS، لعرض مراحل المشروع والاستشارة | `final/components/progress-indicator/` (template variant + CSS modifier + contract) | الـ`nav` الافتراضي للنماذج بلا تغيير |
| **E7** | ترقية Executive Profile من `products/authority/templates/executive-profile/` إلى قدرة مشتركة (`sections/executive-profile/` + `scripts/executive_profile_markup.py`)، وتسجيل renderer مشترك؛ الهيئة تُعاد توجيهها | نقل + تحديث `build_site.py` و`tests/test_authority_profiles.py` | **أعلى مخاطرة** — مقارنة مخرجات HTML للهيئة قبل/بعد |
| **E8** | تسجيل منتج `municipality` في `PRODUCT_RENDERER_REGISTRY` و`PRODUCT_DATA_ADAPTER_REGISTRY` و`PRODUCT_EXCLUSIVE_PAGE_REGISTRY` و`STYLE_SECTIONS` | `scripts/build_site.py` | إضافة مفاتيح فقط |

## 5. الجديد الخاص بالأمانة

تحت `products/municipality/templates/`، كل مصيّر يستهلك مكونات Foundation
وأنماط `content-collections` ولا يعيد تعريف أي selector مقفل.

| المصيّر | يغطي | ملاحظات |
|---|---|---|
| `municipalities/` | الدليل + صفحة البلدية | الصفحة تجمع السجلات بعكس `municipality_ids`؛ الأقسام الفارغة تُخفى |
| `notices/` | القائمة + التفاصيل | `status` محسوب من `reference_date`؛ «كيف تشارك» حسب النوع؛ مربع المواعيد = metadata list داخل Card |
| `report/` | أبلغ عن ملاحظة | روابط فقط؛ لا نماذج |
| `consultations/` | القائمة + التفاصيل + قلتم وفعلنا | `status` محسوب؛ `outcome` إلزامي عند الحالة outcome |
| `transparency/` | الشفافية والأداء | بطاقات مؤشرات + جدول صوت المستفيد + تقارير |
| `home/` | الرئيسية | سياسة ملفين `regional`/`city` بلا forks (نمط الهيئة) |
| `search/` | Adapter البحث | يفهرس 8 أنواع |
| `validator.py` | تحقق العلاقات | كل ID مرجعي يجب أن يُحل؛ ID مفقود يفشل البناء |

CSS الخاص بالمنتج (`municipality.css`) يقتصر على تخطيط الأقسام الجديدة
(شبكة الفئات، بطاقة المؤشر، مربع المواعيد) بتوكنز فقط.

## 6. مكوّنات مركبة مرشحة للترقية لاحقًا

تبقى في المنتج في V1، وتُرقّى عندما يطلبها منتج ثانٍ:

| المركب | البنية | المرشح المستقبلي |
|---|---|---|
| Key Dates | Card + metadata list + Status Tag | الهيئة (الاستشارات/الفرص) |
| Indicator Card | القيمة، المستهدف، الاتجاه، المصدر | الهيئة/الوزارة (المؤشرات) |
| Service Channel Card | Card + أيقونة + وسم خارجي | Service Detail المشترك (E5 قد يكفي) |
| Issue Category Grid | Card + قائمة روابط | منتجات خدمية |
| Area Hub | تجميع بالعلاقة العكسية | الجامعة (الكليات)، الصحة (المستشفيات) |

## 7. فجوات تحتاج قرارًا أو مرجعًا

1. **Table — ✅ حُلّت جزئيًا:** أُنشئ المتغير الافتراضي من Figma node 5698-36892. (السابق: لا يوجد مكوّن جدول في Foundation.) جدول صوت المستفيد (وأي جدول
   بيانات لاحقًا) يحتاج مكوّنًا مشتركًا. **المطلوب: Figma node الخاص بـ Table
   من Platforms Code.** البديل المؤقت: عرض الأرقام كـ metadata list لكل قناة —
   مقبول وظيفيًا لكنه أضعف قراءةً.
2. **التاريخ الهجري.** لا يوجد تحويل هجري في المكتبة القياسية. القرار المقترح:
   حقول `*_hijri` نصية في البيانات تُولد مرة واحدة بسكربت Node عبر
   `Intl.DateTimeFormat('ar-SA-u-ca-islamic-umalqura')` وتُثبت في JSON؛ المصيّر
   يعرض `<time datetime="ISO">` بالميلادي مع الهجري نصًا. حتمي وقابل للاختبار ولا
   يعتمد على JS في المتصفح.
3. **E7 (ترقية Executive Profile)** يغيّر مسار ملفات منتج الهيئة. إن رُفض،
   البديل: قالب `mayor-profile` داخل منتج الأمانة يكرر ~80% من ملف الهيئة —
   **غير موصى به** (تكرار).

## 8. ترتيب الاعتماديات

```text
E8 تسجيل المنتج + product.json + بيانات التهيئة
 ├─ E1 تسميات Breadcrumb ─┬─ E2 municipality_ids ─┬─ News (14،15)
 │                         │                        └─ E3 Projects (12،13) ◄─ E6 status stepper
 │                         └─ E4 Resource kinds ──── Regulations (22،23)، Open Data (21)
 ├─ E5 Services ──────────── Catalogue (7)، Detail (8) ──► Report (9)
 ├─ E7 Executive Profile ─── Mayor (3)
 ├─ REUSE: About، Organization، Contact، FAQ، Participation hub
 ├─ NEW: Notices (10،11)
 ├─ NEW: Consultations (17،18،19) ◄─ E6
 ├─ NEW: Municipalities (5،6) ◄─ يحتاج كل السجلات ذات municipality_ids
 ├─ NEW: Transparency (20) ◄─ Table (فجوة)
 ├─ Search adapter (26) ◄─ كل الأنواع
 └─ Home (1) ◄─ آخرًا
```

## 9. المخاطر

| الخطر | الأثر | التخفيف |
|---|---|---|
| امتدادات E1–E6 تكسر مخرجات الهيئة | انحدار في منتج معتمد | لقطة HTML للهيئة قبل البدء ومقارنة بعد كل امتداد؛ اختبارات الهيئة إلزامية |
| E7 يغيّر مسارات الهيئة | انحدار + تعارض اختبارات | حزمة مستقلة، مقارنة مخرجات حرفية |
| `FIELDS` الصارمة تتحول إلى required ∪ optional | ضعف التحقق | الحقول الاختيارية تُتحقق بنوعها عند وجودها |
| الحالات المحسوبة تتغير مع الزمن | بناء غير حتمي | `reference_date` ثابت في بيانات المنتج |
| تضخم عقد Portfolio | هشاشة | كتلة `project` معزولة ومتحقق منها بدالة مستقلة |

## 10. قرار الجاهزية

جاهز لخطة البناء بعد اعتماد:
- E7 (ترقية Executive Profile) — أو اختيار البديل.
- قرار الهجري المقترح.
- مرجع Table أو قبول البديل المؤقت.
