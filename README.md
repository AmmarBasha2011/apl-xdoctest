Last updated: 2026-12-04

# مكتبة xdoctest للغة APL

مكتبة xdoctest للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xdoctest`.

## التثبيت

```
عمار مكتبة تحميل xdoctest
```

أو من داخل مشروعك:

```apl
استورد xdoctest
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xdoctest`، فلازم تكون متسطبة:

```
pip install xdoctest
```

## الكلمات اللي بتضيفها

**171 عنصراً عربياً** (الدوال: 151، الثوابت: 20).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسدوكتيست_بارسير_دوكتيست_بارسير` | `xdoctest.parser.DoctestParser` | دالة |
| `كسدوكتيست_بارسير_دوكتيست_بارسير_بارس` | `xdoctest.parser.DoctestParser.parse` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_تيكستفيل` | `xdoctest.plugin.XDoctestTextfile` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_تيكستفيل_كوليكت` | `xdoctest.plugin.XDoctestTextfile.collect` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_عنصر` | `xdoctest.plugin.XDoctestItem` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_عنصر_رونتيست` | `xdoctest.plugin.XDoctestItem.runtest` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_عنصر_ريبر_فيلور` | `xdoctest.plugin.XDoctestItem.repr_failure` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_عنصر_ريبورتينفو` | `xdoctest.plugin.XDoctestItem.reportinfo` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_عنصر_سيتوب` | `xdoctest.plugin.XDoctestItem.setup` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_عنصر_فروم_بارينت` | `xdoctest.plugin.XDoctestItem.from_parent` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_مودول` | `xdoctest.plugin.XDoctestModule` | دالة |
| `كسدوكتيست_بلوجين_X_دوكتيست_مودول_كوليكت` | `xdoctest.plugin.XDoctestModule.collect` | دالة |
| `كسدوكتيست_بلوجين_بيتيست_ادوبتيون` | `xdoctest.plugin.pytest_addoption` | دالة |
| `كسدوكتيست_بلوجين_بيتيست_كوليكت_ملف` | `xdoctest.plugin.pytest_collect_file` | دالة |
| `كسدوكتيست_بلوجين_بيتيست_كونفيجور` | `xdoctest.plugin.pytest_configure` | دالة |
| `كسدوكتيست_بلوجين_ريبر_فيل_X_دوكتيست` | `xdoctest.plugin.ReprFailXDoctest` | دالة |
| `كسدوكتيست_بلوجين_ريبر_فيل_X_دوكتيست_توتيرمينال` | `xdoctest.plugin.ReprFailXDoctest.toterminal` | دالة |
| `كسدوكتيست_تشيكير_احذف_بلانكلين_ماركير` | `xdoctest.checker.remove_blankline_marker` | دالة |
| `كسدوكتيست_تشيكير_تشيك_استثناء` | `xdoctest.checker.check_exception` | دالة |
| `كسدوكتيست_تشيكير_تشيك_اوتبوت` | `xdoctest.checker.check_output` | دالة |
| `كسدوكتيست_تشيكير_تشيك_جوت_فس_وانت` | `xdoctest.checker.check_got_vs_want` | دالة |
| `كسدوكتيست_تشيكير_جوت_وانت_استثناء` | `xdoctest.checker.GotWantException` | دالة |
| `كسدوكتيست_تشيكير_جوت_وانت_استثناء_اوتبوت_ريبر_فرق` | `xdoctest.checker.GotWantException.output_repr_difference` | دالة |
| `كسدوكتيست_تشيكير_جوت_وانت_استثناء_اوتبوت_فرق` | `xdoctest.checker.GotWantException.output_difference` | دالة |
| `كسدوكتيست_تشيكير_نورماليز` | `xdoctest.checker.normalize` | دالة |
| `كسدوكتيست_تشيكير_يكستراكت_جوت_ريبر_استثناء` | `xdoctest.checker.ExtractGotReprException` | دالة |
| `كسدوكتيست_تشيكير_يكستراكت_يكسك_وانت` | `xdoctest.checker.extract_exc_want` | دالة |
| `كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء` | `xdoctest.doctest_part.DoctestPart` | دالة |
| `كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء_تشيك` | `xdoctest.doctest_part.DoctestPart.check` | دالة |
| `كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء_فورمات_جزء` | `xdoctest.doctest_part.DoctestPart.format_part` | دالة |
| `كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء_كومبيلابل_ساورك` | `xdoctest.doctest_part.DoctestPart.compilable_source` | دالة |
| `كسدوكتيست_دوكتيست_جزء_دوكتيست_جزء_يملك_أي_كود` | `xdoctest.doctest_part.DoctestPart.has_any_code` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست` | `xdoctest.doctest_example.DocTest` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_انيثينج_ران` | `xdoctest.doctest_example.DocTest.anything_ran` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ريبر_فيلور` | `xdoctest.doctest_example.DocTest.repr_failure` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_شغّل` | `xdoctest.doctest_example.DocTest.run` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_فورمات_أجزاء` | `xdoctest.doctest_example.DocTest.format_parts` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_فورمات_سرك` | `xdoctest.doctest_example.DocTest.format_src` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_فيليد_سطر_وفسيت` | `xdoctest.doctest_example.DocTest.failed_line_offset` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_فيليد_لينينو` | `xdoctest.doctest_example.DocTest.failed_lineno` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_هل_ديسابليد` | `xdoctest.doctest_example.DocTest.is_disabled` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_وانتس` | `xdoctest.doctest_example.DocTest.wants` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوكتيست_إعداد` | `xdoctest.doctest_example.DoctestConfig` | دالة |
| `كسدوكتيست_دوكتيست_يكسامبل_دوكتيست_إعداد_جيتفالوي` | `xdoctest.doctest_example.DoctestConfig.getvalue` | دالة |
| `كسدوكتيست_دوكستر_دوكسكراب_جوجل_بارس_جوجل_ارجبلوك` | `xdoctest.docstr.docscrape_google.parse_google_argblock` | دالة |
| `كسدوكتيست_دوكستر_دوكسكراب_جوجل_بارس_جوجل_ارجس` | `xdoctest.docstr.docscrape_google.parse_google_args` | دالة |
| `كسدوكتيست_دوكستر_دوكسكراب_جوجل_بارس_جوجل_ريتبلوك` | `xdoctest.docstr.docscrape_google.parse_google_retblock` | دالة |
| `كسدوكتيست_دوكستر_دوكسكراب_جوجل_بارس_جوجل_ريتورنس` | `xdoctest.docstr.docscrape_google.parse_google_returns` | دالة |
| `كسدوكتيست_دوكستر_دوكسكراب_جوجل_دوك_بلوك` | `xdoctest.docstr.docscrape_google.DocBlock` | دالة |
| `كسدوكتيست_دوكستر_دوكسكراب_جوجل_قسّم_جوجل_دوكبلوكس` | `xdoctest.docstr.docscrape_google.split_google_docblocks` | دالة |
| `كسدوكتيست_ديريكتيف_بارس_ديريكتيف_وبتستر` | `xdoctest.directive.parse_directive_optstr` | دالة |
| `كسدوكتيست_ديريكتيف_ديريكتيف` | `xdoctest.directive.Directive` | دالة |
| `كسدوكتيست_ديريكتيف_ديريكتيف_يفيكت` | `xdoctest.directive.Directive.effect` | دالة |
| `كسدوكتيست_ديريكتيف_ديريكتيف_يفيكتس` | `xdoctest.directive.Directive.effects` | دالة |
| `كسدوكتيست_ديريكتيف_ديريكتيف_يكستراكت` | `xdoctest.directive.Directive.extract` | دالة |
| `كسدوكتيست_ديريكتيف_رونتيم_حالة` | `xdoctest.directive.RuntimeState` | دالة |
| `كسدوكتيست_ديريكتيف_رونتيم_حالة_إلى_قاموس` | `xdoctest.directive.RuntimeState.to_dict` | دالة |
| `كسدوكتيست_ديريكتيف_رونتيم_حالة_حدّث` | `xdoctest.directive.RuntimeState.update` | دالة |
| `كسدوكتيست_ديريكتيف_رونتيم_حالة_ضبط_ريبورت_ستيل` | `xdoctest.directive.RuntimeState.set_report_style` | دالة |
| `كسدوكتيست_ديريكتيف_رونتيم_حالة_قاموس` | `xdoctest.directive.RuntimeStateDict` | دالة |
| `كسدوكتيست_ديريكتيف_ناميد` | `xdoctest.directive.named` | دالة |
| `كسدوكتيست_ديريكتيف_يفيكت` | `xdoctest.directive.Effect` | دالة |
| `كسدوكتيست_ديمو_مي_كلاس` | `xdoctest.demo.MyClass` | دالة |
| `كسدوكتيست_ديمو_مي_كلاس_دائماً_فيلس` | `xdoctest.demo.MyClass.always_fails` | دالة |
| `كسدوكتيست_ديمو_مي_كلاس_ديمو` | `xdoctest.demo.MyClass.demo` | دالة |
| `كسدوكتيست_ديمو_ميفونك` | `xdoctest.demo.myfunc` | دالة |
| `كسدوكتيست_ديناميك_اناليسيس_بارس_ديناميك_كالديفس` | `xdoctest.dynamic_analysis.parse_dynamic_calldefs` | دالة |
| `كسدوكتيست_ديناميك_اناليسيس_تكرار_مودول_دوكتيستابليس` | `xdoctest.dynamic_analysis.iter_module_doctestables` | دالة |
| `كسدوكتيست_ديناميك_اناليسيس_جلب_بارينت_فرام` | `xdoctest.dynamic_analysis.get_parent_frame` | دالة |
| `كسدوكتيست_ديناميك_اناليسيس_جلب_ستاك_فرام` | `xdoctest.dynamic_analysis.get_stack_frame` | دالة |
| `كسدوكتيست_ديناميك_اناليسيس_هل_ديفينيد_حسب_مودول` | `xdoctest.dynamic_analysis.is_defined_by_module` | دالة |
| `كسدوكتيست_رونير_جاثير_دوكتيستس` | `xdoctest.runner.gather_doctests` | دالة |
| `كسدوكتيست_رونير_دوكتيست_كالابل` | `xdoctest.runner.doctest_callable` | دالة |
| `كسدوكتيست_رونير_دوكتيست_مودول` | `xdoctest.runner.doctest_module` | دالة |
| `كسدوكتيست_رونير_سجل` | `xdoctest.runner.log` | دالة |
| `كسدوكتيست_رونير_ونديفينيد_ناميس` | `xdoctest.runner.undefined_names` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_استدعاء_ديف_نود` | `xdoctest.static_analysis.CallDefNode` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_بارس_ستاتيك_قيمة` | `xdoctest.static_analysis.parse_static_value` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_بارس_ستاتيك_كالديفس` | `xdoctest.static_analysis.parse_static_calldefs` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_بارس_كالديفس` | `xdoctest.static_analysis.parse_calldefs` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_باكاج_مودباثس` | `xdoctest.static_analysis.package_modpaths` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور` | `xdoctest.static_analysis.TopLevelVisitor` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_بارس` | `xdoctest.static_analysis.TopLevelVisitor.parse` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_بروسيس_فينيشيد` | `xdoctest.static_analysis.TopLevelVisitor.process_finished` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_سينتاكس_تري` | `xdoctest.static_analysis.TopLevelVisitor.syntax_tree` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت` | `xdoctest.static_analysis.TopLevelVisitor.visit` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_اسيجن` | `xdoctest.static_analysis.TopLevelVisitor.visit_Assign` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `xdoctest.static_analysis.TopLevelVisitor.visit_AsyncFunctionDef` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_فونكتيون_ديف` | `xdoctest.static_analysis.TopLevelVisitor.visit_FunctionDef` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_كلاس_ديف` | `xdoctest.static_analysis.TopLevelVisitor.visit_ClassDef` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_مودول` | `xdoctest.static_analysis.TopLevelVisitor.visit_Module` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_توب_ليفيل_فيسيتور_فيسيت_يف` | `xdoctest.static_analysis.TopLevelVisitor.visit_If` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_هل_بالانسيد_ستاتيمينت` | `xdoctest.static_analysis.is_balanced_statement` | دالة |
| `كسدوكتيست_ستاتيك_اناليسيس_يكستراكت_كومينتس` | `xdoctest.static_analysis.extract_comments` | دالة |
| `كسدوكتيست_كور_بارس_اوتو_دوكستر_يكسامبليس` | `xdoctest.core.parse_auto_docstr_examples` | دالة |
| `كسدوكتيست_كور_بارس_جوجل_دوكستر_يكسامبليس` | `xdoctest.core.parse_google_docstr_examples` | دالة |
| `كسدوكتيست_كور_بارس_دوكتيستابليس` | `xdoctest.core.parse_doctestables` | دالة |
| `كسدوكتيست_كور_بارس_دوكستر_يكسامبليس` | `xdoctest.core.parse_docstr_examples` | دالة |
| `كسدوكتيست_كور_بارس_فريفورم_دوكستر_يكسامبليس` | `xdoctest.core.parse_freeform_docstr_examples` | دالة |
| `كسدوكتيست_كور_بارس_كالديفس` | `xdoctest.core.parse_calldefs` | دالة |
| `كسدوكتيست_كور_باكاج_كالديفس` | `xdoctest.core.package_calldefs` | دالة |
| `كسدوكتيست_وتيلس_وتيل_اسينسيو_رونينج` | `xdoctest.utils.util_asyncio.running` | دالة |
| `كسدوكتيست_وتيلس_وتيل_اسينسيو_فالباك_رونير` | `xdoctest.utils.util_asyncio.FallbackRunner` | دالة |
| `كسدوكتيست_وتيلس_وتيل_اسينسيو_فالباك_رونير_أغلق` | `xdoctest.utils.util_asyncio.FallbackRunner.close` | دالة |
| `كسدوكتيست_وتيلس_وتيل_اسينسيو_فالباك_رونير_شغّل` | `xdoctest.utils.util_asyncio.FallbackRunner.run` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO` | `xdoctest.utils.util_stream.TeeStringIO` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO_اكتب` | `xdoctest.utils.util_stream.TeeStringIO.write` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO_فلوش` | `xdoctest.utils.util_stream.TeeStringIO.flush` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO_فيلينو` | `xdoctest.utils.util_stream.TeeStringIO.fileno` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_تي_نص_IO_يساتي` | `xdoctest.utils.util_stream.TeeStringIO.isatty` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_تدفق` | `xdoctest.utils.util_stream.CaptureStream` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت` | `xdoctest.utils.util_stream.CaptureStdout` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت_أغلق` | `xdoctest.utils.util_stream.CaptureStdout.close` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت_إيقاف` | `xdoctest.utils.util_stream.CaptureStdout.stop` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت_بدء` | `xdoctest.utils.util_stream.CaptureStdout.start` | دالة |
| `كسدوكتيست_وتيلس_وتيل_تدفق_كابتور_ستداوت_سجل_جزء` | `xdoctest.utils.util_stream.CaptureStdout.log_part` | دالة |
| `كسدوكتيست_وتيلس_وتيل_ديبريكاتيون_ستشيدول_ديبريكاتيون` | `xdoctest.utils.util_deprecation.schedule_deprecation` | دالة |
| `كسدوكتيست_وتيلس_وتيل_مسار_تيمب_دير` | `xdoctest.utils.util_path.TempDir` | دالة |
| `كسدوكتيست_وتيلس_وتيل_مسار_تيمب_دير_كلينوب` | `xdoctest.utils.util_path.TempDir.cleanup` | دالة |
| `كسدوكتيست_وتيلس_وتيل_مسار_تيمب_دير_ينسور` | `xdoctest.utils.util_path.TempDir.ensure` | دالة |
| `كسدوكتيست_وتيلس_وتيل_مسار_ينسوريدير` | `xdoctest.utils.util_path.ensuredir` | دالة |
| `كسدوكتيست_وتيلس_وتيل_ميسك_تيمب_دوكتيست` | `xdoctest.utils.util_misc.TempDoctest` | دالة |
| `كسدوكتيست_وتيلس_وتيل_ميسك_تيمب_مودول` | `xdoctest.utils.util_misc.TempModule` | دالة |
| `كسدوكتيست_وتيلس_وتيل_ميسك_تيمب_مودول_برينت_كونتينتس` | `xdoctest.utils.util_misc.TempModule.print_contents` | دالة |
| `كسدوكتيست_وتيلس_وتيل_ميكسينس_نيك_ريبر` | `xdoctest.utils.util_mixins.NiceRepr` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نص_أضف_سطر_أرقام` | `xdoctest.utils.util_str.add_line_numbers` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نص_ستريب_انسي` | `xdoctest.utils.util_str.strip_ansi` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نص_كوديبلوك` | `xdoctest.utils.util_str.codeblock` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نص_كولور_نص` | `xdoctest.utils.util_str.color_text` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نص_هيغليغت_كود` | `xdoctest.utils.util_str.highlight_code` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نص_يندينت` | `xdoctest.utils.util_str.indent` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نص_ينسور_ونيكود` | `xdoctest.utils.util_str.ensure_unicode` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نوتيبوك_سيل_ديليتير` | `xdoctest.utils.util_notebook.CellDeleter` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نوتيبوك_سيل_ديليتير_فيسيت` | `xdoctest.utils.util_notebook.CellDeleter.visit` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نوتيبوك_نوتيبوك_لودير` | `xdoctest.utils.util_notebook.NotebookLoader` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نوتيبوك_نوتيبوك_لودير_حمّل_مودول` | `xdoctest.utils.util_notebook.NotebookLoader.load_module` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نوتيبوك_يكسيكوت_نوتيبوك` | `xdoctest.utils.util_notebook.execute_notebook` | دالة |
| `كسدوكتيست_وتيلس_وتيل_نوتيبوك_يمبورت_نوتيبوك_فروم_مسار` | `xdoctest.utils.util_notebook.import_notebook_from_path` | دالة |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_بيثون_مسار_كونتيكست` | `xdoctest.utils.util_import.PythonPathContext` | دالة |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_قسّم_مودباث` | `xdoctest.utils.util_import.split_modpath` | دالة |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_مودباث_إلى_مودنام` | `xdoctest.utils.util_import.modpath_to_modname` | دالة |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_مودنام_إلى_مودباث` | `xdoctest.utils.util_import.modname_to_modpath` | دالة |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_نورماليز_مودباث` | `xdoctest.utils.util_import.normalize_modpath` | دالة |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_هل_مودنام_يمبورتابل` | `xdoctest.utils.util_import.is_modname_importable` | دالة |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_يمبورت_مودول_فروم_اسم` | `xdoctest.utils.util_import.import_module_from_name` | دالة |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_يمبورت_مودول_فروم_مسار` | `xdoctest.utils.util_import.import_module_from_path` | دالة |
| `كسدوكتيست_يكسيبتيونس_دوكتيست_بارس_خطأ` | `xdoctest.exceptions.DoctestParseError` | دالة |
| `كسدوكتيست_يكسيبتيونس_مالفورميد_دوكستر` | `xdoctest.exceptions.MalformedDocstr` | دالة |
| `كسدوكتيست_يكسيبتيونس_يكسيت_تيست_استثناء` | `xdoctest.exceptions.ExitTestException` | دالة |
| `كسدوكتيست_يكسيبتيونس_يكسيستينج_يفينت_لوب_خطأ` | `xdoctest.exceptions.ExistingEventLoopError` | دالة |
| `كسدوكتيست_يكسيبتيونس_ينكومبليت_بارس_خطأ` | `xdoctest.exceptions.IncompleteParseError` | دالة |
| `كسدوكتيست_تشيكير_بلانكلين_ماركير` | `xdoctest.checker.BLANKLINE_MARKER` | ثابت |
| `كسدوكتيست_تشيكير_يليبسيس_ماركير` | `xdoctest.checker.ELLIPSIS_MARKER` | ثابت |
| `كسدوكتيست_جلوبال_حالة_DEBUG` | `xdoctest.global_state.DEBUG` | ثابت |
| `كسدوكتيست_جلوبال_حالة_DEBUG_CORE` | `xdoctest.global_state.DEBUG_CORE` | ثابت |
| `كسدوكتيست_جلوبال_حالة_DEBUG_بارسير` | `xdoctest.global_state.DEBUG_PARSER` | ثابت |
| `كسدوكتيست_جلوبال_حالة_DEBUG_دوكتيست` | `xdoctest.global_state.DEBUG_DOCTEST` | ثابت |
| `كسدوكتيست_جلوبال_حالة_DEBUG_رونير` | `xdoctest.global_state.DEBUG_RUNNER` | ثابت |
| `كسدوكتيست_دوكتيست_يكسامبل_CO_كوراوتين` | `xdoctest.doctest_example.CO_COROUTINE` | ثابت |
| `كسدوكتيست_دوكتيست_يكسامبل_TYPE_تشيكينج` | `xdoctest.doctest_example.TYPE_CHECKING` | ثابت |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ونكنون_FPATH` | `xdoctest.doctest_example.DocTest.UNKNOWN_FPATH` | ثابت |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ونكنون_كالنام` | `xdoctest.doctest_example.DocTest.UNKNOWN_CALLNAME` | ثابت |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ونكنون_مودباث` | `xdoctest.doctest_example.DocTest.UNKNOWN_MODPATH` | ثابت |
| `كسدوكتيست_دوكتيست_يكسامبل_دوك_تيست_ونكنون_مودنام` | `xdoctest.doctest_example.DocTest.UNKNOWN_MODNAME` | ثابت |
| `كسدوكتيست_ستاتيك_اناليسيس_IS_PY_GE_308` | `xdoctest.static_analysis.IS_PY_GE_308` | ثابت |
| `كسدوكتيست_ستاتيك_اناليسيس_IS_PY_GE_312` | `xdoctest.static_analysis.IS_PY_GE_312` | ثابت |
| `كسدوكتيست_ستاتيك_اناليسيس_IS_PY_LT_314` | `xdoctest.static_analysis.IS_PY_LT_314` | ثابت |
| `كسدوكتيست_ستاتيك_اناليسيس_PLAT_IMPL` | `xdoctest.static_analysis.PLAT_IMPL` | ثابت |
| `كسدوكتيست_وتيلس_وتيل_نص_NO_COLOR` | `xdoctest.utils.util_str.NO_COLOR` | ثابت |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_IS_PY_GE_308` | `xdoctest.utils.util_import.IS_PY_GE_308` | ثابت |
| `كسدوكتيست_وتيلس_وتيل_يمبورت_IS_PY_LT_314` | `xdoctest.utils.util_import.IS_PY_LT_314` | ثابت |
