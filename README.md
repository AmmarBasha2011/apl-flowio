# مكتبة flowio للغة APL

مكتبة flowio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flowio`.

## التثبيت

```
عمار مكتبة تحميل flowio
```

أو من داخل مشروعك:

```apl
استورد flowio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flowio`، فلازم تكون متسطبة:

```
pip install FlowIO
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 10، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلويو_فلوداتا_فلو_بيانات` | `flowio.flowdata.FlowData` | دالة |
| `فلويو_فلوداتا_فلو_بيانات_اس_اري` | `flowio.flowdata.FlowData.as_array` | دالة |
| `فلويو_فلوداتا_فلو_بيانات_اكتب_فكس` | `flowio.flowdata.FlowData.write_fcs` | دالة |
| `فلويو_وتيلس_اقرأ_مولتيبل_بيانات_سيتس` | `flowio.utils.read_multiple_data_sets` | دالة |
| `فلويو_يكسيبتيونس_FCS_بارسينج_خطأ` | `flowio.exceptions.FCSParsingError` | دالة |
| `فلويو_يكسيبتيونس_بن_E_وارنينج` | `flowio.exceptions.PnEWarning` | دالة |
| `فلويو_يكسيبتيونس_بيانات_وفسيت_ديسكريبانسي_خطأ` | `flowio.exceptions.DataOffsetDiscrepancyError` | دالة |
| `فلويو_يكسيبتيونس_فلو_IO_استثناء` | `flowio.exceptions.FlowIOException` | دالة |
| `فلويو_يكسيبتيونس_فلو_IO_وارنينج` | `flowio.exceptions.FlowIOWarning` | دالة |
| `فلويو_يكسيبتيونس_مولتيبل_بيانات_سيتس_خطأ` | `flowio.exceptions.MultipleDataSetsError` | دالة |
