# فائدة الصفحة وتقييم الخدمة

## الاستخدام

- page-feedback في index.html وservices.html وnews.html وabout.html.
- service-rating في صفحات تفاصيل الخدمات الست.
- المعاينات: final/s-components/page-feedback/showcases/index.html وfinal/s-components/service-rating/showcases/index.html. تعرض مثالًا حيًا وكل الحالات المرسومة للديسكتوب والجوال بالعربية والإنجليزية، والأرقام فيها بيانات توضيحية معلنة. لكل حالة تبويب Code فيه HTML جاهز للنسخ. آخر مثالين في كل صفحة، بالعربية ثم الإنجليزية: قسم واحد بكود واحد يشمل كل الحالات والديسكتوب والجوال.

لإضافة الإحصاءات إلى سجل الصفحة: `feedback_statistics: {"count": 100, "percentage": 80}`؛ ولسجل الخدمة: `feedback_statistics: {"count": 1544, "average": 3.9}`. تُغذّى من مصدر موثوق عند نشر القالب، ولا تُزاد محليًا بعد المعاينة. المثالان ليسا إحصاءات المستخدمين الفعلية.

يُعاد البناء بأمر `python3 scripts/build_site.py`، وتُجدد المعاينات بأمر `python3 scripts/build_feedback_showcases.py`.

## الربط

ملف styles/composites/feedback.js يهيئ كل نسخة بشكل مستقل. بعد تحميله، اربط عنصر المكوّن بمعالج `PlatformFeedback.setSubmitHandler(element, async payload => ...)` يعيد true بعد تأكيد الخادم فقط. عند الرفض أو الخطأ تبقى المدخلات متاحة لإعادة المحاولة. لا ينفذ القالب طلب شبكة أو تخزينًا تلقائيًا. عقد كل مكوّن يوثق payload والحالات.

## المصادر

- مرجع التغذية الراجعة: https://www.figma.com/design/AKjbakcYwBQsjzG64o5CTT/ — مجموعتا Feedback - Desktop وFeedback - Mobile، 16 حالة. حلّ محل موقع جامعة الملك خالد في الأسباب والشكل.
- مرجع تقييم الخدمة: https://www.figma.com/design/Yk7084H4fBdTATEY5MeIoC/?node-id=1-4 — 12 حالة. القيم والفروق المقصودة في analysis.md لكل مكوّن.
- الإرشادات: https://design.dga.gov.sa/guidelines/templates/rating-section — سؤال تقييم الخدمة والنجوم، تأكيد النجاح بعد الإرسال، وترتيب الأزرار أسفل النص على الجوال.
- قالب المعاينة الرسمي: https://design.dga.gov.sa/templates/rating.

## التحقق

tests/browser-feedback-cases.mjs يغطي 320 و430 و768 و1440 في RTL وLTR، والتحقق من السبب والنجوم، الانتظار والفشل والنجاح وإعادة المحاولة، المعاينة المحلية، النسخ المتعددة، وعدم تشغيل JavaScript. نتائج التنفيذ في feedback-components-result.json.


## تصحيح حالات عناصر الإدخال

Radio أصبح مكوّنًا أساسيًا منفذًا في final/components/radio، ويُستخدم في خيارات الجنس داخل Page Feedback. أزيل accent-color والتنسيق المحلي الذي كان يتجاوز مكونات Radio وCheckbox. اختبار tests/browser-radio-cases.mjs يفحص الألوان والأبعاد والتحويم والضغط والتركيز والتعطيل والاختيار الحصري بالمؤشر ولوحة المفاتيح في RTL وLTR.
