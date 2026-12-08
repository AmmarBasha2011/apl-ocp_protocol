"""مولّد تلقائياً — مكتبة ocp_protocol لـ APL.

مكتبة ocp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ocp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OCP_PROTOCOL_FUNCS = {
    "وكب_بروفيديرس_أساس_أساس_بروفيدير": "ocp.providers.base.BaseProvider",
    "وكب_بروفيديرس_أساس_أساس_بروفيدير_تشات": "ocp.providers.base.BaseProvider.chat",
    "وكب_بروفيديرس_أساس_بروفيدير_ريسبونس": "ocp.providers.base.ProviderResponse",
    "وكب_بروفيديرس_أساس_ميساج": "ocp.providers.base.Message",
    "وكب_بروفيديرس_أساس_ميساج_إلى_قاموس": "ocp.providers.base.Message.to_dict",
    "وكب_بروفيديرس_جروق_جروق_بروفيدير": "ocp.providers.groq.GroqProvider",
    "وكب_بروفيديرس_جروق_جروق_بروفيدير_تشات": "ocp.providers.groq.GroqProvider.chat",
    "وكب_بروفيديرس_موك_موك_بروفيدير": "ocp.providers.mock.MockProvider",
    "وكب_بروفيديرس_موك_موك_بروفيدير_تشات": "ocp.providers.mock.MockProvider.chat",
    "وكب_بروفيديرس_وبيني_كومبات_افتح_AI_كومبات_بروفيدير": "ocp.providers.openai_compat.OpenAICompatProvider",
    "وكب_بروفيديرس_وبيني_كومبات_افتح_AI_كومبات_بروفيدير_تشات": "ocp.providers.openai_compat.OpenAICompatProvider.chat",
    "وكب_بروفيديرس_ولاما_ولاما_بروفيدير": "ocp.providers.ollama.OllamaProvider",
    "وكب_بروفيديرس_ولاما_ولاما_بروفيدير_تشات": "ocp.providers.ollama.OllamaProvider.chat",
    "وكب_سكاليس_كومبوسيت_سكال_نتيجة": "ocp.scales.composite.ScaleResult",
    "وكب_سكاليس_كومبوسيت_سكال_نتيجة_إلى_قاموس": "ocp.scales.composite.ScaleResult.to_dict",
    "وكب_سكاليس_كومبوسيت_كومبوت_جوت_سكور": "ocp.scales.composite.compute_gwt_score",
    "وكب_سكاليس_كومبوسيت_كومبوت_كروس_تيست_كوهيرينك": "ocp.scales.composite.compute_cross_test_coherence",
    "وكب_سكاليس_كومبوسيت_كومبوت_كل_سكاليس": "ocp.scales.composite.compute_all_scales",
    "وكب_سكاليس_كومبوسيت_كومبوت_ني": "ocp.scales.composite.compute_nii",
    "وكب_سيرفير_دب_ليديربورد_DB": "ocp.server.db.LeaderboardDB",
    "وكب_سيرفير_دب_ليديربورد_DB_أدرج_نتيجة": "ocp.server.db.LeaderboardDB.insert_result",
    "وكب_سيرفير_دب_ليديربورد_DB_جلب_إحصاءات": "ocp.server.db.LeaderboardDB.get_stats",
    "وكب_سيرفير_دب_ليديربورد_DB_جلب_ليديربورد": "ocp.server.db.LeaderboardDB.get_leaderboard",
    "وكب_سيرفير_دب_ليديربورد_DB_جلب_نتيجة": "ocp.server.db.LeaderboardDB.get_result",
    "وكب_سيرفير_دب_ليديربورد_DB_يمبورت_فروم_دير": "ocp.server.db.LeaderboardDB.import_from_dir",
    "وكب_كلي_بادج_جينيرات_بادج": "ocp.cli.badge.generate_badge",
    "وكب_كلي_ريبورت_جينيرات_ريبورت": "ocp.cli.report.generate_report",
    "وكب_ينتيجراتيونس_هوجينجفاك_بوش_إلى_هوب": "ocp.integrations.huggingface.push_to_hub",
    "وكب_ينتيجراتيونس_هوجينجفاك_جينيرات_موديل_كارد_سيكتيون": "ocp.integrations.huggingface.generate_model_card_section",
    "وكب_ينجين_سيسيون_يفالواتيون_نتيجة": "ocp.engine.session.EvaluationResult",
    "وكب_ينجين_سيسيون_يفالواتيون_نتيجة_إلى_قاموس": "ocp.engine.session.EvaluationResult.to_dict",
    "وكب_ينجين_سيسيون_يفالواتيون_نتيجة_ساف": "ocp.engine.session.EvaluationResult.save",
    "وكب_ينجين_سيسيون_يفالواتيون_نتيجة_كومبوت_ليفيل": "ocp.engine.session.EvaluationResult.compute_level",
    "وكب_ينجين_ورتشيستراتور_OCP_ورتشيستراتور": "ocp.engine.orchestrator.OCPOrchestrator",
    "وكب_ينجين_ورتشيستراتور_OCP_ورتشيستراتور_شغّل": "ocp.engine.orchestrator.OCPOrchestrator.run",
}

OCP_PROTOCOL_CONSTS = {
    "وكب_بروفيديرس_جروق_GROQ_BASE_URL": "ocp.providers.groq.GROQ_BASE_URL",
    "وكب_بروفيديرس_ولاما_افتراضي_BASE_URL": "ocp.providers.ollama.DEFAULT_BASE_URL",
    "وكب_كلي_بادج_BADGE_SVG": "ocp.cli.badge.BADGE_SVG",
    "وكب_كلي_ريبورت_TEST_سيكتيون": "ocp.cli.report.TEST_SECTION",
    "وكب_كلي_ريبورت_ديمينسيون_ROW": "ocp.cli.report.DIMENSION_ROW",
    "وكب_كلي_ريبورت_ريبورت_تيمبلات": "ocp.cli.report.REPORT_TEMPLATE",
    "وكب_ينتيجراتيونس_هوجينجفاك_MODEL_CARD_سيكتيون": "ocp.integrations.huggingface.MODEL_CARD_SECTION",
}

IMPORT_MODULES = ['ocp', 'ocp.cli.badge', 'ocp.cli.report', 'ocp.engine.orchestrator', 'ocp.engine.session', 'ocp.integrations.huggingface', 'ocp.providers.base', 'ocp.providers.groq', 'ocp.providers.mock', 'ocp.providers.ollama', 'ocp.providers.openai_compat', 'ocp.scales.composite', 'ocp.server.app', 'ocp.server.db']
IMPORT_CHECK = r"(?<![\w.])(?:ocp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OCP_PROTOCOL_HELP = [
    "# ocp_protocol - مكتبة ocp للغة APL",
]

_OCP_PROTOCOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ocp_protocol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OCP_PROTOCOL_CONSTS:
        return OCP_PROTOCOL_CONSTS[word]
    if word in OCP_PROTOCOL_FUNCS:
        return OCP_PROTOCOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OCP_PROTOCOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OCP_PROTOCOL_TOKEN.sub(_ocp_protocol_replace, text)
