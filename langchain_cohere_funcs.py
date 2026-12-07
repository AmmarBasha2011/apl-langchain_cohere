"""مولّد تلقائياً — مكتبة langchain_cohere لـ APL.

مكتبة langchain_cohere للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_cohere، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_COHERE_FUNCS = {
    "لانجتشين_كوهير_تشات_موديلس_تشات_كوهير": "langchain_cohere.chat_models.ChatCohere",
    "لانجتشين_كوهير_تشات_موديلس_تشات_كوهير_بيند_تولس": "langchain_cohere.chat_models.ChatCohere.bind_tools",
    "لانجتشين_كوهير_تشات_موديلس_تشات_كوهير_جلب_نوم_توكينس": "langchain_cohere.chat_models.ChatCohere.get_num_tokens",
    "لانجتشين_كوهير_تشات_موديلس_تشات_كوهير_موديل_بوست_ينيت": "langchain_cohere.chat_models.ChatCohere.model_post_init",
    "لانجتشين_كوهير_تشات_موديلس_تشات_كوهير_ويث_ستروكتوريد_اوتبوت": "langchain_cohere.chat_models.ChatCohere.with_structured_output",
    "لانجتشين_كوهير_تشات_موديلس_جلب_رول": "langchain_cohere.chat_models.get_role",
    "لانجتشين_كوهير_تشات_موديلس_جلب_رول_ف_2": "langchain_cohere.chat_models.get_role_v2",
    "لانجتشين_كوهير_تشات_موديلس_جلب_كوهير_تشات_ريكويست": "langchain_cohere.chat_models.get_cohere_chat_request",
    "لانجتشين_كوهير_تشات_موديلس_جلب_كوهير_تشات_ريكويست_ف_2": "langchain_cohere.chat_models.get_cohere_chat_request_v2",
    "لانجتشين_كوهير_راج_ريتريفيرس_كوهير_راج_ريتريفير": "langchain_cohere.rag_retrievers.CohereRagRetriever",
    "لانجتشين_كوهير_راج_ريتريفيرس_كوهير_راج_ريتريفير_موديل_بوست_ينيت": "langchain_cohere.rag_retrievers.CohereRagRetriever.model_post_init",
    "لانجتشين_كوهير_ريرانك_كوهير_ريرانك": "langchain_cohere.rerank.CohereRerank",
    "لانجتشين_كوهير_ريرانك_كوهير_ريرانك_ريرانك": "langchain_cohere.rerank.CohereRerank.rerank",
    "لانجتشين_كوهير_ريرانك_كوهير_ريرانك_فاليدات_موديل_سبيسيفيد": "langchain_cohere.rerank.CohereRerank.validate_model_specified",
    "لانجتشين_كوهير_ريرانك_كوهير_ريرانك_فاليدات_ينفيرونمينت": "langchain_cohere.rerank.CohereRerank.validate_environment",
    "لانجتشين_كوهير_ريرانك_كوهير_ريرانك_كومبريس_دوكومينتس": "langchain_cohere.rerank.CohereRerank.compress_documents",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_اجينت_إنشاء_كوهير_ريكت_اجينت": "langchain_cohere.react_multi_hop.agent.create_cohere_react_agent",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_بارسينج_بارس_اكتيونس": "langchain_cohere.react_multi_hop.parsing.parse_actions",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_بارسينج_بارس_انسوير_ويث_بريفيكسيس": "langchain_cohere.react_multi_hop.parsing.parse_answer_with_prefixes",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_بارسينج_بارس_جسونيفيد_تول_وس_جينيراتيون": "langchain_cohere.react_multi_hop.parsing.parse_jsonified_tool_use_generation",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_بارسينج_بارس_سيتاتيونس": "langchain_cohere.react_multi_hop.parsing.parse_citations",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_بارسينج_كوهير_تولس_ريكت_اجينت_اوتبوت_بارسير": "langchain_cohere.react_multi_hop.parsing.CohereToolsReactAgentOutputParser",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_بارسينج_كوهير_تولس_ريكت_اجينت_اوتبوت_بارسير_بارس": "langchain_cohere.react_multi_hop.parsing.CohereToolsReactAgentOutputParser.parse",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_برومبت_إنشاء_ديريكتلي_انسوير_تول": "langchain_cohere.react_multi_hop.prompt.create_directly_answer_tool",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_برومبت_ريندير_تول": "langchain_cohere.react_multi_hop.prompt.render_tool",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_برومبت_ريندير_رول": "langchain_cohere.react_multi_hop.prompt.render_role",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_برومبت_ريندير_ستروكتوريد_بريمبل": "langchain_cohere.react_multi_hop.prompt.render_structured_preamble",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_برومبت_ريندير_ميساجيس": "langchain_cohere.react_multi_hop.prompt.render_messages",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_برومبت_ريندير_وبسيرفاتيونس": "langchain_cohere.react_multi_hop.prompt.render_observations",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_برومبت_ريندير_ينتيرميديات_ستيبس": "langchain_cohere.react_multi_hop.prompt.render_intermediate_steps",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_برومبت_كونفيرت_إلى_دوكومينتس": "langchain_cohere.react_multi_hop.prompt.convert_to_documents",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_برومبت_مولتي_هوب_برومبت": "langchain_cohere.react_multi_hop.prompt.multi_hop_prompt",
    "لانجتشين_كوهير_كومون_كوهير_سيتاتيون": "langchain_cohere.common.CohereCitation",
    "لانجتشين_كوهير_كوهير_اجينت_أساس_اوتبوت_بارسير_اتحاد_قائمة_اجينت_اكتيون_اجينت_فينيش": "langchain_cohere.cohere_agent.BaseOutputParser[Union[List[AgentAction], AgentFinish]]",
    "لانجتشين_كوهير_لمس_أساس_كوهير": "langchain_cohere.llms.BaseCohere",
    "لانجتشين_كوهير_لمس_أساس_كوهير_فاليدات_ينفيرونمينت": "langchain_cohere.llms.BaseCohere.validate_environment",
    "لانجتشين_كوهير_لمس_اكومبليتيون_ويث_إعادة_محاولة": "langchain_cohere.llms.acompletion_with_retry",
    "لانجتشين_كوهير_لمس_كومبليتيون_ويث_إعادة_محاولة": "langchain_cohere.llms.completion_with_retry",
    "لانجتشين_كوهير_لمس_كوهير": "langchain_cohere.llms.Cohere",
    "لانجتشين_كوهير_لمس_ينفورك_إيقاف_توكينس": "langchain_cohere.llms.enforce_stop_tokens",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس": "langchain_cohere.embeddings.CohereEmbeddings",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_ايمبيد": "langchain_cohere.embeddings.CohereEmbeddings.aembed",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_ايمبيد_دوكومينتس": "langchain_cohere.embeddings.CohereEmbeddings.aembed_documents",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_ايمبيد_كويري": "langchain_cohere.embeddings.CohereEmbeddings.aembed_query",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_ايمبيد_ويث_إعادة_محاولة": "langchain_cohere.embeddings.CohereEmbeddings.aembed_with_retry",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_فاليدات_موديل_سبيسيفيد": "langchain_cohere.embeddings.CohereEmbeddings.validate_model_specified",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_فاليدات_ينفيرونمينت": "langchain_cohere.embeddings.CohereEmbeddings.validate_environment",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_يمبيد": "langchain_cohere.embeddings.CohereEmbeddings.embed",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_يمبيد_دوكومينتس": "langchain_cohere.embeddings.CohereEmbeddings.embed_documents",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_يمبيد_كويري": "langchain_cohere.embeddings.CohereEmbeddings.embed_query",
    "لانجتشين_كوهير_يمبيدينجس_كوهير_يمبيدينجس_يمبيد_ويث_إعادة_محاولة": "langchain_cohere.embeddings.CohereEmbeddings.embed_with_retry",
}

LANGCHAIN_COHERE_CONSTS = {
    "لانجتشين_كوهير_راج_ريتريفيرس_TYPE_تشيكينج": "langchain_cohere.rag_retrievers.TYPE_CHECKING",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_اجينت_اوتبوت_KEY": "langchain_cohere.react_multi_hop.agent.OUTPUT_KEY",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_اجينت_جراونديد_انسوير_KEY": "langchain_cohere.react_multi_hop.agent.GROUNDED_ANSWER_KEY",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_بارسينج_اوتبوت_KEY": "langchain_cohere.react_multi_hop.parsing.OUTPUT_KEY",
    "لانجتشين_كوهير_ريكت_مولتي_هوب_بارسينج_جراونديد_انسوير_KEY": "langchain_cohere.react_multi_hop.parsing.GROUNDED_ANSWER_KEY",
    "لانجتشين_كوهير_لمس_TYPE_تشيكينج": "langchain_cohere.llms.TYPE_CHECKING",
}

IMPORT_MODULES = ['langchain_cohere', 'langchain_cohere.chat_models', 'langchain_cohere.cohere_agent', 'langchain_cohere.common', 'langchain_cohere.embeddings', 'langchain_cohere.llms', 'langchain_cohere.rag_retrievers', 'langchain_cohere.react_multi_hop.agent', 'langchain_cohere.react_multi_hop.parsing', 'langchain_cohere.react_multi_hop.prompt', 'langchain_cohere.rerank']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_cohere)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_COHERE_HELP = [
    "# langchain_cohere - مكتبة langchain_cohere للغة APL",
]

_LANGCHAIN_COHERE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_cohere_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_COHERE_CONSTS:
        return LANGCHAIN_COHERE_CONSTS[word]
    if word in LANGCHAIN_COHERE_FUNCS:
        return LANGCHAIN_COHERE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_COHERE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_COHERE_TOKEN.sub(_langchain_cohere_replace, text)
