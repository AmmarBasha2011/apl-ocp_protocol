Last updated: 2026-12-08

# مكتبة ocp_protocol للغة APL

مكتبة ocp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ocp`.

## التثبيت

```
عمار مكتبة تحميل ocp_protocol
```

أو من داخل مشروعك:

```apl
استورد ocp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ocp`، فلازم تكون متسطبة:

```
pip install ocp-protocol
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 35، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وكب_بروفيديرس_أساس_أساس_بروفيدير` | `ocp.providers.base.BaseProvider` | دالة |
| `وكب_بروفيديرس_أساس_أساس_بروفيدير_تشات` | `ocp.providers.base.BaseProvider.chat` | دالة |
| `وكب_بروفيديرس_أساس_بروفيدير_ريسبونس` | `ocp.providers.base.ProviderResponse` | دالة |
| `وكب_بروفيديرس_أساس_ميساج` | `ocp.providers.base.Message` | دالة |
| `وكب_بروفيديرس_أساس_ميساج_إلى_قاموس` | `ocp.providers.base.Message.to_dict` | دالة |
| `وكب_بروفيديرس_جروق_جروق_بروفيدير` | `ocp.providers.groq.GroqProvider` | دالة |
| `وكب_بروفيديرس_جروق_جروق_بروفيدير_تشات` | `ocp.providers.groq.GroqProvider.chat` | دالة |
| `وكب_بروفيديرس_موك_موك_بروفيدير` | `ocp.providers.mock.MockProvider` | دالة |
| `وكب_بروفيديرس_موك_موك_بروفيدير_تشات` | `ocp.providers.mock.MockProvider.chat` | دالة |
| `وكب_بروفيديرس_وبيني_كومبات_افتح_AI_كومبات_بروفيدير` | `ocp.providers.openai_compat.OpenAICompatProvider` | دالة |
| `وكب_بروفيديرس_وبيني_كومبات_افتح_AI_كومبات_بروفيدير_تشات` | `ocp.providers.openai_compat.OpenAICompatProvider.chat` | دالة |
| `وكب_بروفيديرس_ولاما_ولاما_بروفيدير` | `ocp.providers.ollama.OllamaProvider` | دالة |
| `وكب_بروفيديرس_ولاما_ولاما_بروفيدير_تشات` | `ocp.providers.ollama.OllamaProvider.chat` | دالة |
| `وكب_سكاليس_كومبوسيت_سكال_نتيجة` | `ocp.scales.composite.ScaleResult` | دالة |
| `وكب_سكاليس_كومبوسيت_سكال_نتيجة_إلى_قاموس` | `ocp.scales.composite.ScaleResult.to_dict` | دالة |
| `وكب_سكاليس_كومبوسيت_كومبوت_جوت_سكور` | `ocp.scales.composite.compute_gwt_score` | دالة |
| `وكب_سكاليس_كومبوسيت_كومبوت_كروس_تيست_كوهيرينك` | `ocp.scales.composite.compute_cross_test_coherence` | دالة |
| `وكب_سكاليس_كومبوسيت_كومبوت_كل_سكاليس` | `ocp.scales.composite.compute_all_scales` | دالة |
| `وكب_سكاليس_كومبوسيت_كومبوت_ني` | `ocp.scales.composite.compute_nii` | دالة |
| `وكب_سيرفير_دب_ليديربورد_DB` | `ocp.server.db.LeaderboardDB` | دالة |
| `وكب_سيرفير_دب_ليديربورد_DB_أدرج_نتيجة` | `ocp.server.db.LeaderboardDB.insert_result` | دالة |
| `وكب_سيرفير_دب_ليديربورد_DB_جلب_إحصاءات` | `ocp.server.db.LeaderboardDB.get_stats` | دالة |
| `وكب_سيرفير_دب_ليديربورد_DB_جلب_ليديربورد` | `ocp.server.db.LeaderboardDB.get_leaderboard` | دالة |
| `وكب_سيرفير_دب_ليديربورد_DB_جلب_نتيجة` | `ocp.server.db.LeaderboardDB.get_result` | دالة |
| `وكب_سيرفير_دب_ليديربورد_DB_يمبورت_فروم_دير` | `ocp.server.db.LeaderboardDB.import_from_dir` | دالة |
| `وكب_كلي_بادج_جينيرات_بادج` | `ocp.cli.badge.generate_badge` | دالة |
| `وكب_كلي_ريبورت_جينيرات_ريبورت` | `ocp.cli.report.generate_report` | دالة |
| `وكب_ينتيجراتيونس_هوجينجفاك_بوش_إلى_هوب` | `ocp.integrations.huggingface.push_to_hub` | دالة |
| `وكب_ينتيجراتيونس_هوجينجفاك_جينيرات_موديل_كارد_سيكتيون` | `ocp.integrations.huggingface.generate_model_card_section` | دالة |
| `وكب_ينجين_سيسيون_يفالواتيون_نتيجة` | `ocp.engine.session.EvaluationResult` | دالة |
| `وكب_ينجين_سيسيون_يفالواتيون_نتيجة_إلى_قاموس` | `ocp.engine.session.EvaluationResult.to_dict` | دالة |
| `وكب_ينجين_سيسيون_يفالواتيون_نتيجة_ساف` | `ocp.engine.session.EvaluationResult.save` | دالة |
| `وكب_ينجين_سيسيون_يفالواتيون_نتيجة_كومبوت_ليفيل` | `ocp.engine.session.EvaluationResult.compute_level` | دالة |
| `وكب_ينجين_ورتشيستراتور_OCP_ورتشيستراتور` | `ocp.engine.orchestrator.OCPOrchestrator` | دالة |
| `وكب_ينجين_ورتشيستراتور_OCP_ورتشيستراتور_شغّل` | `ocp.engine.orchestrator.OCPOrchestrator.run` | دالة |
| `وكب_بروفيديرس_جروق_GROQ_BASE_URL` | `ocp.providers.groq.GROQ_BASE_URL` | ثابت |
| `وكب_بروفيديرس_ولاما_افتراضي_BASE_URL` | `ocp.providers.ollama.DEFAULT_BASE_URL` | ثابت |
| `وكب_كلي_بادج_BADGE_SVG` | `ocp.cli.badge.BADGE_SVG` | ثابت |
| `وكب_كلي_ريبورت_TEST_سيكتيون` | `ocp.cli.report.TEST_SECTION` | ثابت |
| `وكب_كلي_ريبورت_ديمينسيون_ROW` | `ocp.cli.report.DIMENSION_ROW` | ثابت |
| `وكب_كلي_ريبورت_ريبورت_تيمبلات` | `ocp.cli.report.REPORT_TEMPLATE` | ثابت |
| `وكب_ينتيجراتيونس_هوجينجفاك_MODEL_CARD_سيكتيون` | `ocp.integrations.huggingface.MODEL_CARD_SECTION` | ثابت |
