# مكتبة kink للغة APL

مكتبة kink للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kink`.

## التثبيت

```
عمار مكتبة تحميل kink
```

أو من داخل مشروعك:

```apl
استورد kink
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kink`، فلازم تكون متسطبة:

```
pip install kink
```

## الكلمات اللي بتضيفها

**11 عنصراً عربياً** (الدوال: 11، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كينك_تيبينج_سوبورت_جلب_نوع_ارجس` | `kink.typing_support.get_type_args` | دالة |
| `كينك_تيبينج_سوبورت_جلب_وريجين_نوع` | `kink.typing_support.get_origin_type` | دالة |
| `كينك_تيبينج_سوبورت_هل_وبتيونال` | `kink.typing_support.is_optional` | دالة |
| `كينك_تيبينج_سوبورت_ونباك_وبتيونال` | `kink.typing_support.unpack_optional` | دالة |
| `كينك_كونتينير_كونتينير` | `kink.container.Container` | دالة |
| `كينك_كونتينير_كونتينير_أضف_الياس` | `kink.container.Container.add_alias` | دالة |
| `كينك_كونتينير_كونتينير_امسح_ذاكرة_مؤقتة` | `kink.container.Container.clear_cache` | دالة |
| `كينك_يرورس_ريسولفير_خطأ_ريسولفير_خطأ` | `kink.errors.resolver_error.ResolverError` | دالة |
| `كينك_يرورس_سيرفيك_خطأ_سيرفيك_خطأ` | `kink.errors.service_error.ServiceError` | دالة |
| `كينك_يرورس_كونينير_خطأ_كونتينير_خطأ` | `kink.errors.conainer_error.ContainerError` | دالة |
| `كينك_يرورس_يكسيكوتيون_خطأ_يكسيكوتيون_خطأ` | `kink.errors.execution_error.ExecutionError` | دالة |
