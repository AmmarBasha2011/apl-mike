"""مولّد تلقائياً — مكتبة mike لـ APL.

مكتبة mike للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mike، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MIKE_FUNCS = {
    "ميك_ارجومينتس_ارجومينت_بارسير": "mike.arguments.ArgumentParser",
    "ميك_ارجومينتس_اكتيون": "mike.arguments.Action",
    "ميك_ارجومينتس_باراجراف_ديسكريبتيون_هيلب_فورماتير": "mike.arguments.ParagraphDescriptionHelpFormatter",
    "ميك_جسونباث_احذف_قيمة": "mike.jsonpath.delete_value",
    "ميك_جسونباث_بارس": "mike.jsonpath.parse",
    "ميك_جسونباث_بارس_ضبط": "mike.jsonpath.parse_set",
    "ميك_جسونباث_جلب_قيمة": "mike.jsonpath.get_value",
    "ميك_جسونباث_ضبط_قيمة": "mike.jsonpath.set_value",
    "ميك_جيت_وتيلس_احذف_برانتش": "mike.git_utils.delete_branch",
    "ميك_جيت_وتيلس_احذف_لاتيست_كوميت": "mike.git_utils.delete_latest_commit",
    "ميك_جيت_وتيلس_اقرأ_ملف": "mike.git_utils.read_file",
    "ميك_جيت_وتيلس_بوش_برانتش": "mike.git_utils.push_branch",
    "ميك_جيت_وتيلس_جلب_إعداد": "mike.git_utils.get_config",
    "ميك_جيت_وتيلس_جلب_ريف": "mike.git_utils.get_ref",
    "ميك_جيت_وتيلس_جلب_كوميت_ينكودينج": "mike.git_utils.get_commit_encoding",
    "ميك_جيت_وتيلس_جلب_لاتيست_كوميت": "mike.git_utils.get_latest_commit",
    "ميك_جيت_وتيلس_جلب_ميرج_أساس": "mike.git_utils.get_merge_base",
    "ميك_جيت_وتيلس_جيت_برانتش_ديفيرجيد": "mike.git_utils.GitBranchDiverged",
    "ميك_جيت_وتيلس_جيت_خطأ": "mike.git_utils.GitError",
    "ميك_جيت_وتيلس_جيت_ريف_ونريلاتيد": "mike.git_utils.GitRevUnrelated",
    "ميك_جيت_وتيلس_جيت_كوميت_خطأ": "mike.git_utils.GitCommitError",
    "ميك_جيت_وتيلس_جيت_مسار": "mike.git_utils.git_path",
    "ميك_جيت_وتيلس_جيت_يمبتي_كوميت": "mike.git_utils.GitEmptyCommit",
    "ميك_جيت_وتيلس_حدّث_ريف": "mike.git_utils.update_ref",
    "ميك_جيت_وتيلس_حدّث_فروم_وبستريم": "mike.git_utils.update_from_upstream",
    "ميك_جيت_وتيلس_ريل_مسار": "mike.git_utils.real_path",
    "ميك_جيت_وتيلس_عدد_ريتشابل": "mike.git_utils.count_reachable",
    "ميك_جيت_وتيلس_كومبار_برانتشيس": "mike.git_utils.compare_branches",
    "ميك_جيت_وتيلس_كوميت": "mike.git_utils.Commit",
    "ميك_جيت_وتيلس_كوميت_أضف_ملف": "mike.git_utils.Commit.add_file",
    "ميك_جيت_وتيلس_كوميت_ابورت": "mike.git_utils.Commit.abort",
    "ميك_جيت_وتيلس_كوميت_احذف_فيليس": "mike.git_utils.Commit.delete_files",
    "ميك_جيت_وتيلس_كوميت_فينيش": "mike.git_utils.Commit.finish",
    "ميك_جيت_وتيلس_ماك_وهين": "mike.git_utils.make_when",
    "ميك_جيت_وتيلس_ملف_معلومات": "mike.git_utils.FileInfo",
    "ميك_جيت_وتيلس_ملف_معلومات_انسخ": "mike.git_utils.FileInfo.copy",
    "ميك_جيت_وتيلس_ملف_نمط": "mike.git_utils.file_mode",
    "ميك_جيت_وتيلس_هل_كوميت_يمبتي": "mike.git_utils.is_commit_empty",
    "ميك_جيت_وتيلس_والك_ريل_فيليس": "mike.git_utils.walk_real_files",
    "ميك_جيت_وتيلس_والك_فيليس": "mike.git_utils.walk_files",
    "ميك_جيت_وتيلس_يملك_برانتش": "mike.git_utils.has_branch",
    "ميك_دريفير_أضف_جيت_ارجومينتس": "mike.driver.add_git_arguments",
    "ميك_دريفير_أضف_ضبط_بروب_ارجومينتس": "mike.driver.add_set_prop_arguments",
    "ميك_دريفير_احذف": "mike.driver.delete",
    "ميك_دريفير_الياس": "mike.driver.alias",
    "ميك_دريفير_بروبس": "mike.driver.props",
    "ميك_دريفير_تشيك_ريموت_ستاتوس": "mike.driver.check_remote_status",
    "ميك_دريفير_جينيرات_كومبليتيون": "mike.driver.generate_completion",
    "ميك_دريفير_حمّل_مكدوكس_إعداد": "mike.driver.load_mkdocs_config",
    "ميك_دريفير_ديبلوي": "mike.driver.deploy",
    "ميك_دريفير_ريتيتل": "mike.driver.retitle",
    "ميك_دريفير_سيرف": "mike.driver.serve",
    "ميك_دريفير_شوارنينج": "mike.driver.showwarning",
    "ميك_دريفير_ضبط_افتراضي": "mike.driver.set_default",
    "ميك_دريفير_قائمة_فيرسيونس": "mike.driver.list_versions",
    "ميك_دريفير_مين": "mike.driver.main",
    "ميك_دريفير_هاندل_يمبتي_كوميت": "mike.driver.handle_empty_commit",
    "ميك_دريفير_هيلب": "mike.driver.help",
    "ميك_سيرفير_جيت_برانتش_HTTP_هاندلير": "mike.server.GitBranchHTTPHandler",
    "ميك_سيرفير_جيت_برانتش_HTTP_هاندلير_جويس_نوع": "mike.server.GitBranchHTTPHandler.guess_type",
    "ميك_سيرفير_جيت_برانتش_HTTP_هاندلير_دو_GET": "mike.server.GitBranchHTTPHandler.do_GET",
    "ميك_سيرفير_جيت_برانتش_HTTP_هاندلير_دو_HEAD": "mike.server.GitBranchHTTPHandler.do_HEAD",
    "ميك_سيرفير_جيت_برانتش_HTTP_هاندلير_سيند_هيديرس": "mike.server.GitBranchHTTPHandler.send_headers",
    "ميك_فيرسيونس_فيرسيون_معلومات": "mike.versions.VersionInfo",
    "ميك_فيرسيونس_فيرسيون_معلومات_إلى_جسون": "mike.versions.VersionInfo.to_json",
    "ميك_فيرسيونس_فيرسيون_معلومات_جلب_بروبيرتي": "mike.versions.VersionInfo.get_property",
    "ميك_فيرسيونس_فيرسيون_معلومات_حدّث": "mike.versions.VersionInfo.update",
    "ميك_فيرسيونس_فيرسيون_معلومات_دومبس": "mike.versions.VersionInfo.dumps",
    "ميك_فيرسيونس_فيرسيون_معلومات_ضبط_بروبيرتي": "mike.versions.VersionInfo.set_property",
    "ميك_فيرسيونس_فيرسيون_معلومات_فروم_جسون": "mike.versions.VersionInfo.from_json",
    "ميك_فيرسيونس_فيرسيون_معلومات_لودس": "mike.versions.VersionInfo.loads",
    "ميك_فيرسيونس_فيرسيونس": "mike.versions.Versions",
    "ميك_فيرسيونس_فيرسيونس_أضف": "mike.versions.Versions.add",
    "ميك_فيرسيونس_فيرسيونس_إلى_جسون": "mike.versions.Versions.to_json",
    "ميك_فيرسيونس_فيرسيونس_احذف": "mike.versions.Versions.remove",
    "ميك_فيرسيونس_فيرسيونس_جد": "mike.versions.Versions.find",
    "ميك_فيرسيونس_فيرسيونس_حدّث": "mike.versions.Versions.update",
    "ميك_فيرسيونس_فيرسيونس_دومبس": "mike.versions.Versions.dumps",
    "ميك_فيرسيونس_فيرسيونس_فرق_حدّث": "mike.versions.Versions.difference_update",
    "ميك_فيرسيونس_فيرسيونس_فروم_جسون": "mike.versions.Versions.from_json",
    "ميك_فيرسيونس_فيرسيونس_لودس": "mike.versions.Versions.loads",
    "ميك_كوماندس_احذف": "mike.commands.delete",
    "ميك_كوماندس_الياس": "mike.commands.alias",
    "ميك_كوماندس_الياس_نوع": "mike.commands.AliasType",
    "ميك_كوماندس_جلب_بروبيرتي": "mike.commands.get_property",
    "ميك_كوماندس_ديبلوي": "mike.commands.deploy",
    "ميك_كوماندس_ريتيتل": "mike.commands.retitle",
    "ميك_كوماندس_سيرف": "mike.commands.serve",
    "ميك_كوماندس_ضبط_افتراضي": "mike.commands.set_default",
    "ميك_كوماندس_ضبط_بروبيرتيس": "mike.commands.set_properties",
    "ميك_كوماندس_فيرسيونس_إلى_ملف_معلومات": "mike.commands.versions_to_file_info",
    "ميك_كوماندس_قائمة_فيرسيونس": "mike.commands.list_versions",
    "ميك_كوماندس_ماك_نوجيكيل": "mike.commands.make_nojekyll",
    "ميك_مكدوكس_بلوجين_جلب_ثيم_دير": "mike.mkdocs_plugin.get_theme_dir",
    "ميك_مكدوكس_بلوجين_ميك_بلوجين": "mike.mkdocs_plugin.MikePlugin",
    "ميك_مكدوكس_بلوجين_ميك_بلوجين_افتراضي": "mike.mkdocs_plugin.MikePlugin.default",
    "ميك_مكدوكس_بلوجين_ميك_بلوجين_عند_إعداد": "mike.mkdocs_plugin.MikePlugin.on_config",
    "ميك_مكدوكس_بلوجين_ميك_بلوجين_عند_فيليس": "mike.mkdocs_plugin.MikePlugin.on_files",
    "ميك_مكدوكس_بويلد": "mike.mkdocs.build",
    "ميك_مكدوكس_سيت_دير": "mike.mkdocs.site_dir",
    "ميك_مكدوكس_فيرسيون": "mike.mkdocs.version",
    "ميك_مكدوكس_وتيلس_بويلد": "mike.mkdocs_utils.build",
    "ميك_مكدوكس_وتيلس_حمّل_إعداد": "mike.mkdocs_utils.load_config",
    "ميك_مكدوكس_وتيلس_راوند_تريب_لودير": "mike.mkdocs_utils.RoundTripLoader",
    "ميك_مكدوكس_وتيلس_راوند_تريبابل_تاج": "mike.mkdocs_utils.RoundTrippableTag",
    "ميك_مكدوكس_وتيلس_راوند_تريبابل_تاج_ريبريسينتير": "mike.mkdocs_utils.RoundTrippableTag.representer",
    "ميك_مكدوكس_وتيلس_راوند_تريبابل_تاج_كونستروكتور": "mike.mkdocs_utils.RoundTrippableTag.constructor",
    "ميك_مكدوكس_وتيلس_فيرسيون_معلومات": "mike.mkdocs_utils.version_info",
    "ميك_مكدوكس_وتيلس_ينجيكت_بلوجين": "mike.mkdocs_utils.inject_plugin",
}

MIKE_CONSTS = {
    "ميك_ارجومينتس_ONE_OR_MORE": "mike.arguments.ONE_OR_MORE",
    "ميك_ارجومينتس_ZERO_OR_MORE": "mike.arguments.ZERO_OR_MORE",
    "ميك_ارجومينتس_بارسير": "mike.arguments.PARSER",
    "ميك_ارجومينتس_ريميندير": "mike.arguments.REMAINDER",
    "ميك_ارجومينتس_سوبريس": "mike.arguments.SUPPRESS",
    "ميك_ارجومينتس_وبتيونال": "mike.arguments.OPTIONAL",
}

IMPORT_MODULES = ['mike', 'mike.arguments', 'mike.commands', 'mike.driver', 'mike.git_utils', 'mike.jsonpath', 'mike.mkdocs', 'mike.mkdocs_plugin', 'mike.mkdocs_utils', 'mike.server', 'mike.versions']
IMPORT_CHECK = r"(?<![\w.])(?:mike)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MIKE_HELP = [
    "# mike - مكتبة mike للغة APL",
]

_MIKE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mike_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MIKE_CONSTS:
        return MIKE_CONSTS[word]
    if word in MIKE_FUNCS:
        return MIKE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MIKE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MIKE_TOKEN.sub(_mike_replace, text)
