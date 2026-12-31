# page-feedback

يُركّب عبر scripts/feedback_markup.py باستخدام Button وTextarea وText Input وLink وCheckbox وRadio. القيم كلها من Figma، والتفاصيل والفروق المقصودة في analysis.md.

قالب HTML مستقل، وCSS خاص بالمكوّن مع styles/composites/feedback.css، وسلوك مشترك في styles/composites/feedback.js. لكل نسخة معرف فريد وsubject مستقل، ويمكن عرض أكثر من نسخة في الصفحة. يتبع تخطيط الجوال عرض القسم نفسه (أقل من 768px) وليس عرض النافذة، فلا تضعه داخل عنصر يأخذ عرضه من محتواه.

الحالات: default وopen (بعد «نعم» أو «لا») وpending وerror وsubmitted، وتحملها `data-state` للحالات المرسومة. الأسباب الأربعة تتبدل حسب الإجابة، ويمكن اختيار أكثر من سبب، ويلزم سبب واحد على الأقل. الجنس اختياري ولا خيار محدد عند الفتح؛ خيار «أفضّل ألا أقول» يظهر في الجوال فقط.

الإغلاق وEscape يعيدان التركيز إلى زر الفتح. الانتقال بين الحالات 300ms، ويتوقف مع prefers-reduced-motion.

لا توجد إحصاءات مصطنعة: count مع percentage اختيارية. لا تخزين محلي ولا إرسال افتراضي. بعد تحميل الصفحة، استخدم `PlatformFeedback.setSubmitHandler(element, async payload => ...)` لربط الخادم؛ يجب إعادة true فقط عند تأكيد نجاح الخادم، وأي فشل يحتفظ بالمدخلات ويسمح بإعادة المحاولة. تُرسل kind وsubject وcomment وuseful وreasons وgender. قيم reasons فهارس من 0 إلى 3 لكل إجابة، وgender تساوي unspecified إذا لم يُحدد خيار.

قبل الربط يظهر تنبيه «معاينة محلية»، والنتيجة لا تدّعي الإرسال. بعد الربط يُحذف التنبيه لأن Figma لا يضع ملاحظة في هذا القسم. عدم تشغيل JavaScript يعرض رسالة واضحة ويخفي أزرار الفتح. على الخادم مسؤولية التحقق من البيانات والصلاحيات وتكرار التقييم. الاستدعاء idempotent عبر PlatformFeedback.init(container).

معاملات render_feedback: `state` و`score` و`comment` ترسم القسم في حالة محددة، و`lang` تقبل ar أو en، و`connected=True` تحذف التنبيه ولا تُستخدم إلا مع معالج إرسال.
