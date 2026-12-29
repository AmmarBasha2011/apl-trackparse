Last updated: 2026-12-07

# مكتبة trackparse للغة APL

مكتبة trackparse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `trackparse`.

## التثبيت

```
عمار مكتبة تحميل trackparse
```

أو من داخل مشروعك:

```apl
استورد trackparse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `trackparse`، فلازم تكون متسطبة:

```
pip install trackparse
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 29، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تراكبارس_أنواع_أعلام` | `trackparse.types.Flags` | دالة |
| `تراكبارس_أنواع_أعلام_إلى_قاموس` | `trackparse.types.Flags.to_dict` | دالة |
| `تراكبارس_أنواع_أعلام_فروم_قاموس` | `trackparse.types.Flags.from_dict` | دالة |
| `تراكبارس_أنواع_ارتيست` | `trackparse.types.Artist` | دالة |
| `تراكبارس_أنواع_ارتيست_إلى_قاموس` | `trackparse.types.Artist.to_dict` | دالة |
| `تراكبارس_أنواع_ارتيست_فروم_قاموس` | `trackparse.types.Artist.from_dict` | دالة |
| `تراكبارس_أنواع_بارسيد_تراك` | `trackparse.types.ParsedTrack` | دالة |
| `تراكبارس_أنواع_بارسيد_تراك_إلى_قاموس` | `trackparse.types.ParsedTrack.to_dict` | دالة |
| `تراكبارس_أنواع_بارسيد_تراك_فروم_قاموس` | `trackparse.types.ParsedTrack.from_dict` | دالة |
| `تراكبارس_أنواع_بوسيتيون` | `trackparse.types.Position` | دالة |
| `تراكبارس_أنواع_بوسيتيون_إلى_قاموس` | `trackparse.types.Position.to_dict` | دالة |
| `تراكبارس_أنواع_بوسيتيون_فروم_قاموس` | `trackparse.types.Position.from_dict` | دالة |
| `تراكبارس_أنواع_تيميستامب` | `trackparse.types.Timestamp` | دالة |
| `تراكبارس_أنواع_تيميستامب_إلى_قاموس` | `trackparse.types.Timestamp.to_dict` | دالة |
| `تراكبارس_أنواع_تيميستامب_فروم_قاموس` | `trackparse.types.Timestamp.from_dict` | دالة |
| `تراكبارس_أنواع_جونك` | `trackparse.types.Junk` | دالة |
| `تراكبارس_أنواع_جونك_إلى_قاموس` | `trackparse.types.Junk.to_dict` | دالة |
| `تراكبارس_أنواع_جونك_فروم_قاموس` | `trackparse.types.Junk.from_dict` | دالة |
| `تراكبارس_أنواع_فيرسيون` | `trackparse.types.Version` | دالة |
| `تراكبارس_أنواع_فيرسيون_إلى_قاموس` | `trackparse.types.Version.to_dict` | دالة |
| `تراكبارس_أنواع_فيرسيون_فروم_قاموس` | `trackparse.types.Version.from_dict` | دالة |
| `تراكبارس_إنشاء_بارسير` | `trackparse.create_parser` | دالة |
| `تراكبارس_بارس` | `trackparse.parse` | دالة |
| `تراكبارس_بارس_ارتيستس` | `trackparse.parse_artists` | دالة |
| `تراكبارس_تراكليست_ابلي_يديتس` | `trackparse.tracklist.apply_edits` | دالة |
| `تراكبارس_تراكليست_بارس_تراكليست` | `trackparse.tracklist.parse_tracklist` | دالة |
| `تراكبارس_خيارات_بارس_خيارات` | `trackparse.options.ParseOptions` | دالة |
| `تراكبارس_خيارات_فورمات_خيارات` | `trackparse.options.FormatOptions` | دالة |
| `تراكبارس_خيارات_كيورد_خيارات` | `trackparse.options.KeywordOptions` | دالة |
| `تراكبارس_SPEC_فيرسيون` | `trackparse.SPEC_VERSION` | ثابت |
