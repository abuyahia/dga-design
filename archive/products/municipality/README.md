# Municipality Website Product

منتج مستقل لموقع أمانة أو بلدية قابل للتهيئة، مبني فوق Foundation والغلاف الحكومي المشترك دون تعديله. هوية **أمانة منطقة الأفق** وجميع بلدياتها وخدماتها وإعلاناتها ومشاريعها خيالية ولا تمثل جهة حكومية فعلية.

## Build

```bash
python3 scripts/build_site.py --product municipality
```

يكتب الناتج في `dist/products/municipality/`. لا يقرأ المنتج أي قالب أو أصل من `products/ministry/` أو `products/authority/`.

## Validation

```bash
python3 -B -m unittest tests.test_municipality_v1 tests.test_municipality_data
python3 scripts/check_locked_contract.py municipality --git
node .claude/skills/category-template-builder/scripts/build_hijri_map.mjs products/municipality/content/demo  # after editing dates
```

## Documents

- `municipality-reference-research.md` — البحث المقارن والقياس العالمي (`research/`).
- `municipality-blueprint.md` — نطاق المنتج ومواصفات الصفحات (المرجع المعتمد).
- `municipality-demo-organization.md` — الجهة والمحتوى التجريبيان.
- `municipality-existing-vs-new.md` — استراتيجية إعادة الاستخدام.
- `municipality-v1-build-plan.md` — حزم التنفيذ وسجل الانحرافات.
- `municipality-v1-qa.md` — نتيجة الفحص النهائي.
- `CUSTOMIZATION.md` — دليل تخصيص الجهة والتحويل إلى الإنتاج (للعميل).

الملف الافتراضي `regional`؛ الملف `city` يعيد ترتيب الرئيسية والتنقل فقط.
