# دليل تخصيص قالب موقع الأمانة / البلدية

هذا الدليل لفريق الجهة (المحتوى والتقنية) لتحويل القالب من نسخة العرض
«أمانة منطقة الأفق» الخيالية إلى موقع الجهة الفعلي. كل التخصيص يتم عبر ملفات
البيانات، ولا يلزم تعديل أي قالب أو مكوّن.

## 1. البناء والمعاينة

```bash
python3 scripts/build_site.py --product municipality
# الناتج: dist/products/municipality/  — موقع ثابت يُرفع كما هو إلى أي خادم ويب
python3 -m http.server --directory dist/products/municipality 8000   # معاينة محلية
```

المتطلبات: Python 3.11 أو أحدث. Node 22 أو أحدث اختياري: يولّد التواريخ الهجرية تلقائيًا عند إضافة تواريخ جديدة.

## 2. التحويل من العرض إلى الإنتاج

كل الإعدادات في `content/demo/settings.json`:

| الحقل | العرض | الإنتاج |
|---|---|---|
| `mode` | `demo` — تظهر ملاحظات «تجريبي / غير نشط في المعاينة» | `production` — تُخفى الملاحظات |
| `reference_date` | تاريخ ثابت (`2026-10-01`) لتبقى حالات العرض ثابتة | `build` — تُحسب حالة الإعلانات والاستشارات (مفتوح / يغلق قريبًا / مغلق) من تاريخ البناء |
| `profile` | `regional` | `regional` لأمانة منطقة، أو `city` لأمانة مدينة |
| `closing_soon_days` | `3` | عدد الأيام التي تظهر قبلها شارة «يغلق قريبًا» |
| `platforms.*.url` | `null` — الأزرار معطلة | رابط HTTPS للمنصة؛ يفعّل كل أزرار الانتقال إليها |
| `platforms.report.issue_url_template` | `null` | رابط البلاغ بنوع محدد، مثل `https://…/report?type={type}`، و`{type}` هو معرف نوع الملاحظة في `issues.json` |

**مهم:** مع `reference_date: "build"` يجب إعادة البناء يوميًا، بمهمة مجدولة أو في CI، لتتحدث حالات الإعلانات.

## 3. هوية الجهة

| ما يتغير | الملف |
|---|---|
| اسم الجهة، الحرف المختصر، تاريخ التحديث | `content/demo/product-overlay.json` ← `identity` |
| نص التذييل وروابطه | `footer.json` |
| القائمة الرئيسية | `navigation.json`. يُستحسن ألا تتجاوز 7 عناصر حتى تبقى في سطر واحد على شاشة 1280px |
| الختم الرقمي، ورقم التسجيل لدى هيئة الحكومة الرقمية | `site/government.json` ← `digital_stamp`: `{"mode": "registered", "extension": "gov.sa", "registration_number": "<الرقم>", "registration_url": "https://raqmi.dga.gov.sa/…"}`. البناء يرفض أي رابط تسجيل خارج raqmi.dga.gov.sa |
| الألوان | توكنز Platforms Code في `token.css`. لا تُغيّر ألوان المكوّنات في ملفات المنتج، والفحص الآلي يمنع ذلك |
| صورة الأمين | `assets/mayor/` واسم الملف في `content/demo/mayor.json` |

## 4. الصور

الرسوم في `assets/illustrations/` رسوم أصلية للعرض. لاستبدالها بصور الجهة:

- **المشاريع والبلديات والإعلانات والاستشارات:** ضع الصورة في
  `assets/illustrations/` أو مجلد جديد تحت `assets/`، ثم غيّر الحقل `image` في السجل،
  مثل `"image": "photos/project-01.jpg"`.
- **الأخبار:** الحقل `image` بمسار كامل
  `assets/products/municipality/…`، والحقل `image_alt` لوصف الصورة. اتركه فارغًا إذا كانت
  الصورة زخرفية.
- **واجهة الرئيسية:** `assets/illustrations/hero.svg`. استبدل الملف بالاسم نفسه، أو
  عدّل مسار `url('illustrations/hero.svg')` في `templates/municipality.css`.
- **المقاس المقترح:** نسبة 16:9، بعرض 1280px على الأقل، بصيغة JPG أو WebP.

## 5. المحتوى

كل سجل يُكتب مرة واحدة ويظهر تلقائيًا في القوائم وصفحة التفاصيل وصفحة البلدية
والرئيسية والبحث.

| المحتوى | الملف | ملاحظات |
|---|---|---|
| البلديات التابعة | `municipalities.json` | `id` يبدأ بـ`m-`؛ تُنشأ صفحة `municipality-<id>.html` تلقائيًا |
| الخدمات | `services.json` | `task`: pay/request/report/inquire؛ `handoff_platform` يجب أن يطابق `label` في `settings.platforms` |
| الإعلانات | `notices.json` | `type` + التواريخ؛ الحالة تُحسب ولا تُكتب يدويًا |
| المشاريع | `projects.json` | `stage`: study/design/execution/completed |
| الاستشارات | `consultations.json` | عند الإغلاق أضف `outcome` لتظهر في «قلتم… وفعلنا» |
| الأخبار | `news.json` + `news-links.json` | الملف الثاني يربط كل خبر ببلدياته |
| اللوائح والبيانات المفتوحة | `resources.json` + الملفات في `assets/downloads/` | `kind`: guide/regulation/circular/dataset |
| المؤشرات وصوت المستفيد والتقارير | `transparency.json` | حدّث `assets/downloads/indicators.csv` معه |
| فئات البلاغات | `issues.json` | |
| الأسئلة، التواصل، الهيكل، الأمين، السياسات | `faq.json`، `contact.json`، `organization.json`، `mayor.json`، `privacy.json` | |

**الربط بالبلديات:** كل مشروع وإعلان واستشارة يحمل `municipality_ids`. أي
معرف غير موجود يوقف البناء برسالة واضحة، فلا تُنشر صفحة مكسورة.

**المرفقات:** أي مرفق فيه حقل `url` يصبح رابط تنزيل، وبدونه يظهر في القائمة فقط.

**التواريخ:** بصيغة `YYYY-MM-DD` دائمًا. التاريخ الهجري (أم القرى) يُولَّد تلقائيًا
إذا كان Node مثبتًا، أو يدويًا بالأمر:
`node .claude/skills/category-template-builder/scripts/build_hijri_map.mjs products/municipality/content/demo`

## 6. التحقق قبل النشر

```bash
python3 -B -m unittest tests.test_municipality_v1 tests.test_municipality_data
python3 scripts/check_locked_contract.py municipality --git
# فحص المتصفح (Chrome بمنفذ 9337):
node tests/browser-foundation.mjs municipality . /tmp/municipality-gate.json
```

## 7. التكامل مع نظام إدارة محتوى

القالب يُنتج موقعًا ثابتًا من ملفات JSON. للربط بنظام إدارة محتوى (CMS)، يصدّر
النظام السجلات بالصيغ نفسها إلى `content/demo/`، ثم يُعاد البناء. عقود الحقول
موثقة في `municipality-blueprint.md` (القسم 6)، ويتحقق منها
`templates/validator.py`.
