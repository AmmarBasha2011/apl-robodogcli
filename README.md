# مكتبة robodogcli للغة APL

مكتبة robodog للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `robodog`.

## التثبيت

```
عمار مكتبة تحميل robodogcli
```

أو من داخل مشروعك:

```apl
استورد robodog
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `robodog`، فلازم تكون متسطبة:

```
pip install robodogcli
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روبودوج_برومبت_بويلدير_برومبت_بويلدير` | `robodog.prompt_builder.PromptBuilder` | دالة |
| `روبودوج_برومبت_بويلدير_برومبت_بويلدير_بويلد_تاسك_برومبت` | `robodog.prompt_builder.PromptBuilder.build_task_prompt` | دالة |
| `روبودوج_برومبت_بويلدير_برومبت_بويلدير_بويلد_تاسك_برومبتب` | `robodog.prompt_builder.PromptBuilder.build_task_promptb` | دالة |
| `روبودوج_تاسك_بارسير_تاسك_بارسير` | `robodog.task_parser.TaskParser` | دالة |
| `روبودوج_تاسك_بارسير_تاسك_بارسير_بارس_أساس_دير` | `robodog.task_parser.TaskParser.parse_base_dir` | دالة |
| `روبودوج_تاسك_بارسير_تاسك_بارسير_بارس_تاسكس_فروم_ملف` | `robodog.task_parser.TaskParser.parse_tasks_from_file` | دالة |
| `روبودوج_تاسك_ماناجير_تاسك_أساس` | `robodog.task_manager.TaskBase` | دالة |
| `روبودوج_تاسك_ماناجير_تاسك_أساس_فورمات_سوماري` | `robodog.task_manager.TaskBase.format_summary` | دالة |
| `روبودوج_تاسك_ماناجير_تاسك_ماناجير` | `robodog.task_manager.TaskManager` | دالة |
| `روبودوج_تاسك_ماناجير_تاسك_ماناجير_اكتب_ملف` | `robodog.task_manager.TaskManager.write_file` | دالة |
| `روبودوج_تاسك_ماناجير_تاسك_ماناجير_بدء_تاسك` | `robodog.task_manager.TaskManager.start_task` | دالة |
| `روبودوج_تاسك_ماناجير_تاسك_ماناجير_بدء_كوميت_تاسك` | `robodog.task_manager.TaskManager.start_commit_task` | دالة |
| `روبودوج_تاسك_ماناجير_تاسك_ماناجير_كومبليت_تاسك` | `robodog.task_manager.TaskManager.complete_task` | دالة |
| `روبودوج_تاسك_ماناجير_تاسك_ماناجير_كومبليت_كوميت_تاسك` | `robodog.task_manager.TaskManager.complete_commit_task` | دالة |
| `روبودوج_ديف_سيرفيك_ديف_سيرفيك` | `robodog.diff_service.DiffService` | دالة |
| `روبودوج_ديف_سيرفيك_ديف_سيرفيك_جينيرات_سيد_حسب_سيد_ديف` | `robodog.diff_service.DiffService.generate_side_by_side_diff` | دالة |
| `روبودوج_ديف_سيرفيك_ديف_سيرفيك_جينيرات_يمبروفيد_مد_ديف` | `robodog.diff_service.DiffService.generate_improved_md_diff` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك` | `robodog.file_service.FileService` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_ألحق_ملف` | `robodog.file_service.FileService.append_file` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_احذف_دير` | `robodog.file_service.FileService.delete_dir` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_احذف_ملف` | `robodog.file_service.FileService.delete_file` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_اكتب_ملف` | `robodog.file_service.FileService.write_file` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_انسخ_ملف` | `robodog.file_service.FileService.copy_file` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_بيناري_اقرأ` | `robodog.file_service.FileService.binary_read` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_جد_فيليس_حسب_باتيرن` | `robodog.file_service.FileService.find_files_by_pattern` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_جد_ماتشينج_ملف` | `robodog.file_service.FileService.find_matching_file` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_ريسولف_مسار` | `robodog.file_service.FileService.resolve_path` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_رينام` | `robodog.file_service.FileService.rename` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_ساف_اقرأ_ملف` | `robodog.file_service.FileService.safe_read_file` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_سيرتش_فيليس` | `robodog.file_service.FileService.search_files` | دالة |
| `روبودوج_ملف_سيرفيك_ملف_سيرفيك_ينسور_دير` | `robodog.file_service.FileService.ensure_dir` | دالة |
| `روبودوج_ملف_واتشير_ملف_واتشير` | `robodog.file_watcher.FileWatcher` | دالة |
| `روبودوج_ملف_واتشير_ملف_واتشير_أضف_ملف` | `robodog.file_watcher.FileWatcher.add_file` | دالة |
| `روبودوج_ملف_واتشير_ملف_واتشير_إيقاف` | `robodog.file_watcher.FileWatcher.stop` | دالة |
| `روبودوج_ملف_واتشير_ملف_واتشير_بدء` | `robodog.file_watcher.FileWatcher.start` | دالة |
| `روبودوج_ملف_واتشير_ملف_واتشير_يجنور_التالي_تشانج` | `robodog.file_watcher.FileWatcher.ignore_next_change` | دالة |
| `روبودوج_موديلس_تاسك_موديل` | `robodog.models.TaskModel` | دالة |
| `روبودوج_موديلس_تاسك_موديل_موديل_بوست_ينيت` | `robodog.models.TaskModel.model_post_init` | دالة |
| `روبودوج_موديلس_تشانج` | `robodog.models.Change` | دالة |
| `روبودوج_موديلس_تشانجيس_قائمة` | `robodog.models.ChangesList` | دالة |
| `روبودوج_موديلس_تضمين_سبيك` | `robodog.models.IncludeSpec` | دالة |
| `روبودوج_موديلس_روت_موديل_قائمة_تشانج` | `robodog.models.RootModel[List[Change]]` | دالة |
