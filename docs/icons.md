# قاعدة الأيقونات

## المعمول به الآن (مؤقت)

1. كل أيقونة تُصدَّر SVG من ملف Figma الذي تظهر فيه، قالبًا كان أو مكوّنًا، بالاسم والخصائص والمقاس المذكورة هناك (مثل `square-lock-password`، Style=Stroke، Type=Rounded، ‏24).
2. لا تُرسم أيقونة يدويًا ولا تُستبدل بشبيهة. إذا تعذر التصدير تبقى الحالية وتُسجل في القائمة أدناه.
3. اللون من المكوّن: `currentColor` في SVG المضمن.
4. ملفات المكوّنات المرجعية: `2s7FFpf7MGmgIErl8gPIPI` (Components Library). أيقونات المكوّنات فيه كلها Style=Stroke، Type=Rounded.
5. `final/icons/<الاسم>-<المقاس>.svg` يحفظ تصدير Figma لكل أيقونة مضمنة، و`scripts/icons.py` يضمّنها: `icon('arrow-right-02', 24)`.
6. تحمل الأيقونة المضمنة اسمها ونوعها، لأن التحويل اللاحق يعتمد عليهما:

```html
<svg data-icon="arrow-right-02" data-icon-type="stroke-rounded" viewBox="0 0 24 24" fill="none" aria-hidden="true">…</svg>
```

`data-icon-type="stroke"` تعني أن ملف Figma لا يذكر Type للأيقونة.

الأيقونات التي تبدأ بـ`feedback-` من مكوّن Feedback Icon، والتي تبدأ بـ`checkbox-` من مكوّن Checkbox في Figma، وليست من Hugeicons.

`tests/test_icons.py` يرفض أي أيقونة موسومة يختلف رسمها عن ملفها، وأي ملف غير مستخدم.

## لاحقًا (بطلب صريح فقط)

استخدام Hugeicons نفسه بالخصائص المذكورة في Figma:
`<i class="hgi hgi-stroke hgi-rounded hgi-square-lock-password"></i>`

## الأرشيف

`archive/icons-library/` تصدير ملف أيقونات DGA. لا تؤخذ منه أيقونة: أسماؤه مطابقة لكن رسومه ليست Stroke Rounded.

## أيقونات المكوّنات

| المكوّن | الأيقونات |
|---|---|
| accordion, accordion-new | `arrow-down-01` |
| avatar | `user` |
| breadcrumb | `arrow-right-01` |
| button | `arrow-right-02`, `add-circle`, `folder-library` |
| card | `user`, `arrow-down-01` |
| checkbox | `checkbox-checkmark`, `checkbox-indeterminate` |
| code-snippet | `copy-01`, `arrow-down-01` |
| dga-links | `link-04` |
| file-upload | `file-upload`, `multiplication-sign`, `feedback-success-check-container`, `feedback-error-exclamation-container` |
| floating-button | `plus-sign` |
| inline-alert | `help-circle`, `alert-02`, `tick-02`, `multiplication-sign` |
| input-affix | `award-05`, `arrow-down-01` |
| list | `checkmark-circle-02` |
| nav-drawer (الرابط الخارجي) | `link-square-02` |
| notification-toast | `information-circle`, `alert-02`, `alert-circle`, `checkmark-circle-02`, `multiplication-sign` |
| pagination | `arrow-left-01`, `arrow-right-01`, `tick-02` |
| progress-indicator | `tick-02` |
| text-input | `help-circle`, `search-01` |
| search-box, slider | `feedback-neutral-question-icon-only` |
| switch | `feedback-error-exclamation-icon-only` |
| tab | `home-05` |
| tag | `alert-02` |

بقية المكوّنات أيقوناتها من تصدير Figma سابق، وتبقى كما هي دون وسم.

## أيقونات القوالب

الاسم والخصائص كما هي مذكورة في ملف كل قالب. «غير مذكور» تعني أن ملف Figma لا يذكر Type للأيقونة. الأيقونات الآتية من المكوّنات داخل القوالب ليست هنا.

### عن الجهة (`about-entity`)

| الملف | الاسم في Figma | Style | Type | المقاس |
|---|---|---|---|---|
| `about` | `information-diamond` | Stroke | Rounded | 24 |
| `structure` | `hierarchy-square-02` | Stroke | Rounded | 24 |
| `strategy` | `strategy` | Stroke | Rounded | 24 |
| `budget` | `money-04` | Stroke | Rounded | 24 |
| `tenders` | `validation-approval` | Stroke | Rounded | 24 |
| `participation` | `user-group` | Stroke | Rounded | 24 |
| `partners` | `city-02` | Stroke | Rounded | 24 |
| `sustainability` | `plant-01` | Stroke | Rounded | 24 |
| `careers` | `briefcase-06` | Stroke | Rounded | 24 |
| `news` | `news-01` | Stroke | Rounded | 24 |
| `contact` | `contact-02` | Stroke | Rounded | 24 |

### المشاركة الإلكترونية (`e-participation`)

| الملف | الاسم في Figma | Style | Type | المقاس |
|---|---|---|---|---|
| `users` | `user-group` | Stroke | Rounded | 28 |
| `visits` | `view` | Stroke | Rounded | 28 |
| `page-views` | `web-design-01` | Stroke | Rounded | 28 |
| `bounce` | `bounce-right` | Stroke | Rounded | 28 |
| `satisfaction` | `user-star-01` | Stroke | Rounded | 28 |
| `completion` | `star` | Stroke | Rounded | 28 |
| `digital` | `percent` | Stroke | Rounded | 28 |
| `transactions` | `money-exchange-01` | Stroke | Rounded | 28 |
| `x` | `new-twitter` | Stroke | Rounded | 24 |
| `youtube` | `youtube` | Stroke | Rounded | 24 |
| `facebook` | `facebook-02` | Stroke | Rounded | 24 |
| `snapchat` | `snapchat` | Stroke | Rounded | 24 |
| `linkedin` | `linkedin-02` | Stroke | Rounded | 24 |
| `instagram` | `instagram` | Stroke | Rounded | 24 |

### رحلات الحياة (`life-journeys`)

| الملف | الاسم في Figma | Style | Type | المقاس |
|---|---|---|---|---|
| `user` | `user` | Stroke | Rounded | 24 |
| `clock` | `clock-01` | Stroke | Rounded | 24 |
| `computer-phone` | `computer-phone-sync` | Stroke | Rounded | 24 |
| `riyal` | `riyal-circular` | Stroke | Rounded | 24 |
| `call` | `call` | Stroke | Rounded | 24 |
| `mail` | `mail-01` | Stroke | Rounded | 24 |
| `add-circle` | `add-circle` | Stroke | Rounded | 24 |
| `check-circle-24` | `checkmark-circle-02` | Stroke | Rounded | 24 |
| `external` | `link-square-02` | Stroke | Rounded | 20 |
| `info-circle` | `information-circle` | Stroke | Rounded | 16 |
| `license` | `license` | Stroke | غير مذكور | 24 |
| `check-circle` | `checkmark-circle-02` | Stroke | غير مذكور | 16 |
| `link` | `link-04` | Stroke | غير مذكور | 20 |
| `help-circle` | `help-circle` | Stroke | غير مذكور | 20 |
| `arrow` | `arrow-right-02` | Stroke | غير مذكور | 20 |
| `cursor-brand`, `cursor-info` | `cursor-magic-selection-01` | Stroke | غير مذكور | 28 |
| `view-brand`, `view-info` | `view` | Stroke | غير مذكور | 28 |
| `file-verified-brand`, `file-verified-info` | `file-verified` | Stroke | غير مذكور | 28 |
| `stat-hand` | `give-blood` | Stroke | غير مذكور | 28 |
| `stat-star` | `star` | Stroke | غير مذكور | 28 |
| `stat-plus` | `add-01` | Stroke | غير مذكور | 28 |
| `stat-users` | `user-group` | Stroke | غير مذكور | 28 |
| `nav-cloud` | `cloud` | Stroke | غير مذكور | 24 |
| `nav-calendar` | `calendar-04` | Stroke | غير مذكور | 24 |
| `nav-time` | `time-02` | Stroke | غير مذكور | 24 |
| `nav-location` | `location-01` | Stroke | غير مذكور | 24 |
| `nav-view` | `view` | Stroke | غير مذكور | 20 |
| `nav-zoom-in` | `zoom-in-area` | Stroke | غير مذكور | 20 |
| `nav-zoom-out` | `zoom-out-area` | Stroke | غير مذكور | 20 |
| `nav-mic` | `mic-01` | Stroke | غير مذكور | 20 |
| `diagram-service` | `cancel-circle` | Bulk | Rounded | 20 |
| `calendar` | `غير متاح` | Stroke | Standard | 24 |

سهما صف الشركاء مضمنان في الصفحة الرئيسية: `arrow-right-01` و`arrow-left-01`، Style=Stroke، Type غير مذكور، 24.

أيقونة `calendar`: المكوّن الأصلي في Figma بلا اسم (يظهر فقط `Style=Stroke, Type=Standard`)، فيُحدد اسمها عند التحويل إلى Hugeicons.

رسوم وشعارات، وليست أيقونات: `ai-year`, `badge-app-gallery`, `badge-app-store`, `badge-google-play`, `diagram-current`, `diagram-target`, `mada`, `stc-pay`.

### صفحة المحتوى (`content-page`)

لا ملفات أيقونات خاصة بالقالب. أيقوناته في Figma هي أيقونات المكوّنات نفسها، وطابق تصديرها الملفات المحفوظة: `link-04` ‏(20)، `checkmark-circle-02` ‏(16)، `arrow-right-01` ‏(16)، كلها Style=Stroke، Type=Rounded.

### صفحة البحث (`search-page`)

لا ملفات أيقونات خاصة بالقالب. أيقونتا زر الترتيب صُدّرتا من ملف القالب إلى `final/icons/`، وبقية الأيقونات من المكوّنات:

| الأيقونة | Style | Type | المقاس | الموضع |
|---|---|---|---|---|
| `sorting-05` | Stroke | Rounded | 24 | قبل الترتيب |
| `sort-by-down-02` | Stroke | Rounded | 24 | ترتيب تصاعدي |

أيقونة الترتيب التنازلي `sort-by-up-02` موجودة في ملف القالب داخل صورة فقط ولا يمكن تصديرها. يُعرض بدلًا منها `sort-by-down-02` مقلوبة عموديًا في CSS (اعتُمد 2027-01-02) إلى أن تُستخدم مكتبة الموقع.

### صفحة الخطأ (`page-not-found`)

لا ملفات أيقونات خاصة بالقالب. الأيقونات الزخرفية حول الرقم 404 صُدّرت من ملف القالب إلى `final/icons/`. لون المقاس 24 هو `--gray-400` ولون المقاس 16 هو `--gray-300`:

| الأيقونة | Style | Type | المقاس |
|---|---|---|---|
| `alert-02` | Stroke | Rounded | 16 |
| `cancel-01` | Stroke | Rounded | 16، 24 |
| `cancel-02` | Stroke | Rounded | 16، 24 |
| `cancel-circle` | Stroke | Rounded | 16، 24 |
| `cancel-square` | Stroke | Rounded | 24 |
| `search-remove` | Stroke | Rounded | 16، 24 |
| `unavailable` | Stroke | Rounded | 16، 24 |

### خريطة الموقع (`site-map`)

لا ملفات أيقونات خاصة بالقالب. النقاط أمام الروابط علامات قائمة وليست أيقونات. دليل القالب في Figma يطلب `link-square-02` ‏(Stroke، Rounded) بعد كل رابط خارجي، وتُعرض بمقاس 16 من `final/icons/link-square-02-20.svg`.

### الأسئلة الشائعة (`faq-page`)

لا ملفات أيقونات خاصة بالقالب. أيقونة بطاقة التواصل صُدّرت من ملف القالب إلى `final/icons/`، وبقية الأيقونات من المكوّنات:

| الأيقونة | Style | Type | المقاس |
|---|---|---|---|
| `mail-02` | Stroke | Rounded | 24 |

### النموذج (`form-page`)

لا ملفات أيقونات خاصة بالقالب. أيقونتا الحقل صُدّرتا من ملف القالب إلى `final/icons/`، وبقية الأيقونات من المكوّنات. `search-01` تُعرض بمقاس 20 من `final/icons/search-01-24.svg`:

| الأيقونة | Style | Type | المقاس |
|---|---|---|---|
| `search-01` | Stroke | Rounded | 24 |
| `help-circle` | Stroke | غير مذكور | 16 |

### المساعدة والدعم (`help-support`)

لا ملفات أيقونات خاصة بالقالب. أيقونات البطاقات من `final/icons/`؛ `message-question` صُدّرت من ملف القالب، و`mail-02` فيه هي نفسها الموجودة:

| الأيقونة | Style | Type | المقاس |
|---|---|---|---|
| `mail-02` | Stroke | Rounded | 24 |
| `message-question` | Stroke | Rounded | 24 |

### تواصل معنا (`contact-us`)

لا ملفات أيقونات خاصة بالقالب. الأيقونات السبع الأولى صُدّرت من ملف القالب إلى `final/icons/`، والبقية موجودة من قبل. الفاكس يستخدم أيقونة البريد كما في Figma:

| الأيقونة | Style | Type | المقاس |
|---|---|---|---|
| `call` | Stroke | Rounded | 24 |
| `message-02` | Stroke | Rounded | 24 |
| `mail-01` | Stroke | Rounded | 24 |
| `location-01` | Stroke | Rounded | 24 |
| `new-twitter` | Stroke | Rounded | 20 |
| `linkedin-02` | Stroke | Rounded | 20 |
| `instagram` | Stroke | Rounded | 20 |
| `copy-01` | Stroke | Rounded | 20 |
| `link-04` | Stroke | Rounded | 20 |
| `arrow-down-01` | Stroke | Rounded | 20 |

`tick-02` ‏(20) ليست في القالب: تظهر ثانيتين بعد النسخ، وهي إضافة منا.

### قسم التغذية الراجعة (`feedback-section`)

لا ملفات أيقونات خاصة بالقالب ولا أيقونات جديدة. أيقونات القسم من مكوّن Page Feedback، وأيقونات صفحة المثال من قالب تواصل معنا والإطار المشترك.

شعار، وليس أيقونة: `dga-registered` (شارة التسجيل في فوتر صفحة المثال).

### صفحة الخدمة (`service-page`)

لا ملفات أيقونات خاصة بالقالب. `clock-01` و`computer-phone-sync` و`riyal-circular` و`checkmark-circle-02` و`play` صُدّرت من ملف القالب إلى `final/icons/`، والبقية موجودة من قبل. الملف لا يذكر نوع `play`، ورسمها مصمت بزوايا حادة:

| الأيقونة | Style | Type | المقاس |
|---|---|---|---|
| `user` | Stroke | Rounded | 24 |
| `clock-01` | Stroke | Rounded | 24 |
| `computer-phone-sync` | Stroke | Rounded | 24 |
| `riyal-circular` | Stroke | Rounded | 24 |
| `call` | Stroke | Rounded | 24 |
| `mail-01` | Stroke | Rounded | 24 |
| `checkmark-circle-02` | Stroke | Rounded | 24 |
| `link-04` | Stroke | Rounded | 20 |
| `link-square-02` | Stroke | Rounded | 20 |
| `play` | Solid | Sharp | 24 |

شعارات، وليست أيقونات: شعارات الدفع والمتاجر من `life-journeys/assets`.

### الصفحة الرئيسية (`home-page`)

صُدّرت كلها من ملف القالب. ما ينتهي بـ`-dark` هو الأيقونة نفسها للفوتر الرمادي، وما ينتهي بـ`-white` للزر المحدد:

| الملف | الاسم في Figma | Style | Type | المقاس |
|---|---|---|---|---|
| `header-search`, `header-search-white` | `search-01` | Stroke | غير مذكور | 24 |
| `header-user` | `user` | Stroke | غير مذكور | 24 |
| `header-translate` | غير مذكور | Stroke | غير مذكور | 24 |
| `header-chevron` | `arrow-down-01` | Stroke | غير مذكور | 20 |
| `close` | `multiplication-sign` | Stroke | غير مذكور | 20 |
| `plus` | `plus-sign` | Stroke | غير مذكور | 18 |
| `footer-x`, `footer-x-dark` | `new-twitter` | Stroke | غير مذكور | 20 |
| `footer-linkedin`, `footer-linkedin-dark` | غير مذكور | Stroke | غير مذكور | 20 |
| `footer-instagram`, `footer-instagram-dark` | غير مذكور | Stroke | غير مذكور | 20 |
| `footer-sign`, `footer-sign-dark` | غير مذكور | Stroke | غير مذكور | 20 |
| `footer-search-add`, `footer-search-add-dark` | `search-add` | Stroke | غير مذكور | 20 |
| `footer-view`, `footer-view-dark` | `view` | Stroke | غير مذكور | 20 |
| `footer-megaphone` | `megaphone-02` | Stroke | غير مذكور | 20 |

الأسماء غير المذكورة لها نظائر في الإطار المشترك (`_shared`)، فتُؤخذ منها عند التحويل إلى Hugeicons.

شعار، وليس أيقونة: `ai-year`, `ai-year-color` (عام الذكاء الاصطناعي، أبيض وملون).

### الإطار المشترك (`_shared`)

| الملف | الاسم في Figma | Style | Type | المقاس |
|---|---|---|---|---|
| `header-search` | `search-01` | Stroke | Rounded | 24 |
| `header-translate` | `translation` | Stroke | Rounded | 24 |
| `header-user` | `user` | Stroke | Rounded | 24 |
| `chevron`, `chevron-white` | `arrow-down-01` | Stroke | Rounded | 20 |
| `footer-x` | `new-twitter` | Stroke | Rounded | 20 |
| `footer-linkedin` | `linkedin-02` | Stroke | Rounded | 20 |
| `footer-instagram` | `instagram` | Stroke | Rounded | 20 |
| `footer-sign` | `sign-language-c` | Stroke | Rounded | 20 |
| `footer-search-add` | `search-add` | Stroke | Rounded | 20 |
| `footer-view` | `view` | Stroke | Rounded | 20 |

شعار، وليس أيقونة: `palm`.

## استبدال معتمد

أيقونة الرابط الخارجي في `nav-drawer` مخفية في Figma واسمها `old-link-external-02`. اعتُمد بدلًا منها `link-square-02` ‏(Stroke، Rounded) المصدّرة من قالب رحلات الحياة، وتُعرض بمقاس 16.
