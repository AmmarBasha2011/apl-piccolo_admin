"""مولّد تلقائياً — مكتبة piccolo_admin لـ APL.

مكتبة e2e للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية e2e، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PICCOLO_ADMIN_FUNCS = {
    "ي_2_ي_باجيس_CSV_مودال": "e2e.pages.CSVModal",
    "ي_2_ي_باجيس_CSV_مودال_كليك_دونلود": "e2e.pages.CSVModal.click_download",
    "ي_2_ي_باجيس_أضف_رو_باج": "e2e.pages.AddRowPage",
    "ي_2_ي_باجيس_أضف_رو_باج_أضف_اري_تشويك": "e2e.pages.AddRowPage.add_array_choice",
    "ي_2_ي_باجيس_أضف_رو_باج_أضف_اري_قيمة": "e2e.pages.AddRowPage.add_array_value",
    "ي_2_ي_باجيس_أضف_رو_باج_ريسيت": "e2e.pages.AddRowPage.reset",
    "ي_2_ي_باجيس_أضف_رو_باج_سوبميت_فورم": "e2e.pages.AddRowPage.submit_form",
    "ي_2_ي_باجيس_أضف_رو_باج_سيليكت_قيمة": "e2e.pages.AddRowPage.select_value",
    "ي_2_ي_باجيس_خطأ_قائمة": "e2e.pages.ErrorList",
    "ي_2_ي_باجيس_خطأ_قائمة_تشيك_خطأ": "e2e.pages.ErrorList.check_error",
    "ي_2_ي_باجيس_خطأ_قائمة_جلب_خطأ_عدد": "e2e.pages.ErrorList.get_error_count",
    "ي_2_ي_باجيس_رتّب_مودال": "e2e.pages.SortModal",
    "ي_2_ي_باجيس_رتّب_مودال_بوبولات_فورم": "e2e.pages.SortModal.populate_form",
    "ي_2_ي_باجيس_رتّب_مودال_جلب_رتّب_حسب_كولومن": "e2e.pages.SortModal.get_sort_by_column",
    "ي_2_ي_باجيس_رتّب_مودال_جلب_كولومن_عدد": "e2e.pages.SortModal.get_column_count",
    "ي_2_ي_باجيس_رتّب_مودال_سوبميت_فورم": "e2e.pages.SortModal.submit_form",
    "ي_2_ي_باجيس_رتّب_مودال_كليك_أضف_رتّب_كولومن_بوتون": "e2e.pages.SortModal.click_add_sort_column_button",
    "ي_2_ي_باجيس_رتّب_مودال_كليك_احذف_كولومن_بوتون": "e2e.pages.SortModal.click_remove_column_button",
    "ي_2_ي_باجيس_رو_ليستينج_باج": "e2e.pages.RowListingPage",
    "ي_2_ي_باجيس_رو_ليستينج_باج_افتح_رتّب_مودال": "e2e.pages.RowListingPage.open_sort_modal",
    "ي_2_ي_باجيس_رو_ليستينج_باج_افتح_صفّي_سيديبار": "e2e.pages.RowListingPage.open_filter_sidebar",
    "ي_2_ي_باجيس_رو_ليستينج_باج_ريسيت": "e2e.pages.RowListingPage.reset",
    "ي_2_ي_باجيس_رو_ليستينج_باج_شو_كسف_مودال": "e2e.pages.RowListingPage.show_csv_modal",
    "ي_2_ي_باجيس_صفّي_سيديبار": "e2e.pages.FilterSidebar",
    "ي_2_ي_باجيس_صفّي_سيديبار_جلب_طابق_سيليكتور": "e2e.pages.FilterSidebar.get_match_selector",
    "ي_2_ي_باجيس_صفّي_سيديبار_جلب_وبيراتور_سيليكتور": "e2e.pages.FilterSidebar.get_operator_selector",
    "ي_2_ي_باجيس_صفّي_سيديبار_جلب_ينبوت": "e2e.pages.FilterSidebar.get_input",
    "ي_2_ي_باجيس_صفّي_سيديبار_سوبميت_فورم": "e2e.pages.FilterSidebar.submit_form",
    "ي_2_ي_باجيس_فورم_باج": "e2e.pages.FormPage",
    "ي_2_ي_باجيس_فورم_باج_ريسيت": "e2e.pages.FormPage.reset",
    "ي_2_ي_باجيس_فورم_باج_سوبميت_فورم": "e2e.pages.FormPage.submit_form",
    "ي_2_ي_باجيس_لوجين_باج": "e2e.pages.LoginPage",
    "ي_2_ي_باجيس_لوجين_باج_ريسيت": "e2e.pages.LoginPage.reset",
    "ي_2_ي_باجيس_لوجين_باج_لوجين": "e2e.pages.LoginPage.login",
    "ي_2_ي_باجيس_ناف": "e2e.pages.Nav",
    "ي_2_ي_باجيس_ناف_لوجاوت": "e2e.pages.Nav.logout",
    "ي_2_ي_باجيس_هوم_باج": "e2e.pages.HomePage",
    "ي_2_ي_باجيس_هوم_باج_ريسيت": "e2e.pages.HomePage.reset",
    "ي_2_ي_باجيس_يديت_رو_باج": "e2e.pages.EditRowPage",
    "ي_2_ي_باجيس_يديت_رو_باج_احذف": "e2e.pages.EditRowPage.delete",
    "ي_2_ي_باجيس_يديت_رو_باج_افتح_أسقط_دون_مينو": "e2e.pages.EditRowPage.open_drop_down_menu",
    "ي_2_ي_باجيس_يديت_رو_باج_ريسيت": "e2e.pages.EditRowPage.reset",
    "ي_2_ي_باجيس_يديت_رو_باج_ساف": "e2e.pages.EditRowPage.save",
    "ي_2_ي_تيست_أضف_رو_تيست_أضف_رو": "e2e.test_add_row.test_add_row",
    "ي_2_ي_تيست_اري_كولومنس_تيست_أضف_اري_كولومنس": "e2e.test_array_columns.test_add_array_columns",
    "ي_2_ي_تيست_اري_كولومنس_تيست_اري_فارتشار_فاليداتيون": "e2e.test_array_columns.test_array_varchar_validation",
    "ي_2_ي_تيست_اري_كولومنس_تيست_اري_يميل_فاليداتيون": "e2e.test_array_columns.test_array_email_validation",
    "ي_2_ي_تيست_اري_كولومنس_تيست_اري_ينتيجير_فاليداتيون": "e2e.test_array_columns.test_array_integer_validation",
    "ي_2_ي_تيست_تاريخ_وقت_كولومنس_تيست_تاريخ_وقت_كولومنس": "e2e.test_date_time_columns.test_date_time_columns",
    "ي_2_ي_تيست_تشويسيس_تيست_تشويسيس": "e2e.test_choices.test_choices",
    "ي_2_ي_تيست_رتّب_كولومنس_تيست_أضف_رتّب_كولومن": "e2e.test_sort_columns.test_add_sort_column",
    "ي_2_ي_تيست_رتّب_كولومنس_تيست_رتّب_كولومنس": "e2e.test_sort_columns.test_sort_columns",
    "ي_2_ي_تيست_طابق_تيست_طابق": "e2e.test_match.test_match",
    "ي_2_ي_تيست_فورمس_تيست_كسف_فورم": "e2e.test_forms.test_csv_form",
    "ي_2_ي_تيست_فورمس_تيست_نولابل_فورم": "e2e.test_forms.test_nullable_form",
    "ي_2_ي_تيست_فورمس_تيست_يماج_فورم": "e2e.test_forms.test_image_form",
    "ي_2_ي_تيست_كسف_دونلود_تيست_كسف_دونلود": "e2e.test_csv_download.test_csv_download",
    "ي_2_ي_تيست_كوديجين_تيست_بولك_حدّث": "e2e.test_codegen.test_bulk_update",
    "ي_2_ي_تيست_كوديجين_تيست_رو_ليستينج_صفّي": "e2e.test_codegen.test_row_listing_filter",
    "ي_2_ي_تيست_كوديجين_تيست_كوستوم_فورم": "e2e.test_codegen.test_custom_form",
    "ي_2_ي_تيست_كوديجين_تيست_كوستوم_لينكس": "e2e.test_codegen.test_custom_links",
    "ي_2_ي_تيست_كونسترينتس_تيست_كونسترينتس": "e2e.test_constraints.test_constraints",
    "ي_2_ي_تيست_لوجاوت_تيست_لوجاوت": "e2e.test_logout.test_logout",
    "ي_2_ي_تيست_ملف_وبلود_تيست_ملف_وبلود": "e2e.test_file_upload.test_file_upload",
    "ي_2_ي_تيست_نول_كولومنس_تيست_أضف_نولابل_كولومنس": "e2e.test_null_columns.test_add_nullable_columns",
    "ي_2_ي_تيست_نول_كولومنس_تيست_نولابل_بولين_صفّي": "e2e.test_null_columns.test_nullable_boolean_filter",
    "ي_2_ي_تيست_وبيراتور_تيست_وبيراتور": "e2e.test_operator.test_operator",
}

PICCOLO_ADMIN_CONSTS = {
    "ي_2_ي_باجيس_BASE_URL": "e2e.pages.BASE_URL",
    "ي_2_ي_باجيس_باسورد": "e2e.pages.PASSWORD",
    "ي_2_ي_باجيس_وسيرنام": "e2e.pages.USERNAME",
    "ي_2_ي_تيست_رتّب_كولومنس_BASE_URL": "e2e.test_sort_columns.BASE_URL",
    "ي_2_ي_تيست_فورمس_BASE_URL": "e2e.test_forms.BASE_URL",
}

IMPORT_MODULES = ['e2e', 'e2e.pages', 'e2e.test_add_row', 'e2e.test_array_columns', 'e2e.test_choices', 'e2e.test_codegen', 'e2e.test_constraints', 'e2e.test_csv_download', 'e2e.test_date_time_columns', 'e2e.test_file_upload', 'e2e.test_forms', 'e2e.test_logout', 'e2e.test_match', 'e2e.test_null_columns', 'e2e.test_operator', 'e2e.test_sort_columns']
IMPORT_CHECK = r"(?<![\w.])(?:e2e)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PICCOLO_ADMIN_HELP = [
    "# piccolo_admin - مكتبة e2e للغة APL",
]

_PICCOLO_ADMIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _piccolo_admin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PICCOLO_ADMIN_CONSTS:
        return PICCOLO_ADMIN_CONSTS[word]
    if word in PICCOLO_ADMIN_FUNCS:
        return PICCOLO_ADMIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PICCOLO_ADMIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PICCOLO_ADMIN_TOKEN.sub(_piccolo_admin_replace, text)
