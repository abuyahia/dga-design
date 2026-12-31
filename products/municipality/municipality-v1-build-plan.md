# خطة بناء منتج موقع أمانة — V1

الحالة: **منفذة — V1 PASS** (انظر `municipality-v1-qa.md`). القسم 9 يوثق الانحرافات عن الخطة. تنفذ `municipality-blueprint.md` وفق
`municipality-existing-vs-new.md`، بالمحتوى في `municipality-demo-organization.md`.

## 1. استراتيجية البناء

- حزمة واحدة في كل مرة؛ لا تبدأ حزمة قبل اجتياز معايير خروج سابقتها.
- الامتدادات المشتركة (E1–E7) أولًا، كل منها بحزمة مستقلة واختبار انحدار للهيئة
  والوزارة.
- **خط أساس الانحدار (M00):** لقطة من مخرجات `--product authority` و`--product
  ministry` والبناء الافتراضي تُقارن بعد كل امتداد مشترك. أي فرق غير مقصود يوقف
  العمل.
- الرئيسية آخرًا، بعد وجود كل السجلات التي تعرضها.

### Page Specification Gate

قبل أي حزمة صفحة: قراءة مواصفتها في المخطط (القسم 7) كاملة. REUSE/ADAPT/NEW
استراتيجية تنفيذ فقط ولا تبرر تبسيط المواصفة. أي عنصر لا يمكن تمثيله يُبلّغ ولا
يُحذف بصمت.

### قواعد العقد المقفل في كل حزمة

- لا ملف تحت `products/municipality/` يعرّف selector مملوكًا لمكوّن مقفل.
- لا قيم لون/مسافة/خط خام في CSS المنتج.
- فحص آلي (M25) يُشغّل من M08 فصاعدًا بعد كل حزمة.

## 2. ملخص الحزم

| الحزمة | النطاق | النوع | يعتمد على |
|---|---|---|---|
| M00 | خط أساس الانحدار | QA | — |
| M01 | حدود المنتج والتسجيل | Integration | M00 |
| M02 | البيانات التجريبية + الهجري + validator | Data | M01 |
| M03 | E1 تسميات Breadcrumb القابلة للتهيئة | Shared ext | M00 |
| M04 | E2 `municipality_ids` | Shared ext | M03 |
| M05 | E4 أنواع Resource | Shared ext | M03 |
| M06 | E6 Progress Indicator status | Shared ext | M00 |
| M07 | E7 ترقية Executive Profile | Shared ext | M00 |
| M08 | الصفحات المؤسسية: About، Organization، Mayor | Pages | M02، M07 |
| M09 | Contact، FAQ، المشاركة الإلكترونية، السياسات | Pages | M02 |
| M10 | E5 امتداد الخدمات | Shared ext | M00 |
| M11 | Services Catalogue + Detail | Pages | M10، M02 |
| M12 | أبلغ عن ملاحظة | Pages (NEW) | M11 |
| M13 | News Listing + Detail | Pages | M04 |
| M14 | اللوائح والأدلة + البيانات المفتوحة | Pages | M05 |
| M15 | E3 امتداد Portfolio للمشاريع | Shared ext | M04، M06 |
| M16 | Projects Listing + Detail | Pages | M15 |
| M17 | Notices Listing + Detail | Pages (NEW) | M02، M04 |
| M18 | Consultations + قلتم وفعلنا | Pages (NEW) | M06، M16 |
| M19 | Table (Foundation) أو البديل | Component | قرار/مرجع |
| M20 | الشفافية والأداء | Pages (NEW) | M19 |
| M21 | Municipalities Directory + Detail | Pages (NEW) | M13، M16، M17، M18 |
| M22 | Search adapter | Integration | كل الصفحات |
| M23 | Home (`regional` + `city`) | Pages (NEW) | M11–M21 |
| M24 | التكامل: التنقل، التذييل، الروابط | Integration | M23 |
| M25 | فحص العقد المقفل (سكربت) | QA tooling | M01 |
| M26 | QA النهائي والتغليف | QA | M24، M25 |

## 3. حزم التأسيس

### M00 — خط أساس الانحدار

- **النطاق:** بناء authority وministry والافتراضي؛ حفظ hash لكل HTML ناتج في
  scratchpad؛ تشغيل `python3 -B -m unittest discover -s tests -q`.
- **الخروج:** كل الاختبارات الحالية ناجحة (101 عند آخر QA للهيئة) ولقطة محفوظة.
- **الحالة:** ✅ منفذة — 101 ناجح؛ البناء حتمي (authority 107، ministry 83، default 80 ملفًا).

### M01 — حدود المنتج والتسجيل (E8)

- **الملفات:** `products/municipality/product.json`، `navigation.json`،
  `footer.json`، `pages/index.json`، `content/demo/product-overlay.json`،
  `README.md`؛ مفاتيح `municipality` في `scripts/build_site.py`.
- **التحقق:** `python3 scripts/build_site.py --product municipality` يبني صفحة
  About مؤقتة عبر الغلاف؛ الهيئة والوزارة بلا فرق عن M00.
- **الخروج:** المنتج يُبنى إلى `dist/products/municipality/` دون أي مرجع لمنتج آخر.
- **الحالة:** ✅ منفذة — 11 صفحة (رئيسية مؤقتة، عن الأمانة، الكتالوج، 8 خدمات)؛ الهيئة والوزارة مطابقتان حرفيًا.

### M02 — البيانات التجريبية

- **النطاق:** السجلات الخاصة بالأمانة (البلديات، الإعلانات، الاستشارات، فئات
  البلاغات، الشفافية) و`settings.json` (`reference_date: 2026-10-01`)؛
  `hijri.json` خريطة تاريخ ISO ← هجري أم القرى تولَّد بسكربت المهارة
  `build_hijri_map.mjs` (بدل حقول `*_hijri` داخل السجلات حتى لا تتغير العقود
  المشتركة)؛ `templates/validator.py` يتحقق من العلاقات ويحسب الحالات.
  سجلات العقود المشتركة (الأخبار، المشاريع، اللوائح) تُكتب في حزمها بعد امتداداتها.
- **الحالة:** ✅ منفذة — `tests/test_municipality_data.py` (7 اختبارات).
- **الخروج:** كل الملفات JSON صالحة؛ validator يفشل عند ID مفقود (اختبار سلبي).

## 4. حزم الامتدادات المشتركة

كل حزمة: تعديل + اختبار وحدة جديد + مقارنة M00 + تحديث
`docs/component-registry.md`.

### M03 — E1 تسميات Breadcrumb

- **الملفات:** `scripts/editorial_markup.py`، `resource_markup.py`،
  `portfolio_markup.py`.
- **الخروج:** HTML الهيئة مطابق حرفيًا؛ صفحة بتسمية مخصصة تظهر التسمية الجديدة.
- **الحالة:** ✅ منفذة — `detail_breadcrumb_items` في `scripts/page_intro_markup.py`؛ `tests/test_detail_breadcrumb.py`؛ المنتجات الثلاثة مطابقة حرفيًا.

### M04 — E2 `municipality_ids`

- **الخروج:** سجل بلا الحقل يمر كما هو؛ سجل بالحقل يتحقق من الصيغة ويظهر فلتر
  البلدية في القائمة فقط عند وجوده.

### M05 — E4 أنواع Resource

- **الخروج:** `regulation` و`circular` مقبولة ومسماة بالعربية؛ مكتبة الهيئة مطابقة.

### M06 — E6 Progress Indicator status

- **الملفات:** `final/components/progress-indicator/` (variant + contract).
- **التحقق:** نموذج Form الحالي مطابق؛ المتغير الجديد بلا `nav` ولا JS، و
  `aria-current="step"` واحد، ويعمل RTL/LTR وعموديًا على الجوال.

### M07 — E7 ترقية Executive Profile

- **النطاق:** نقل القالب والمصيّر إلى Foundation، تسميته renderer مشتركًا،
  إعادة توجيه الهيئة.
- **الخروج:** `leadership.html` للهيئة مطابق حرفيًا لـ M00؛
  `tests/test_authority_profiles.py` ناجح بعد تحديث المسارات فقط.

### M10 — E5 امتداد الخدمات

- **الملفات:** `scripts/service_markup.py`، `sections/service-catalog/`،
  `templates/service/service.js`، `build_site.py` (حقول اختيارية).
- **الخروج:** كتالوج الهيئة والحكومي مطابقان؛ فلتر `task` يظهر فقط عند وجود
  الحقل ويعمل دون JS (كل البطاقات ظاهرة).

### M15 — E3 امتداد Portfolio للمشاريع

- **الخروج:** kind `project` بمساره وكتلته المتحقق منها بدالة مستقلة؛ برامج
  الهيئة مطابقة؛ التفاصيل تعرض خط المراحل (E6) ولوحة الحقائق.

## 5. حزم الصفحات

كل حزمة صفحة: تسجيل في `pages/`، بيانات من M02، اختبار وحدة للمخرجات، فحص
المتصفح المركّز للصفحة (320/1280، RTL، لوحة المفاتيح، دون JS).

| الحزمة | الصفحات | معايير الخروج الخاصة |
|---|---|---|
| M08 | about، organization، mayor | الركائز مرتبطة بالمؤشرات (IDs)؛ الأمين عبر المصيّر المشترك |
| M09 | contact، faq، participation، privacy/terms/accessibility | FAQ بخمس تصنيفات؛ بطاقات القنوات تشمل 940 والموعد |
| M11 | services، service-S01…S08 | عناوين بأفعال؛ زر التسليم أعلى الصفحة بوسم «منصة خارجية»؛ فلتر task |
| M12 | report | 6 فئات × 3 أنواع؛ كل رابط يذكر النوع والمنصة؛ تنبيه الطوارئ |
| M13 | news، news-NW01…05 | فلتر البلدية؛ تاريخ هجري + ميلادي |
| M14 | regulations، resource-R01…05، open-data | مكتبتان من نفس العقد بفلتر النوع؛ روابط البيانات غير نشطة وموسومة |
| M16 | projects، project-PR01…05 | تبويب الجارية/المكتملة؛ الفلاتر الثلاثة؛ خط المراحل لكل مرحلة ممثلة |
| M17 | notices، notice-N01…06 | الحالات الثلاث ممثلة؛ «كيف تشارك» حسب النوع؛ المغلق يعرض تنبيهًا |
| M18 | consultations، consultation-C01…03، you-said-we-did | الحالات الثلاث؛ C03 يعرض «ماذا سمعنا وماذا فعلنا» ويظهر في قلتم وفعلنا |
| M20 | transparency | 6 مؤشرات موسومة تجريبية؛ تنزيل CSV؛ جدول صوت المستفيد |
| M21 | municipalities، municipality-m-*… (6) | كل صفحة بلدية تعرض سجلاتها المرتبطة فعلًا؛ الأقسام الفارغة مخفية |
| M23 | index (regional)، معاينة city | لا شرائح؛ بحث + مهام أولًا؛ نفس المصيّر للملفين |

### M19 — Table

- **مسار A (مفضل):** مرجع Figma لجدول Platforms Code → مكوّن
  `final/components/table/` (template، CSS، contract، غلاف تمرير محلي، `caption`).
- **مسار B (بديل):** metadata list لكل قناة؛ يُسجل كدين تصميمي.
- **الخروج:** القرار موثق في السجل.
- **الحالة:** ✅ المسار A (جزئي) — المتغير الافتراضي من Figma node 5698-36892 في `final/components/table/`؛ `tests/test_table_component.py`؛ التغيير المشترك الوحيد إضافة توكنات `--table-*` إلى `token.css`. المتغيرات الأخرى تنتظر تصديرًا كاملًا (اللصق قُطع عند 50,000 حرف).

## 6. حزم التكامل والجودة

### M22 — Search adapter

- فهرسة الخدمات، الإعلانات، المشاريع، الأخبار، الاستشارات، اللوائح، البلديات،
  الأسئلة. **الخروج:** بحث «رخصة» يعيد S01/S02/S08 وR05.

### M24 — التكامل

- التنقل `regional` كما في المخطط (القسم 9)؛ التذييل (القسم 10)؛ روابط العلاقات
  كلها داخلية ومحلولة. **الخروج:** رسم الروابط مغلق؛ لا صفحة يتيمة.

### M25 — فحص العقد المقفل

- **الملف:** `scripts/check_locked_contract.py` (ويُذكر في المهارة).
- يفحص: selectors المكوّنات المقفلة في CSS المنتج، القيم الخام، نسخ HTML/CSS/JS
  من Foundation داخل المنتج. **الخروج:** يمر على الأمانة، ويفشل على حالة اختبار
  مخالفة مقصودة.

### M26 — QA النهائي والتغليف

- اختبارات الوحدة كاملة؛ `scripts/audit.py --strict`؛ فحص المتصفح 320/768/1280
  × RTL/LTR، لوحة المفاتيح، دون JS، reduced motion، overflow أفقي.
- بناء الانحدار: الافتراضي، ministry، authority، municipality.
- `municipality-v1-qa.md` بنمط الهيئة؛ تحديث `docs/component-registry.md`.

## 7. ميزانية التحقق أثناء التطوير

- أثناء الحزمة: اختبار الوحدة الخاص + بناء المنتج فقط.
- بعد كل امتداد مشترك: اختبارات الهيئة والوزارة + مقارنة M00.
- المتصفح: الصفحة المتغيرة فقط حتى M26.

## 8. بوابة اكتمال V1

- 26 نوعًا مطلوبًا منفذة وفق المواصفات؛ لا انحدار في الهيئة والوزارة.
- فحص العقد المقفل ناجح؛ لا تعديل على الغلاف.
- كل علاقة `municipality_ids` ظاهرة؛ الحالات المحسوبة ممثلة.
- `municipality-v1-qa.md` بحالة PASS.

## 9. سجل التنفيذ والانحرافات

نُفذت كل الحزم M00–M26. قرارات اتخذت أثناء التنفيذ (بتفويض المستخدم):

| الحزمة | المخطط | المنفذ | السبب |
|---|---|---|---|
| M04 (E2) | حقل `municipality_ids` في عقد Editorial المشترك | **أُلغي**؛ ربط الأخبار بالبلديات في `content/demo/news-links.json` | لا تغيير على عقد مشترك؛ صفحة البلدية تجمع الأخبار من ملف المنتج |
| M15–M16 (E3) | امتداد Portfolio بنوع `project` | **مصيّر خاص بالأمانة** `templates/projects.py` على أنماط content-collections | حالات Portfolio ونصوصه خاصة بالهيئة، وبنية المشروع مختلفة جوهريًا (مراحل، جداول، قيمة، مقاول). مرشح للترقية حين تبني الهيئة مشاريعها |
| M07 (E7) | نقل Executive Profile | نُقل إلى `sections/executive-profile/` وسُجل بـ`shared_module` | فرق مخرجات الهيئة: مسار CSS فقط |
| M02 | حقول `*_hijri` في السجلات | خريطة `hijri.json` مولدة بسكربت المهارة | لا تغيير على العقود المشتركة |
| — | — | امتدادات بناء إضافية: `shared_module`/`shared_styles`/`scripts` للمصيّرات، `nav_current`، حقول خدمة اختيارية | لازمة لتحميل الأنماط والسكربتات المشتركة وتمييز التنقل |
| — | — | إصلاح أخطاء Foundation (بطاقات 360px على الجوال، `home.js`) | ظهرت في الأمانة والهيئة معًا؛ انظر QA |
| M19 | Table | المتغير الافتراضي من Figma | اللصق قُطع؛ باقي المتغيرات لاحقًا |

الصفحات RECOMMENDED المنفذة: السياسات. البقية مؤجلة بعد V1 (القائمة في QA).
