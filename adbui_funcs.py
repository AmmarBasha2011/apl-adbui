"""مولّد تلقائياً — مكتبة adbui لـ APL.

مكتبة adbui للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adbui، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADBUI_FUNCS = {
    "ادب_يو_اي_ادب_يكست_ادب_يكست": "adbui.adb_ext.AdbExt",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_إيقاف": "adbui.adb_ext.AdbExt.stop",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_احذف_فروم_ديفيك": "adbui.adb_ext.AdbExt.delete_from_device",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_امسح": "adbui.adb_ext.AdbExt.clear",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_باك": "adbui.adb_ext.AdbExt.back",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_بدء": "adbui.adb_ext.AdbExt.start",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_بوش": "adbui.adb_ext.AdbExt.push",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_بول": "adbui.adb_ext.AdbExt.pull",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_جرانت": "adbui.adb_ext.AdbExt.grant",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_جلب_اسم": "adbui.adb_ext.AdbExt.get_name",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_سكرينشوت": "adbui.adb_ext.AdbExt.screenshot",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_سويب": "adbui.adb_ext.AdbExt.swipe",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_سويتش_وسير": "adbui.adb_ext.AdbExt.switch_user",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_شغّل_هيلبير_كمد": "adbui.adb_ext.AdbExt.run_helper_cmd",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_فرّغ": "adbui.adb_ext.AdbExt.dump",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_قائمة_باكاجيس": "adbui.adb_ext.AdbExt.list_packages",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_كليك": "adbui.adb_ext.AdbExt.click",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_لونج_كليك": "adbui.adb_ext.AdbExt.long_click",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_هوم": "adbui.adb_ext.AdbExt.home",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_واك_وب": "adbui.adb_ext.AdbExt.wake_up",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_ونلوك": "adbui.adb_ext.AdbExt.unlock",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_ونينستال": "adbui.adb_ext.AdbExt.uninstall",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_ينبوت": "adbui.adb_ext.AdbExt.input",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_ينتير": "adbui.adb_ext.AdbExt.enter",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_ينستال": "adbui.adb_ext.AdbExt.install",
    "ادب_يو_اي_ادب_يكست_ادب_يكست_ينيت_ديفيك_حجم": "adbui.adb_ext.AdbExt.init_device_size",
    "ادب_يو_اي_تانجو_تانجو": "adbui.tango.Tango",
    "ادب_يو_اي_تانجو_تانجو_جلب_وقت_نص": "adbui.tango.Tango.get_time_str",
    "ادب_يو_اي_تانجو_تانجو_ضبط_سجل": "adbui.tango.Tango.set_log",
    "ادب_يو_اي_تانجو_تانجو_قائمة_إلى_تشونكس": "adbui.tango.Tango.list_to_chunks",
    "ادب_يو_اي_جلب_وي_UI": "adbui.get_ui.UI",
    "ادب_يو_اي_جلب_وي_UI_جلب_قيمة": "adbui.get_ui.UI.get_value",
    "ادب_يو_اي_جلب_وي_UI_جلب_يليمينت_نص": "adbui.get_ui.UI.get_element_str",
    "ادب_يو_اي_جلب_وي_UI_كليك": "adbui.get_ui.UI.click",
    "ادب_يو_اي_جلب_وي_جلب_UI": "adbui.get_ui.GetUI",
    "ادب_يو_اي_جلب_وي_جلب_UI_جلب_وي_حسب_اتر": "adbui.get_ui.GetUI.get_ui_by_attr",
    "ادب_يو_اي_جلب_وي_جلب_UI_جلب_وي_حسب_كسباث": "adbui.get_ui.GetUI.get_ui_by_xpath",
    "ادب_يو_اي_جلب_وي_جلب_UI_جلب_وي_حسب_وكر": "adbui.get_ui.GetUI.get_ui_by_ocr",
    "ادب_يو_اي_جلب_وي_جلب_UI_جلب_وي_حسب_يليمينت": "adbui.get_ui.GetUI.get_ui_by_element",
    "ادب_يو_اي_جلب_وي_جلب_UI_جلب_ويس_حسب_اتر": "adbui.get_ui.GetUI.get_uis_by_attr",
    "ادب_يو_اي_جلب_وي_جلب_UI_جلب_ويس_حسب_كسباث": "adbui.get_ui.GetUI.get_uis_by_xpath",
    "ادب_يو_اي_جلب_وي_جلب_UI_جلب_ويس_حسب_وكر": "adbui.get_ui.GetUI.get_uis_by_ocr",
    "ادب_يو_اي_جلب_وي_جلب_UI_ينيت_وكر": "adbui.get_ui.GetUI.init_ocr",
    "ادب_يو_اي_ديفيك": "adbui.Device",
    "ادب_يو_اي_وتيل_وتيل": "adbui.util.Util",
    "ادب_يو_اي_وتيل_وتيل_ادب": "adbui.util.Util.adb",
    "ادب_يو_اي_وتيل_وتيل_جلب_أول_سن": "adbui.util.Util.get_first_sn",
    "ادب_يو_اي_وتيل_وتيل_جلب_سن_معلومات": "adbui.util.Util.get_sn_info",
    "ادب_يو_اي_وتيل_وتيل_شيل": "adbui.util.Util.shell",
    "ادب_يو_اي_وتيل_وتيل_كمد": "adbui.util.Util.cmd",
    "ادب_يو_اي_وتيل_وتيل_كونيكت_سن": "adbui.util.Util.connect_sn",
    "ادب_يو_اي_وكر_تينسينت_كلاود_وكر": "adbui.ocr.TencentCloudOcr",
    "ادب_يو_اي_وكر_تينسينت_كلاود_وكر_جلب_نتيجة": "adbui.ocr.TencentCloudOcr.get_result",
    "ادب_يو_اي_وكر_تينسينت_كلاود_وكر_جلب_نص_أساس_معلومات": "adbui.ocr.TencentCloudOcr.get_text_base_info",
    "ادب_يو_اي_وكر_وكر": "adbui.ocr.Ocr",
    "ادب_يو_اي_وكر_وكر_جلب_نتيجة": "adbui.ocr.Ocr.get_result",
    "ادب_يو_اي_وكر_وكر_جلب_نتيجة_مسار": "adbui.ocr.Ocr.get_result_path",
}

ADBUI_CONSTS = {
}

IMPORT_MODULES = ['adbui', 'adbui.adb_ext', 'adbui.get_ui', 'adbui.ocr', 'adbui.tango', 'adbui.util']
IMPORT_CHECK = r"(?<![\w.])(?:adbui)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADBUI_HELP = [
    "# adbui - مكتبة adbui للغة APL",
]

_ADBUI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adbui_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADBUI_CONSTS:
        return ADBUI_CONSTS[word]
    if word in ADBUI_FUNCS:
        return ADBUI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADBUI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADBUI_TOKEN.sub(_adbui_replace, text)
