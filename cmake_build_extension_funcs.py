"""مولّد تلقائياً — مكتبة cmake_build_extension لـ APL.

مكتبة cmake_build_extension للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cmake_build_extension، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CMAKE_BUILD_EXTENSION_FUNCS = {
    "كماك_بويلد_يكستينسيون_بويلد_يكست_خيار_أضف_جديد_بويلد_يكست_خيار": "cmake_build_extension.build_ext_option.add_new_build_ext_option",
    "كماك_بويلد_يكستينسيون_بويلد_يكست_خيار_بويلد_يكست_خيار": "cmake_build_extension.build_ext_option.BuildExtOption",
    "كماك_بويلد_يكستينسيون_بويلد_يكستينسيون_بويلد_يكستينسيون": "cmake_build_extension.build_extension.BuildExtension",
    "كماك_بويلد_يكستينسيون_بويلد_يكستينسيون_بويلد_يكستينسيون_بويلد_يكستينسيون": "cmake_build_extension.build_extension.BuildExtension.build_extension",
    "كماك_بويلد_يكستينسيون_بويلد_يكستينسيون_بويلد_يكستينسيون_شغّل": "cmake_build_extension.build_extension.BuildExtension.run",
    "كماك_بويلد_يكستينسيون_بويلد_يكستينسيون_بويلد_يكستينسيون_فيناليز_خيارات": "cmake_build_extension.build_extension.BuildExtension.finalize_options",
    "كماك_بويلد_يكستينسيون_بويلد_يكستينسيون_بويلد_يكستينسيون_مدّد_كماك_بريفيكس_مسار": "cmake_build_extension.build_extension.BuildExtension.extend_cmake_prefix_path",
    "كماك_بويلد_يكستينسيون_بويلد_يكستينسيون_بويلد_يكستينسيون_ينيتياليز_خيارات": "cmake_build_extension.build_extension.BuildExtension.initialize_options",
    "كماك_بويلد_يكستينسيون_بويلد_يكستينسيون_ينف": "cmake_build_extension.build_extension_env",
    "كماك_بويلد_يكستينسيون_سديست_كوماند_جيت_سديست_ABC": "cmake_build_extension.sdist_command.GitSdistABC",
    "كماك_بويلد_يكستينسيون_سديست_كوماند_جيت_سديست_ABC_جلب_سديست_فيليس": "cmake_build_extension.sdist_command.GitSdistABC.get_sdist_files",
    "كماك_بويلد_يكستينسيون_سديست_كوماند_جيت_سديست_ABC_ماك_ريليس_تري": "cmake_build_extension.sdist_command.GitSdistABC.make_release_tree",
    "كماك_بويلد_يكستينسيون_سديست_كوماند_جيت_سديست_تري": "cmake_build_extension.sdist_command.GitSdistTree",
    "كماك_بويلد_يكستينسيون_سديست_كوماند_جيت_سديست_تري_جلب_سديست_فيليس": "cmake_build_extension.sdist_command.GitSdistTree.get_sdist_files",
    "كماك_بويلد_يكستينسيون_سديست_كوماند_جيت_سديست_فولدير": "cmake_build_extension.sdist_command.GitSdistFolder",
    "كماك_بويلد_يكستينسيون_سديست_كوماند_جيت_سديست_فولدير_جلب_سديست_فيليس": "cmake_build_extension.sdist_command.GitSdistFolder.get_sdist_files",
    "كماك_بويلد_يكستينسيون_كماك_يكستينسيون_C_ماك_يكستينسيون": "cmake_build_extension.cmake_extension.CMakeExtension",
}

CMAKE_BUILD_EXTENSION_CONSTS = {
}

IMPORT_MODULES = ['cmake_build_extension', 'cmake_build_extension.build_ext_option', 'cmake_build_extension.build_extension', 'cmake_build_extension.cmake_extension', 'cmake_build_extension.sdist_command']
IMPORT_CHECK = r"(?<![\w.])(?:cmake_build_extension)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CMAKE_BUILD_EXTENSION_HELP = [
    "# cmake_build_extension - مكتبة cmake_build_extension للغة APL",
]

_CMAKE_BUILD_EXTENSION_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cmake_build_extension_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CMAKE_BUILD_EXTENSION_CONSTS:
        return CMAKE_BUILD_EXTENSION_CONSTS[word]
    if word in CMAKE_BUILD_EXTENSION_FUNCS:
        return CMAKE_BUILD_EXTENSION_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CMAKE_BUILD_EXTENSION_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CMAKE_BUILD_EXTENSION_TOKEN.sub(_cmake_build_extension_replace, text)
