# مكتبة mike للغة APL

مكتبة mike للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mike`.

## التثبيت

```
عمار مكتبة تحميل mike
```

أو من داخل مشروعك:

```apl
استورد mike
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mike`، فلازم تكون متسطبة:

```
pip install mike
```

## الكلمات اللي بتضيفها

**115 عنصراً عربياً** (الدوال: 109، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميك_ارجومينتس_ارجومينت_بارسير` | `mike.arguments.ArgumentParser` | دالة |
| `ميك_ارجومينتس_اكتيون` | `mike.arguments.Action` | دالة |
| `ميك_ارجومينتس_باراجراف_ديسكريبتيون_هيلب_فورماتير` | `mike.arguments.ParagraphDescriptionHelpFormatter` | دالة |
| `ميك_جسونباث_احذف_قيمة` | `mike.jsonpath.delete_value` | دالة |
| `ميك_جسونباث_بارس` | `mike.jsonpath.parse` | دالة |
| `ميك_جسونباث_بارس_ضبط` | `mike.jsonpath.parse_set` | دالة |
| `ميك_جسونباث_جلب_قيمة` | `mike.jsonpath.get_value` | دالة |
| `ميك_جسونباث_ضبط_قيمة` | `mike.jsonpath.set_value` | دالة |
| `ميك_جيت_وتيلس_احذف_برانتش` | `mike.git_utils.delete_branch` | دالة |
| `ميك_جيت_وتيلس_احذف_لاتيست_كوميت` | `mike.git_utils.delete_latest_commit` | دالة |
| `ميك_جيت_وتيلس_اقرأ_ملف` | `mike.git_utils.read_file` | دالة |
| `ميك_جيت_وتيلس_بوش_برانتش` | `mike.git_utils.push_branch` | دالة |
| `ميك_جيت_وتيلس_جلب_إعداد` | `mike.git_utils.get_config` | دالة |
| `ميك_جيت_وتيلس_جلب_ريف` | `mike.git_utils.get_ref` | دالة |
| `ميك_جيت_وتيلس_جلب_كوميت_ينكودينج` | `mike.git_utils.get_commit_encoding` | دالة |
| `ميك_جيت_وتيلس_جلب_لاتيست_كوميت` | `mike.git_utils.get_latest_commit` | دالة |
| `ميك_جيت_وتيلس_جلب_ميرج_أساس` | `mike.git_utils.get_merge_base` | دالة |
| `ميك_جيت_وتيلس_جيت_برانتش_ديفيرجيد` | `mike.git_utils.GitBranchDiverged` | دالة |
| `ميك_جيت_وتيلس_جيت_خطأ` | `mike.git_utils.GitError` | دالة |
| `ميك_جيت_وتيلس_جيت_ريف_ونريلاتيد` | `mike.git_utils.GitRevUnrelated` | دالة |
| `ميك_جيت_وتيلس_جيت_كوميت_خطأ` | `mike.git_utils.GitCommitError` | دالة |
| `ميك_جيت_وتيلس_جيت_مسار` | `mike.git_utils.git_path` | دالة |
| `ميك_جيت_وتيلس_جيت_يمبتي_كوميت` | `mike.git_utils.GitEmptyCommit` | دالة |
| `ميك_جيت_وتيلس_حدّث_ريف` | `mike.git_utils.update_ref` | دالة |
| `ميك_جيت_وتيلس_حدّث_فروم_وبستريم` | `mike.git_utils.update_from_upstream` | دالة |
| `ميك_جيت_وتيلس_ريل_مسار` | `mike.git_utils.real_path` | دالة |
| `ميك_جيت_وتيلس_عدد_ريتشابل` | `mike.git_utils.count_reachable` | دالة |
| `ميك_جيت_وتيلس_كومبار_برانتشيس` | `mike.git_utils.compare_branches` | دالة |
| `ميك_جيت_وتيلس_كوميت` | `mike.git_utils.Commit` | دالة |
| `ميك_جيت_وتيلس_كوميت_أضف_ملف` | `mike.git_utils.Commit.add_file` | دالة |
| `ميك_جيت_وتيلس_كوميت_ابورت` | `mike.git_utils.Commit.abort` | دالة |
| `ميك_جيت_وتيلس_كوميت_احذف_فيليس` | `mike.git_utils.Commit.delete_files` | دالة |
| `ميك_جيت_وتيلس_كوميت_فينيش` | `mike.git_utils.Commit.finish` | دالة |
| `ميك_جيت_وتيلس_ماك_وهين` | `mike.git_utils.make_when` | دالة |
| `ميك_جيت_وتيلس_ملف_معلومات` | `mike.git_utils.FileInfo` | دالة |
| `ميك_جيت_وتيلس_ملف_معلومات_انسخ` | `mike.git_utils.FileInfo.copy` | دالة |
| `ميك_جيت_وتيلس_ملف_نمط` | `mike.git_utils.file_mode` | دالة |
| `ميك_جيت_وتيلس_هل_كوميت_يمبتي` | `mike.git_utils.is_commit_empty` | دالة |
| `ميك_جيت_وتيلس_والك_ريل_فيليس` | `mike.git_utils.walk_real_files` | دالة |
| `ميك_جيت_وتيلس_والك_فيليس` | `mike.git_utils.walk_files` | دالة |
| `ميك_جيت_وتيلس_يملك_برانتش` | `mike.git_utils.has_branch` | دالة |
| `ميك_دريفير_أضف_جيت_ارجومينتس` | `mike.driver.add_git_arguments` | دالة |
| `ميك_دريفير_أضف_ضبط_بروب_ارجومينتس` | `mike.driver.add_set_prop_arguments` | دالة |
| `ميك_دريفير_احذف` | `mike.driver.delete` | دالة |
| `ميك_دريفير_الياس` | `mike.driver.alias` | دالة |
| `ميك_دريفير_بروبس` | `mike.driver.props` | دالة |
| `ميك_دريفير_تشيك_ريموت_ستاتوس` | `mike.driver.check_remote_status` | دالة |
| `ميك_دريفير_جينيرات_كومبليتيون` | `mike.driver.generate_completion` | دالة |
| `ميك_دريفير_حمّل_مكدوكس_إعداد` | `mike.driver.load_mkdocs_config` | دالة |
| `ميك_دريفير_ديبلوي` | `mike.driver.deploy` | دالة |
| `ميك_دريفير_ريتيتل` | `mike.driver.retitle` | دالة |
| `ميك_دريفير_سيرف` | `mike.driver.serve` | دالة |
| `ميك_دريفير_شوارنينج` | `mike.driver.showwarning` | دالة |
| `ميك_دريفير_ضبط_افتراضي` | `mike.driver.set_default` | دالة |
| `ميك_دريفير_قائمة_فيرسيونس` | `mike.driver.list_versions` | دالة |
| `ميك_دريفير_مين` | `mike.driver.main` | دالة |
| `ميك_دريفير_هاندل_يمبتي_كوميت` | `mike.driver.handle_empty_commit` | دالة |
| `ميك_دريفير_هيلب` | `mike.driver.help` | دالة |
| `ميك_سيرفير_جيت_برانتش_HTTP_هاندلير` | `mike.server.GitBranchHTTPHandler` | دالة |
| `ميك_سيرفير_جيت_برانتش_HTTP_هاندلير_جويس_نوع` | `mike.server.GitBranchHTTPHandler.guess_type` | دالة |
| `ميك_سيرفير_جيت_برانتش_HTTP_هاندلير_دو_GET` | `mike.server.GitBranchHTTPHandler.do_GET` | دالة |
| `ميك_سيرفير_جيت_برانتش_HTTP_هاندلير_دو_HEAD` | `mike.server.GitBranchHTTPHandler.do_HEAD` | دالة |
| `ميك_سيرفير_جيت_برانتش_HTTP_هاندلير_سيند_هيديرس` | `mike.server.GitBranchHTTPHandler.send_headers` | دالة |
| `ميك_فيرسيونس_فيرسيون_معلومات` | `mike.versions.VersionInfo` | دالة |
| `ميك_فيرسيونس_فيرسيون_معلومات_إلى_جسون` | `mike.versions.VersionInfo.to_json` | دالة |
| `ميك_فيرسيونس_فيرسيون_معلومات_جلب_بروبيرتي` | `mike.versions.VersionInfo.get_property` | دالة |
| `ميك_فيرسيونس_فيرسيون_معلومات_حدّث` | `mike.versions.VersionInfo.update` | دالة |
| `ميك_فيرسيونس_فيرسيون_معلومات_دومبس` | `mike.versions.VersionInfo.dumps` | دالة |
| `ميك_فيرسيونس_فيرسيون_معلومات_ضبط_بروبيرتي` | `mike.versions.VersionInfo.set_property` | دالة |
| `ميك_فيرسيونس_فيرسيون_معلومات_فروم_جسون` | `mike.versions.VersionInfo.from_json` | دالة |
| `ميك_فيرسيونس_فيرسيون_معلومات_لودس` | `mike.versions.VersionInfo.loads` | دالة |
| `ميك_فيرسيونس_فيرسيونس` | `mike.versions.Versions` | دالة |
| `ميك_فيرسيونس_فيرسيونس_أضف` | `mike.versions.Versions.add` | دالة |
| `ميك_فيرسيونس_فيرسيونس_إلى_جسون` | `mike.versions.Versions.to_json` | دالة |
| `ميك_فيرسيونس_فيرسيونس_احذف` | `mike.versions.Versions.remove` | دالة |
| `ميك_فيرسيونس_فيرسيونس_جد` | `mike.versions.Versions.find` | دالة |
| `ميك_فيرسيونس_فيرسيونس_حدّث` | `mike.versions.Versions.update` | دالة |
| `ميك_فيرسيونس_فيرسيونس_دومبس` | `mike.versions.Versions.dumps` | دالة |
| `ميك_فيرسيونس_فيرسيونس_فرق_حدّث` | `mike.versions.Versions.difference_update` | دالة |
| `ميك_فيرسيونس_فيرسيونس_فروم_جسون` | `mike.versions.Versions.from_json` | دالة |
| `ميك_فيرسيونس_فيرسيونس_لودس` | `mike.versions.Versions.loads` | دالة |
| `ميك_كوماندس_احذف` | `mike.commands.delete` | دالة |
| `ميك_كوماندس_الياس` | `mike.commands.alias` | دالة |
| `ميك_كوماندس_الياس_نوع` | `mike.commands.AliasType` | دالة |
| `ميك_كوماندس_جلب_بروبيرتي` | `mike.commands.get_property` | دالة |
| `ميك_كوماندس_ديبلوي` | `mike.commands.deploy` | دالة |
| `ميك_كوماندس_ريتيتل` | `mike.commands.retitle` | دالة |
| `ميك_كوماندس_سيرف` | `mike.commands.serve` | دالة |
| `ميك_كوماندس_ضبط_افتراضي` | `mike.commands.set_default` | دالة |
| `ميك_كوماندس_ضبط_بروبيرتيس` | `mike.commands.set_properties` | دالة |
| `ميك_كوماندس_فيرسيونس_إلى_ملف_معلومات` | `mike.commands.versions_to_file_info` | دالة |
| `ميك_كوماندس_قائمة_فيرسيونس` | `mike.commands.list_versions` | دالة |
| `ميك_كوماندس_ماك_نوجيكيل` | `mike.commands.make_nojekyll` | دالة |
| `ميك_مكدوكس_بلوجين_جلب_ثيم_دير` | `mike.mkdocs_plugin.get_theme_dir` | دالة |
| `ميك_مكدوكس_بلوجين_ميك_بلوجين` | `mike.mkdocs_plugin.MikePlugin` | دالة |
| `ميك_مكدوكس_بلوجين_ميك_بلوجين_افتراضي` | `mike.mkdocs_plugin.MikePlugin.default` | دالة |
| `ميك_مكدوكس_بلوجين_ميك_بلوجين_عند_إعداد` | `mike.mkdocs_plugin.MikePlugin.on_config` | دالة |
| `ميك_مكدوكس_بلوجين_ميك_بلوجين_عند_فيليس` | `mike.mkdocs_plugin.MikePlugin.on_files` | دالة |
| `ميك_مكدوكس_بويلد` | `mike.mkdocs.build` | دالة |
| `ميك_مكدوكس_سيت_دير` | `mike.mkdocs.site_dir` | دالة |
| `ميك_مكدوكس_فيرسيون` | `mike.mkdocs.version` | دالة |
| `ميك_مكدوكس_وتيلس_بويلد` | `mike.mkdocs_utils.build` | دالة |
| `ميك_مكدوكس_وتيلس_حمّل_إعداد` | `mike.mkdocs_utils.load_config` | دالة |
| `ميك_مكدوكس_وتيلس_راوند_تريب_لودير` | `mike.mkdocs_utils.RoundTripLoader` | دالة |
| `ميك_مكدوكس_وتيلس_راوند_تريبابل_تاج` | `mike.mkdocs_utils.RoundTrippableTag` | دالة |
| `ميك_مكدوكس_وتيلس_راوند_تريبابل_تاج_ريبريسينتير` | `mike.mkdocs_utils.RoundTrippableTag.representer` | دالة |
| `ميك_مكدوكس_وتيلس_راوند_تريبابل_تاج_كونستروكتور` | `mike.mkdocs_utils.RoundTrippableTag.constructor` | دالة |
| `ميك_مكدوكس_وتيلس_فيرسيون_معلومات` | `mike.mkdocs_utils.version_info` | دالة |
| `ميك_مكدوكس_وتيلس_ينجيكت_بلوجين` | `mike.mkdocs_utils.inject_plugin` | دالة |
| `ميك_ارجومينتس_ONE_OR_MORE` | `mike.arguments.ONE_OR_MORE` | ثابت |
| `ميك_ارجومينتس_ZERO_OR_MORE` | `mike.arguments.ZERO_OR_MORE` | ثابت |
| `ميك_ارجومينتس_بارسير` | `mike.arguments.PARSER` | ثابت |
| `ميك_ارجومينتس_ريميندير` | `mike.arguments.REMAINDER` | ثابت |
| `ميك_ارجومينتس_سوبريس` | `mike.arguments.SUPPRESS` | ثابت |
| `ميك_ارجومينتس_وبتيونال` | `mike.arguments.OPTIONAL` | ثابت |
