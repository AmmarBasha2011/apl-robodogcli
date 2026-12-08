"""مولّد تلقائياً — مكتبة robodogcli لـ APL.

مكتبة robodog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية robodog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBODOGCLI_FUNCS = {
    "روبودوج_برومبت_بويلدير_برومبت_بويلدير": "robodog.prompt_builder.PromptBuilder",
    "روبودوج_برومبت_بويلدير_برومبت_بويلدير_بويلد_تاسك_برومبت": "robodog.prompt_builder.PromptBuilder.build_task_prompt",
    "روبودوج_برومبت_بويلدير_برومبت_بويلدير_بويلد_تاسك_برومبتب": "robodog.prompt_builder.PromptBuilder.build_task_promptb",
    "روبودوج_تاسك_بارسير_تاسك_بارسير": "robodog.task_parser.TaskParser",
    "روبودوج_تاسك_بارسير_تاسك_بارسير_بارس_أساس_دير": "robodog.task_parser.TaskParser.parse_base_dir",
    "روبودوج_تاسك_بارسير_تاسك_بارسير_بارس_تاسكس_فروم_ملف": "robodog.task_parser.TaskParser.parse_tasks_from_file",
    "روبودوج_تاسك_ماناجير_تاسك_أساس": "robodog.task_manager.TaskBase",
    "روبودوج_تاسك_ماناجير_تاسك_أساس_فورمات_سوماري": "robodog.task_manager.TaskBase.format_summary",
    "روبودوج_تاسك_ماناجير_تاسك_ماناجير": "robodog.task_manager.TaskManager",
    "روبودوج_تاسك_ماناجير_تاسك_ماناجير_اكتب_ملف": "robodog.task_manager.TaskManager.write_file",
    "روبودوج_تاسك_ماناجير_تاسك_ماناجير_بدء_تاسك": "robodog.task_manager.TaskManager.start_task",
    "روبودوج_تاسك_ماناجير_تاسك_ماناجير_بدء_كوميت_تاسك": "robodog.task_manager.TaskManager.start_commit_task",
    "روبودوج_تاسك_ماناجير_تاسك_ماناجير_كومبليت_تاسك": "robodog.task_manager.TaskManager.complete_task",
    "روبودوج_تاسك_ماناجير_تاسك_ماناجير_كومبليت_كوميت_تاسك": "robodog.task_manager.TaskManager.complete_commit_task",
    "روبودوج_ديف_سيرفيك_ديف_سيرفيك": "robodog.diff_service.DiffService",
    "روبودوج_ديف_سيرفيك_ديف_سيرفيك_جينيرات_سيد_حسب_سيد_ديف": "robodog.diff_service.DiffService.generate_side_by_side_diff",
    "روبودوج_ديف_سيرفيك_ديف_سيرفيك_جينيرات_يمبروفيد_مد_ديف": "robodog.diff_service.DiffService.generate_improved_md_diff",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك": "robodog.file_service.FileService",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_ألحق_ملف": "robodog.file_service.FileService.append_file",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_احذف_دير": "robodog.file_service.FileService.delete_dir",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_احذف_ملف": "robodog.file_service.FileService.delete_file",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_اكتب_ملف": "robodog.file_service.FileService.write_file",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_انسخ_ملف": "robodog.file_service.FileService.copy_file",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_بيناري_اقرأ": "robodog.file_service.FileService.binary_read",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_جد_فيليس_حسب_باتيرن": "robodog.file_service.FileService.find_files_by_pattern",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_جد_ماتشينج_ملف": "robodog.file_service.FileService.find_matching_file",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_ريسولف_مسار": "robodog.file_service.FileService.resolve_path",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_رينام": "robodog.file_service.FileService.rename",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_ساف_اقرأ_ملف": "robodog.file_service.FileService.safe_read_file",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_سيرتش_فيليس": "robodog.file_service.FileService.search_files",
    "روبودوج_ملف_سيرفيك_ملف_سيرفيك_ينسور_دير": "robodog.file_service.FileService.ensure_dir",
    "روبودوج_ملف_واتشير_ملف_واتشير": "robodog.file_watcher.FileWatcher",
    "روبودوج_ملف_واتشير_ملف_واتشير_أضف_ملف": "robodog.file_watcher.FileWatcher.add_file",
    "روبودوج_ملف_واتشير_ملف_واتشير_إيقاف": "robodog.file_watcher.FileWatcher.stop",
    "روبودوج_ملف_واتشير_ملف_واتشير_بدء": "robodog.file_watcher.FileWatcher.start",
    "روبودوج_ملف_واتشير_ملف_واتشير_يجنور_التالي_تشانج": "robodog.file_watcher.FileWatcher.ignore_next_change",
    "روبودوج_موديلس_تاسك_موديل": "robodog.models.TaskModel",
    "روبودوج_موديلس_تاسك_موديل_موديل_بوست_ينيت": "robodog.models.TaskModel.model_post_init",
    "روبودوج_موديلس_تشانج": "robodog.models.Change",
    "روبودوج_موديلس_تشانجيس_قائمة": "robodog.models.ChangesList",
    "روبودوج_موديلس_تضمين_سبيك": "robodog.models.IncludeSpec",
    "روبودوج_موديلس_روت_موديل_قائمة_تشانج": "robodog.models.RootModel[List[Change]]",
}

ROBODOGCLI_CONSTS = {
}

IMPORT_MODULES = ['robodog', 'robodog.diff_service', 'robodog.file_service', 'robodog.file_watcher', 'robodog.models', 'robodog.prompt_builder', 'robodog.task_manager', 'robodog.task_parser']
IMPORT_CHECK = r"(?<![\w.])(?:robodog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBODOGCLI_HELP = [
    "# robodogcli - مكتبة robodog للغة APL",
]

_ROBODOGCLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robodogcli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBODOGCLI_CONSTS:
        return ROBODOGCLI_CONSTS[word]
    if word in ROBODOGCLI_FUNCS:
        return ROBODOGCLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBODOGCLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBODOGCLI_TOKEN.sub(_robodogcli_replace, text)
