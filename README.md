# JURIS-VET DZ

فهرس عام ثنائي اللغة للنصوص القانونية والتنظيمية المتعلقة بالتكوين والتعليم المهنيين في الجزائر. الإصدار الأساسي **0.4.5** مع تحديث الرصد في 30 ديسمبر 2026 يضم 100 سجل، منها عشرون سجلًا مستمدًا من [MFEP_DZ](https://github.com/scientifica007/MFEP_DZ/tree/dd23918d9ac920c93da729eb391e2c975cf853d6)، وثمانون سجلًا عن التربص والتفتيش والتمهين وتنظيم مؤسسات التكوين ومديريات الولايات والامتحانات والشهادات. وتبقى قائمة الاكتشاف منفصلة عن السجلات المفهرسة.

- [الفهرس CSV](data/index.csv) · [الفهرس JSON](data/index.json) · [قائمة الاكتشاف](data/discovery.json).
- [منهج التحقق وسياسة النشر](docs/PUBLICATION.md) · [فهرس مواد التفتيش والتربص](docs/INSPECTION-REFERENCES.md) · [تنظيم المفتشية ومديريات الولايات](docs/GOVERNANCE-REFERENCES.md) · [تنظيم المراكز والمعاهد](docs/INSTITUTION-REFERENCES.md) · [توجيه المتمهن وتأطيره وإيواؤه](docs/APPRENTICESHIP-REFERENCES.md) · [الامتحانات والشهادات](docs/EXAMS-REFERENCES.md).

للبحث محليًا دون مكتبات إضافية، نزّل المستودع واستخدم Python 3:

```bash
python3 tools/search.py '08-07'
python3 tools/search.py 'formation continue'
python3 tools/search.py 'التمهين'
```

يعرض الفهرس بيانات النص وروابط الجريدة الرسمية بالعربية والفرنسية عند توفرها. حالات السريان قد تكون موروثة أو غير متحققة؛ وعند توثيق الإلغاء يشار إلى تاريخه. يُرجع إلى النص المنشور وإلى تعديلاته وأحكامه الانتقالية قبل تطبيق حكم على واقعة بعينها. لا يتضمن هذا المستودع متون النصوص أو ملفات PDF أو مراسلات أو بيانات شخصية.

- [اعتماد المؤسسات الخاصة وفتحها ورقابتها والامتحانات](docs/PRIVATE-ESTABLISHMENT-REFERENCES.md).

- [المراكز المتخصصة: التنظيم والمقاطعات والتكييف البيداغوجي](docs/SPECIAL-NEEDS-REFERENCES.md).

- [تصنيف المراكز والمعاهد وشروط المناصب العليا](docs/CLASSIFICATION-REFERENCES.md).

- [معاهد التعليم المهني: القانون الأساسي وتصنيف المناصب](docs/IEP-REFERENCES.md).

- [شهادات التعليم المهني وتنظيم معاهده](docs/IEP-DIPLOMAS-REFERENCES.md).

- [القانون الأساسي وتصنيف معهد التكوين والتعليم المهنيين (IFEP)](docs/IFEP-REFERENCES.md).

- [المعهد الوطني INFEP وتعديل قانونه الأساسي](docs/INFEP-REFERENCES.md).

- [تصديق البرامج وتقويم المكاسب المهنية](docs/HOMOLOGATION-REFERENCES.md).

- [إنشاء مراكز التكوين والتمهين وتتميم قائمتها](docs/CFPA-CREATION-REFERENCES.md).
