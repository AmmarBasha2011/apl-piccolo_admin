# مكتبة piccolo_admin للغة APL

مكتبة e2e للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `e2e`.

## التثبيت

```
عمار مكتبة تحميل piccolo_admin
```

أو من داخل مشروعك:

```apl
استورد e2e
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `e2e`، فلازم تكون متسطبة:

```
pip install piccolo_admin
```

## الكلمات اللي بتضيفها

**72 عنصراً عربياً** (الدوال: 67، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ي_2_ي_باجيس_CSV_مودال` | `e2e.pages.CSVModal` | دالة |
| `ي_2_ي_باجيس_CSV_مودال_كليك_دونلود` | `e2e.pages.CSVModal.click_download` | دالة |
| `ي_2_ي_باجيس_أضف_رو_باج` | `e2e.pages.AddRowPage` | دالة |
| `ي_2_ي_باجيس_أضف_رو_باج_أضف_اري_تشويك` | `e2e.pages.AddRowPage.add_array_choice` | دالة |
| `ي_2_ي_باجيس_أضف_رو_باج_أضف_اري_قيمة` | `e2e.pages.AddRowPage.add_array_value` | دالة |
| `ي_2_ي_باجيس_أضف_رو_باج_ريسيت` | `e2e.pages.AddRowPage.reset` | دالة |
| `ي_2_ي_باجيس_أضف_رو_باج_سوبميت_فورم` | `e2e.pages.AddRowPage.submit_form` | دالة |
| `ي_2_ي_باجيس_أضف_رو_باج_سيليكت_قيمة` | `e2e.pages.AddRowPage.select_value` | دالة |
| `ي_2_ي_باجيس_خطأ_قائمة` | `e2e.pages.ErrorList` | دالة |
| `ي_2_ي_باجيس_خطأ_قائمة_تشيك_خطأ` | `e2e.pages.ErrorList.check_error` | دالة |
| `ي_2_ي_باجيس_خطأ_قائمة_جلب_خطأ_عدد` | `e2e.pages.ErrorList.get_error_count` | دالة |
| `ي_2_ي_باجيس_رتّب_مودال` | `e2e.pages.SortModal` | دالة |
| `ي_2_ي_باجيس_رتّب_مودال_بوبولات_فورم` | `e2e.pages.SortModal.populate_form` | دالة |
| `ي_2_ي_باجيس_رتّب_مودال_جلب_رتّب_حسب_كولومن` | `e2e.pages.SortModal.get_sort_by_column` | دالة |
| `ي_2_ي_باجيس_رتّب_مودال_جلب_كولومن_عدد` | `e2e.pages.SortModal.get_column_count` | دالة |
| `ي_2_ي_باجيس_رتّب_مودال_سوبميت_فورم` | `e2e.pages.SortModal.submit_form` | دالة |
| `ي_2_ي_باجيس_رتّب_مودال_كليك_أضف_رتّب_كولومن_بوتون` | `e2e.pages.SortModal.click_add_sort_column_button` | دالة |
| `ي_2_ي_باجيس_رتّب_مودال_كليك_احذف_كولومن_بوتون` | `e2e.pages.SortModal.click_remove_column_button` | دالة |
| `ي_2_ي_باجيس_رو_ليستينج_باج` | `e2e.pages.RowListingPage` | دالة |
| `ي_2_ي_باجيس_رو_ليستينج_باج_افتح_رتّب_مودال` | `e2e.pages.RowListingPage.open_sort_modal` | دالة |
| `ي_2_ي_باجيس_رو_ليستينج_باج_افتح_صفّي_سيديبار` | `e2e.pages.RowListingPage.open_filter_sidebar` | دالة |
| `ي_2_ي_باجيس_رو_ليستينج_باج_ريسيت` | `e2e.pages.RowListingPage.reset` | دالة |
| `ي_2_ي_باجيس_رو_ليستينج_باج_شو_كسف_مودال` | `e2e.pages.RowListingPage.show_csv_modal` | دالة |
| `ي_2_ي_باجيس_صفّي_سيديبار` | `e2e.pages.FilterSidebar` | دالة |
| `ي_2_ي_باجيس_صفّي_سيديبار_جلب_طابق_سيليكتور` | `e2e.pages.FilterSidebar.get_match_selector` | دالة |
| `ي_2_ي_باجيس_صفّي_سيديبار_جلب_وبيراتور_سيليكتور` | `e2e.pages.FilterSidebar.get_operator_selector` | دالة |
| `ي_2_ي_باجيس_صفّي_سيديبار_جلب_ينبوت` | `e2e.pages.FilterSidebar.get_input` | دالة |
| `ي_2_ي_باجيس_صفّي_سيديبار_سوبميت_فورم` | `e2e.pages.FilterSidebar.submit_form` | دالة |
| `ي_2_ي_باجيس_فورم_باج` | `e2e.pages.FormPage` | دالة |
| `ي_2_ي_باجيس_فورم_باج_ريسيت` | `e2e.pages.FormPage.reset` | دالة |
| `ي_2_ي_باجيس_فورم_باج_سوبميت_فورم` | `e2e.pages.FormPage.submit_form` | دالة |
| `ي_2_ي_باجيس_لوجين_باج` | `e2e.pages.LoginPage` | دالة |
| `ي_2_ي_باجيس_لوجين_باج_ريسيت` | `e2e.pages.LoginPage.reset` | دالة |
| `ي_2_ي_باجيس_لوجين_باج_لوجين` | `e2e.pages.LoginPage.login` | دالة |
| `ي_2_ي_باجيس_ناف` | `e2e.pages.Nav` | دالة |
| `ي_2_ي_باجيس_ناف_لوجاوت` | `e2e.pages.Nav.logout` | دالة |
| `ي_2_ي_باجيس_هوم_باج` | `e2e.pages.HomePage` | دالة |
| `ي_2_ي_باجيس_هوم_باج_ريسيت` | `e2e.pages.HomePage.reset` | دالة |
| `ي_2_ي_باجيس_يديت_رو_باج` | `e2e.pages.EditRowPage` | دالة |
| `ي_2_ي_باجيس_يديت_رو_باج_احذف` | `e2e.pages.EditRowPage.delete` | دالة |
| `ي_2_ي_باجيس_يديت_رو_باج_افتح_أسقط_دون_مينو` | `e2e.pages.EditRowPage.open_drop_down_menu` | دالة |
| `ي_2_ي_باجيس_يديت_رو_باج_ريسيت` | `e2e.pages.EditRowPage.reset` | دالة |
| `ي_2_ي_باجيس_يديت_رو_باج_ساف` | `e2e.pages.EditRowPage.save` | دالة |
| `ي_2_ي_تيست_أضف_رو_تيست_أضف_رو` | `e2e.test_add_row.test_add_row` | دالة |
| `ي_2_ي_تيست_اري_كولومنس_تيست_أضف_اري_كولومنس` | `e2e.test_array_columns.test_add_array_columns` | دالة |
| `ي_2_ي_تيست_اري_كولومنس_تيست_اري_فارتشار_فاليداتيون` | `e2e.test_array_columns.test_array_varchar_validation` | دالة |
| `ي_2_ي_تيست_اري_كولومنس_تيست_اري_يميل_فاليداتيون` | `e2e.test_array_columns.test_array_email_validation` | دالة |
| `ي_2_ي_تيست_اري_كولومنس_تيست_اري_ينتيجير_فاليداتيون` | `e2e.test_array_columns.test_array_integer_validation` | دالة |
| `ي_2_ي_تيست_تاريخ_وقت_كولومنس_تيست_تاريخ_وقت_كولومنس` | `e2e.test_date_time_columns.test_date_time_columns` | دالة |
| `ي_2_ي_تيست_تشويسيس_تيست_تشويسيس` | `e2e.test_choices.test_choices` | دالة |
| `ي_2_ي_تيست_رتّب_كولومنس_تيست_أضف_رتّب_كولومن` | `e2e.test_sort_columns.test_add_sort_column` | دالة |
| `ي_2_ي_تيست_رتّب_كولومنس_تيست_رتّب_كولومنس` | `e2e.test_sort_columns.test_sort_columns` | دالة |
| `ي_2_ي_تيست_طابق_تيست_طابق` | `e2e.test_match.test_match` | دالة |
| `ي_2_ي_تيست_فورمس_تيست_كسف_فورم` | `e2e.test_forms.test_csv_form` | دالة |
| `ي_2_ي_تيست_فورمس_تيست_نولابل_فورم` | `e2e.test_forms.test_nullable_form` | دالة |
| `ي_2_ي_تيست_فورمس_تيست_يماج_فورم` | `e2e.test_forms.test_image_form` | دالة |
| `ي_2_ي_تيست_كسف_دونلود_تيست_كسف_دونلود` | `e2e.test_csv_download.test_csv_download` | دالة |
| `ي_2_ي_تيست_كوديجين_تيست_بولك_حدّث` | `e2e.test_codegen.test_bulk_update` | دالة |
| `ي_2_ي_تيست_كوديجين_تيست_رو_ليستينج_صفّي` | `e2e.test_codegen.test_row_listing_filter` | دالة |
| `ي_2_ي_تيست_كوديجين_تيست_كوستوم_فورم` | `e2e.test_codegen.test_custom_form` | دالة |
| `ي_2_ي_تيست_كوديجين_تيست_كوستوم_لينكس` | `e2e.test_codegen.test_custom_links` | دالة |
| `ي_2_ي_تيست_كونسترينتس_تيست_كونسترينتس` | `e2e.test_constraints.test_constraints` | دالة |
| `ي_2_ي_تيست_لوجاوت_تيست_لوجاوت` | `e2e.test_logout.test_logout` | دالة |
| `ي_2_ي_تيست_ملف_وبلود_تيست_ملف_وبلود` | `e2e.test_file_upload.test_file_upload` | دالة |
| `ي_2_ي_تيست_نول_كولومنس_تيست_أضف_نولابل_كولومنس` | `e2e.test_null_columns.test_add_nullable_columns` | دالة |
| `ي_2_ي_تيست_نول_كولومنس_تيست_نولابل_بولين_صفّي` | `e2e.test_null_columns.test_nullable_boolean_filter` | دالة |
| `ي_2_ي_تيست_وبيراتور_تيست_وبيراتور` | `e2e.test_operator.test_operator` | دالة |
| `ي_2_ي_باجيس_BASE_URL` | `e2e.pages.BASE_URL` | ثابت |
| `ي_2_ي_باجيس_باسورد` | `e2e.pages.PASSWORD` | ثابت |
| `ي_2_ي_باجيس_وسيرنام` | `e2e.pages.USERNAME` | ثابت |
| `ي_2_ي_تيست_رتّب_كولومنس_BASE_URL` | `e2e.test_sort_columns.BASE_URL` | ثابت |
| `ي_2_ي_تيست_فورمس_BASE_URL` | `e2e.test_forms.BASE_URL` | ثابت |
