"""مولّد تلقائياً — مكتبة xdoctest لـ APL.

مكتبة xdoctest للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xdoctest، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XDOCTEST_FUNCS = {
    "كسدوكتيست_بارسير_دوكتيست_بارسير": "xdoctest.parser.DoctestParser",
    "كسدوكتيست_بارسير_دوكتيست_بارسير_بارس": "xdoctest.parser.DoctestParser.parse",
    "كسدوكتيست_بلوجين_X_دوكتيست_تيكستفيل": "xdoctest.plugin.XDoctestTextfile",
    "كسدوكتيست_بلوجين_X_دوكتيست_تيكستفيل_كوليكت": "xdoctest.plugin.XDoctestTextfile.collect",
    "كسدوكتيست_بلوجين_X_دوكتيست_عنصر": "xdoctest.plugin.XDoctestItem",
    "كسدوكتيست_بلوجين_X_دوكتيست_عنصر_رونتيست": "xdoctest.plugin.XDoctestItem.runtest",
    "كسدوكتيست_بلوجين_X_دوكتيست_عنصر_ريبر_فيلور": "xdoctest.plugin.XDoctestItem.repr_failure",
    "كسدوكتيست_بلوجين_X_دوكتيست_عنصر_ريبورتينفو": "xdoctest.plugin.XDoctestItem.reportinfo",
    "كسدوكتيست_بلوجين_X_دوكتيست_عنصر_سيتوب": "xdoctest.plugin.XDoctestItem.setup",
    "كسدوكتيست_بلوجين_X_دوكتيست_عنصر_فروم_بارينت": "xdoctest.plugin.XDoctestItem.from_parent",
    "كسدوكتيست_بلوجين_X_دوكتيست_مودول": "xdoctest.plugin.XDoctestModule",
    "كسدوكتيست_بلوجين_X_دوكتيست_مودول_كوليكت": "xdoctest.plugin.XDoctestModule.collect",
    "كسدوكتيست_بلوجين_بيتيست_ادوبتيون": "xdoctest.plugin.pytest_addoption",
    "كسدوكتيست_بلوجين_بيتيست_كوليكت_ملف": "xdoctest.plugin.pytest_collect_file",
    "كسدوكتيست_بلوجين_بيتيست_كونفيجور": "xdoctest.plugin.pytest_configure",
    "كسدوكتيست_بلوجين_ريبر_فيل_X_دوكتيست": "xdoctest.plugin.ReprFailXDoctest",
    "كسدوكتيست_بلوجين_ريبر_فيل_X_دوكتيست_توتيرمينال": "xdoctest.plugin.ReprFailXDoctest.toterminal",
    "كسدوكتيست_تشيكير_احذف_بلانكلين_ماركير": "xdoctest.checker.remove_blankline_marker",
    "كسدوكتيست_تشيكير_تشيك_استثناء": "xdoctest.checker.check_exception",
    "كسدوكتيست_تشيكير_تشيك_اوتبوت": "xdoctest.checker.check_output",
    "كسدوكتيست_تشيكير_تشيك_جوت_فس_وانت": "xdoctest.checker.check_got_vs_want",
    "كسدوكتيست_تشيكير_جوت_وانت_استثناء": "xdoctest.checker.GotWantException",
    "كسدوكتيست_تشيكير_جوت_وانت_استثناء_اوتبوت_ريبر_فرق": "xdoctest.checker.GotWantException.output_repr_difference",
    "كسدوكتيست_تشيكير_جوت_وانت_استثناء_اوتبوت_فرق": "xdoctest.checker.GotWantException.output_difference",
    "كسدوكتيست_تشيكير_نورماليز": "xdoctest.checker.normalize",
    "كسدوكتيست_تشيكير_يكستراكت_جوت_ريبر_استثناء": "xdoctest.checker.ExtractGotReprException",
    "كسدوكتيست_تشيكير_يكستراكت_يكسك_وانت": "xdoctest.checker.extract_exc_want",
    "كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء": "xdoctest.doctest_part.DoctestPart",
    "كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء_تشيك": "xdoctest.doctest_part.DoctestPart.check",
    "كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء_فورمات_جزء": "xdoctest.doctest_part.DoctestPart.format_part",
    "كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء_كومبيلابل_ساورك": "xdoctest.doctest_part.DoctestPart.compilable_source",
    "كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء_يملك_أي_كود": "xdoctest.doctest_part.DoctestPart.has_any_code",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست": "xdoctest.doctest_example.DocTest",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_انيثينج_ران": "xdoctest.doctest_example.DocTest.anything_ran",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ريبر_فيلور": "xdoctest.doctest_example.DocTest.repr_failure",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_شغّل": "xdoctest.doctest_example.DocTest.run",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_فورمات_أجزاء": "xdoctest.doctest_example.DocTest.format_parts",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_فورمات_سرك": "xdoctest.doctest_example.DocTest.format_src",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_فيليد_سطر_وفسيت": "xdoctest.doctest_example.DocTest.failed_line_offset",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_فيليد_لينينو": "xdoctest.doctest_example.DocTest.failed_lineno",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_هل_ديسابليد": "xdoctest.doctest_example.DocTest.is_disabled",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_وانتس": "xdoctest.doctest_example.DocTest.wants",
    "كسدوكتيست_دوكتيست_يكسامبل_دوكتيست_إعداد": "xdoctest.doctest_example.DoctestConfig",
    "كسدوكتيست_دوكتيست_يكسامبل_دوكتيست_إعداد_جيتفالوي": "xdoctest.doctest_example.DoctestConfig.getvalue",
    "كسدوكتيست_دوكستر_دوكسكراب_جوجل_بارس_جوجل_ارجبلوك": "xdoctest.docstr.docscrape_google.parse_google_argblock",
    "كسدوكتيست_دوكستر_دوكسكراب_جوجل_بارس_جوجل_ارجس": "xdoctest.docstr.docscrape_google.parse_google_args",
    "كسدوكتيست_دوكستر_دوكسكراب_جوجل_بارس_جوجل_ريتبلوك": "xdoctest.docstr.docscrape_google.parse_google_retblock",
    "كسدوكتيست_دوكستر_دوكسكراب_جوجل_بارس_جوجل_ريتورنس": "xdoctest.docstr.docscrape_google.parse_google_returns",
    "كسدوكتيست_دوكستر_دوكسكراب_جوجل_دوك_بلوك": "xdoctest.docstr.docscrape_google.DocBlock",
    "كسدوكتيست_دوكستر_دوكسكراب_جوجل_قسّم_جوجل_دوكبلوكس": "xdoctest.docstr.docscrape_google.split_google_docblocks",
    "كسدوكتيست_ديريكتيف_بارس_ديريكتيف_وبتستر": "xdoctest.directive.parse_directive_optstr",
    "كسدوكتيست_ديريكتيف_ديريكتيف": "xdoctest.directive.Directive",
    "كسدوكتيست_ديريكتيف_ديريكتيف_يفيكت": "xdoctest.directive.Directive.effect",
    "كسدوكتيست_ديريكتيف_ديريكتيف_يفيكتس": "xdoctest.directive.Directive.effects",
    "كسدوكتيست_ديريكتيف_ديريكتيف_يكستراكت": "xdoctest.directive.Directive.extract",
    "كسدوكتيست_ديريكتيف_رونتيم_حالة": "xdoctest.directive.RuntimeState",
    "كسدوكتيست_ديريكتيف_رونتيم_حالة_إلى_قاموس": "xdoctest.directive.RuntimeState.to_dict",
    "كسدوكتيست_ديريكتيف_رونتيم_حالة_حدّث": "xdoctest.directive.RuntimeState.update",
    "كسدوكتيست_ديريكتيف_رونتيم_حالة_ضبط_ريبورت_ستيل": "xdoctest.directive.RuntimeState.set_report_style",
    "كسدوكتيست_ديريكتيف_رونتيم_حالة_قاموس": "xdoctest.directive.RuntimeStateDict",
    "كسدوكتيست_ديريكتيف_ناميد": "xdoctest.directive.named",
    "كسدوكتيست_ديريكتيف_يفيكت": "xdoctest.directive.Effect",
    "كسدوكتيست_ديمو_مي_كلاس": "xdoctest.demo.MyClass",
    "كسدوكتيست_ديمو_مي_كلاس_دائماً_فيلس": "xdoctest.demo.MyClass.always_fails",
    "كسدوكتيست_ديمو_مي_كلاس_ديمو": "xdoctest.demo.MyClass.demo",
    "كسدوكتيست_ديمو_ميفونك": "xdoctest.demo.myfunc",
    "كسدوكتيست_ديناميك_اناليسيس_بارس_ديناميك_كالديفس": "xdoctest.dynamic_analysis.parse_dynamic_calldefs",
    "كسدوكتيست_ديناميك_اناليسيس_تكرار_مودول_دوكتيستابليس": "xdoctest.dynamic_analysis.iter_module_doctestables",
    "كسدوكتيست_ديناميك_اناليسيس_جلب_بارينت_فرام": "xdoctest.dynamic_analysis.get_parent_frame",
    "كسدوكتيست_ديناميك_اناليسيس_جلب_ستاك_فرام": "xdoctest.dynamic_analysis.get_stack_frame",
    "كسدوكتيست_ديناميك_اناليسيس_هل_ديفينيد_حسب_مودول": "xdoctest.dynamic_analysis.is_defined_by_module",
    "كسدوكتيست_رونير_جاثير_دوكتيستس": "xdoctest.runner.gather_doctests",
    "كسدوكتيست_رونير_دوكتيست_كالابل": "xdoctest.runner.doctest_callable",
    "كسدوكتيست_رونير_دوكتيست_مودول": "xdoctest.runner.doctest_module",
    "كسدوكتيست_رونير_سجل": "xdoctest.runner.log",
    "كسدوكتيست_رونير_ونديفينيد_ناميس": "xdoctest.runner.undefined_names",
    "كسدوكتيست_ستاتيك_اناليسيس_استدعاء_ديف_نود": "xdoctest.static_analysis.CallDefNode",
    "كسدوكتيست_ستاتيك_اناليسيس_بارس_ستاتيك_قيمة": "xdoctest.static_analysis.parse_static_value",
    "كسدوكتيست_ستاتيك_اناليسيس_بارس_ستاتيك_كالديفس": "xdoctest.static_analysis.parse_static_calldefs",
    "كسدوكتيست_ستاتيك_اناليسيس_بارس_كالديفس": "xdoctest.static_analysis.parse_calldefs",
    "كسدوكتيست_ستاتيك_اناليسيس_باكاج_مودباثس": "xdoctest.static_analysis.package_modpaths",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور": "xdoctest.static_analysis.TopLevelVisitor",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_بارس": "xdoctest.static_analysis.TopLevelVisitor.parse",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_بروسيس_فينيشيد": "xdoctest.static_analysis.TopLevelVisitor.process_finished",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_سينتاكس_تري": "xdoctest.static_analysis.TopLevelVisitor.syntax_tree",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت": "xdoctest.static_analysis.TopLevelVisitor.visit",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_اسيجن": "xdoctest.static_analysis.TopLevelVisitor.visit_Assign",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "xdoctest.static_analysis.TopLevelVisitor.visit_AsyncFunctionDef",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_فونكتيون_ديف": "xdoctest.static_analysis.TopLevelVisitor.visit_FunctionDef",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_كلاس_ديف": "xdoctest.static_analysis.TopLevelVisitor.visit_ClassDef",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_مودول": "xdoctest.static_analysis.TopLevelVisitor.visit_Module",
    "كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_يف": "xdoctest.static_analysis.TopLevelVisitor.visit_If",
    "كسدوكتيست_ستاتيك_اناليسيس_هل_بالانسيد_ستاتيمينت": "xdoctest.static_analysis.is_balanced_statement",
    "كسدوكتيست_ستاتيك_اناليسيس_يكستراكت_كومينتس": "xdoctest.static_analysis.extract_comments",
    "كسدوكتيست_كور_بارس_اوتو_دوكستر_يكسامبليس": "xdoctest.core.parse_auto_docstr_examples",
    "كسدوكتيست_كور_بارس_جوجل_دوكستر_يكسامبليس": "xdoctest.core.parse_google_docstr_examples",
    "كسدوكتيست_كور_بارس_دوكتيستابليس": "xdoctest.core.parse_doctestables",
    "كسدوكتيست_كور_بارس_دوكستر_يكسامبليس": "xdoctest.core.parse_docstr_examples",
    "كسدوكتيست_كور_بارس_فريفورم_دوكستر_يكسامبليس": "xdoctest.core.parse_freeform_docstr_examples",
    "كسدوكتيست_كور_بارس_كالديفس": "xdoctest.core.parse_calldefs",
    "كسدوكتيست_كور_باكاج_كالديفس": "xdoctest.core.package_calldefs",
    "كسدوكتيست_وتيلس_وتيل_اسينسيو_رونينج": "xdoctest.utils.util_asyncio.running",
    "كسدوكتيست_وتيلس_وتيل_اسينسيو_فالباك_رونير": "xdoctest.utils.util_asyncio.FallbackRunner",
    "كسدوكتيست_وتيلس_وتيل_اسينسيو_فالباك_رونير_أغلق": "xdoctest.utils.util_asyncio.FallbackRunner.close",
    "كسدوكتيست_وتيلس_وتيل_اسينسيو_فالباك_رونير_شغّل": "xdoctest.utils.util_asyncio.FallbackRunner.run",
    "كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO": "xdoctest.utils.util_stream.TeeStringIO",
    "كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO_اكتب": "xdoctest.utils.util_stream.TeeStringIO.write",
    "كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO_فلوش": "xdoctest.utils.util_stream.TeeStringIO.flush",
    "كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO_فيلينو": "xdoctest.utils.util_stream.TeeStringIO.fileno",
    "كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO_يساتي": "xdoctest.utils.util_stream.TeeStringIO.isatty",
    "كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_تدفق": "xdoctest.utils.util_stream.CaptureStream",
    "كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت": "xdoctest.utils.util_stream.CaptureStdout",
    "كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت_أغلق": "xdoctest.utils.util_stream.CaptureStdout.close",
    "كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت_إيقاف": "xdoctest.utils.util_stream.CaptureStdout.stop",
    "كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت_بدء": "xdoctest.utils.util_stream.CaptureStdout.start",
    "كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت_سجل_جزء": "xdoctest.utils.util_stream.CaptureStdout.log_part",
    "كسدوكتيست_وتيلس_وتيل_ديبريكاتيون_ستشيدول_ديبريكاتيون": "xdoctest.utils.util_deprecation.schedule_deprecation",
    "كسدوكتيست_وتيلس_وتيل_مسار_تيمب_دير": "xdoctest.utils.util_path.TempDir",
    "كسدوكتيست_وتيلس_وتيل_مسار_تيمب_دير_كلينوب": "xdoctest.utils.util_path.TempDir.cleanup",
    "كسدوكتيست_وتيلس_وتيل_مسار_تيمب_دير_ينسور": "xdoctest.utils.util_path.TempDir.ensure",
    "كسدوكتيست_وتيلس_وتيل_مسار_ينسوريدير": "xdoctest.utils.util_path.ensuredir",
    "كسدوكتيست_وتيلس_وتيل_ميسك_تيمب_دوكتيست": "xdoctest.utils.util_misc.TempDoctest",
    "كسدوكتيست_وتيلس_وتيل_ميسك_تيمب_مودول": "xdoctest.utils.util_misc.TempModule",
    "كسدوكتيست_وتيلس_وتيل_ميسك_تيمب_مودول_برينت_كونتينتس": "xdoctest.utils.util_misc.TempModule.print_contents",
    "كسدوكتيست_وتيلس_وتيل_ميكسينس_نيك_ريبر": "xdoctest.utils.util_mixins.NiceRepr",
    "كسدوكتيست_وتيلس_وتيل_نص_أضف_سطر_أرقام": "xdoctest.utils.util_str.add_line_numbers",
    "كسدوكتيست_وتيلس_وتيل_نص_ستريب_انسي": "xdoctest.utils.util_str.strip_ansi",
    "كسدوكتيست_وتيلس_وتيل_نص_كوديبلوك": "xdoctest.utils.util_str.codeblock",
    "كسدوكتيست_وتيلس_وتيل_نص_كولور_نص": "xdoctest.utils.util_str.color_text",
    "كسدوكتيست_وتيلس_وتيل_نص_هيغليغت_كود": "xdoctest.utils.util_str.highlight_code",
    "كسدوكتيست_وتيلس_وتيل_نص_يندينت": "xdoctest.utils.util_str.indent",
    "كسدوكتيست_وتيلس_وتيل_نص_ينسور_ونيكود": "xdoctest.utils.util_str.ensure_unicode",
    "كسدوكتيست_وتيلس_وتيل_نوتيبوك_سيل_ديليتير": "xdoctest.utils.util_notebook.CellDeleter",
    "كسدوكتيست_وتيلس_وتيل_نوتيبوك_سيل_ديليتير_فيسيت": "xdoctest.utils.util_notebook.CellDeleter.visit",
    "كسدوكتيست_وتيلس_وتيل_نوتيبوك_نوتيبوك_لودير": "xdoctest.utils.util_notebook.NotebookLoader",
    "كسدوكتيست_وتيلس_وتيل_نوتيبوك_نوتيبوك_لودير_حمّل_مودول": "xdoctest.utils.util_notebook.NotebookLoader.load_module",
    "كسدوكتيست_وتيلس_وتيل_نوتيبوك_يكسيكوت_نوتيبوك": "xdoctest.utils.util_notebook.execute_notebook",
    "كسدوكتيست_وتيلس_وتيل_نوتيبوك_يمبورت_نوتيبوك_فروم_مسار": "xdoctest.utils.util_notebook.import_notebook_from_path",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_بيثون_مسار_كونتيكست": "xdoctest.utils.util_import.PythonPathContext",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_قسّم_مودباث": "xdoctest.utils.util_import.split_modpath",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_مودباث_إلى_مودنام": "xdoctest.utils.util_import.modpath_to_modname",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_مودنام_إلى_مودباث": "xdoctest.utils.util_import.modname_to_modpath",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_نورماليز_مودباث": "xdoctest.utils.util_import.normalize_modpath",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_هل_مودنام_يمبورتابل": "xdoctest.utils.util_import.is_modname_importable",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_يمبورت_مودول_فروم_اسم": "xdoctest.utils.util_import.import_module_from_name",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_يمبورت_مودول_فروم_مسار": "xdoctest.utils.util_import.import_module_from_path",
    "كسدوكتيست_يكسيبتيونس_دوكتيست_بارس_خطأ": "xdoctest.exceptions.DoctestParseError",
    "كسدوكتيست_يكسيبتيونس_مالفورميد_دوكستر": "xdoctest.exceptions.MalformedDocstr",
    "كسدوكتيست_يكسيبتيونس_يكسيت_تيست_استثناء": "xdoctest.exceptions.ExitTestException",
    "كسدوكتيست_يكسيبتيونس_يكسيستينج_يفينت_لوب_خطأ": "xdoctest.exceptions.ExistingEventLoopError",
    "كسدوكتيست_يكسيبتيونس_ينكومبليت_بارس_خطأ": "xdoctest.exceptions.IncompleteParseError",
}

XDOCTEST_CONSTS = {
    "كسدوكتيست_تشيكير_بلانكلين_ماركير": "xdoctest.checker.BLANKLINE_MARKER",
    "كسدوكتيست_تشيكير_يليبسيس_ماركير": "xdoctest.checker.ELLIPSIS_MARKER",
    "كسدوكتيست_جلوبال_حالة_DEBUG": "xdoctest.global_state.DEBUG",
    "كسدوكتيست_جلوبال_حالة_DEBUG_CORE": "xdoctest.global_state.DEBUG_CORE",
    "كسدوكتيست_جلوبال_حالة_DEBUG_بارسير": "xdoctest.global_state.DEBUG_PARSER",
    "كسدوكتيست_جلوبال_حالة_DEBUG_دوكتيست": "xdoctest.global_state.DEBUG_DOCTEST",
    "كسدوكتيست_جلوبال_حالة_DEBUG_رونير": "xdoctest.global_state.DEBUG_RUNNER",
    "كسدوكتيست_دوكتيست_يكسامبل_CO_كوراوتين": "xdoctest.doctest_example.CO_COROUTINE",
    "كسدوكتيست_دوكتيست_يكسامبل_TYPE_تشيكينج": "xdoctest.doctest_example.TYPE_CHECKING",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ونكنون_FPATH": "xdoctest.doctest_example.DocTest.UNKNOWN_FPATH",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ونكنون_كالنام": "xdoctest.doctest_example.DocTest.UNKNOWN_CALLNAME",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ونكنون_مودباث": "xdoctest.doctest_example.DocTest.UNKNOWN_MODPATH",
    "كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ونكنون_مودنام": "xdoctest.doctest_example.DocTest.UNKNOWN_MODNAME",
    "كسدوكتيست_ستاتيك_اناليسيس_IS_PY_GE_308": "xdoctest.static_analysis.IS_PY_GE_308",
    "كسدوكتيست_ستاتيك_اناليسيس_IS_PY_GE_312": "xdoctest.static_analysis.IS_PY_GE_312",
    "كسدوكتيست_ستاتيك_اناليسيس_IS_PY_LT_314": "xdoctest.static_analysis.IS_PY_LT_314",
    "كسدوكتيست_ستاتيك_اناليسيس_PLAT_IMPL": "xdoctest.static_analysis.PLAT_IMPL",
    "كسدوكتيست_وتيلس_وتيل_نص_NO_COLOR": "xdoctest.utils.util_str.NO_COLOR",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_IS_PY_GE_308": "xdoctest.utils.util_import.IS_PY_GE_308",
    "كسدوكتيست_وتيلس_وتيل_يمبورت_IS_PY_LT_314": "xdoctest.utils.util_import.IS_PY_LT_314",
}

IMPORT_MODULES = ['xdoctest', 'xdoctest.checker', 'xdoctest.core', 'xdoctest.demo', 'xdoctest.directive', 'xdoctest.docstr.docscrape_google', 'xdoctest.doctest_example', 'xdoctest.doctest_part', 'xdoctest.dynamic_analysis', 'xdoctest.exceptions', 'xdoctest.global_state', 'xdoctest.parser', 'xdoctest.plugin', 'xdoctest.runner', 'xdoctest.static_analysis', 'xdoctest.utils.util_asyncio', 'xdoctest.utils.util_deprecation', 'xdoctest.utils.util_import', 'xdoctest.utils.util_misc', 'xdoctest.utils.util_mixins', 'xdoctest.utils.util_notebook', 'xdoctest.utils.util_path', 'xdoctest.utils.util_str', 'xdoctest.utils.util_stream']
IMPORT_CHECK = r"(?<![\w.])(?:xdoctest)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XDOCTEST_HELP = [
    "# xdoctest - مكتبة xdoctest للغة APL",
]

_XDOCTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xdoctest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XDOCTEST_CONSTS:
        return XDOCTEST_CONSTS[word]
    if word in XDOCTEST_FUNCS:
        return XDOCTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XDOCTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XDOCTEST_TOKEN.sub(_xdoctest_replace, text)
