"""Маршрут до слабого B1 до конца февраля.

Объединяет 4 принципа ускоренного обучения под словацкий язык:
  1. Персональный план на 7 дней (на базе реального прогресса и ошибок из БД).
  2. Быстрый старт 80/20 (7 опорных тем до B1 + что игнорировать + главное упражнение).
  3. Симулятор реальных ошибок (ситуации без теории -> наводящий вопрос -> ответ со 2-й попытки).
  4. Детектор скрытых пробелов (5 каверзных «простых» вопросов + жёсткий разбор базы).

Работает 100% локально и мгновенно (не требует AI_API_KEY).
"""

from __future__ import annotations

import calendar
import random
from datetime import date
from typing import Any, Dict, List, Optional

from app import content as content_mod
from app import db
from app.scoring import RESULT_ACCENTS, RESULT_BAD, RESULT_OK, RESULT_TYPO, grade_text, missing_accents
from app.utils import add_stats

TARGET_B1_LESSONS = 18  # первая половина B1 + весь A1 и A2 = уверенный «слабый B1»
TARGET_WORDS = 600


def target_february_date(today: Optional[date] = None) -> date:
    """Ближайший конец февраля (28/29 февраля)."""
    now = today or date.today()
    year = now.year if (now.month < 2 or (now.month == 2 and now.day <= 28)) else now.year + 1
    last_day = calendar.monthrange(year, 2)[1]
    return date(year, 2, last_day)


# --------------------------------------------------------------------------- #
# 1. Быстрый старт 80/20 («Взлом кривой обучения»)
# --------------------------------------------------------------------------- #
FAST_TRACK: Dict[str, Any] = {
    "pillars": [
        {
            "n": 1,
            "title": "Глагол byť и отрицание",
            "level": "A1",
            "core": "som / si / je / sme / ste / sú; отрицание — nie som, nie je (НЕ «neje» и НЕ «on nie som»!).",
            "example": "Nie som unavený. On nie je doma.",
        },
        {
            "n": 2,
            "title": "Частица sa / si — строго на 2-м месте",
            "level": "A1",
            "core": "В словацком возвратное sa/si не приклеивается к глаголу, а стоит вторым членом фразы.",
            "example": "Volám sa Ivan. Dnes sa učím po slovensky.",
        },
        {
            "n": 3,
            "title": "Три главных падежа: Вин., Предл., Род.",
            "level": "A2",
            "core": "Вин.: -a → -u (vidím knihu), одуш. м.р. +a (brata). Предл.: v/na/o (v škole, na stanici). Род.: bez/od/do и счёт (2–4 roky, 5+ rokov).",
            "example": "Kúpil som kávu na stanici. Mám 20 rokov.",
        },
        {
            "n": 4,
            "title": "Прошедшее время на -l (без som в 3-м лице!)",
            "level": "A2",
            "core": "1-е и 2-е лицо со связкой (bol som, robili sme), а 3-е лицо — БЕЗ связки: on bol, ona išla, oni boli.",
            "example": "Včera som pracoval, ale brat bol doma.",
        },
        {
            "n": 5,
            "title": "Будущее время: budem + инфинитив и pôjdem",
            "level": "A2",
            "core": "Несовершенный вид: budem čítať. Движение: pôjdem (пойду), prídem (приду).",
            "example": "Zajtra pôjdem do školy a budem sa učiť.",
        },
        {
            "n": 6,
            "title": "Модальные глаголы + вежливое by (ключ к B1)",
            "level": "B1",
            "core": "chcem / môžem / musím + инфинитив. Вежливая просьба и планы: chcel by som, mohol by si.",
            "example": "Chcel by som sa opýtať na termín skúšky.",
        },
        {
            "n": 7,
            "title": "Диакритика, которая меняет смысл",
            "level": "A1",
            "core": "Долгие гласные (á é í ó ú ý) и мягкие (č ď ľ ň š ť ž) — это разные звуки и слова: byt (квартира) ≠ byť (быть).",
            "example": "Hľadám nový byt, chcem byť blízko centra.",
        },
    ],
    "ignore": [
        "Не зубри сразу все 6 падежей таблицами — на слабом B1 достаточно 3 базовых в живых фразах.",
        "Не трогай книжные причастия, деепричастия и редкие исключения B2.",
        "Не трать недели на «идеальный акцент» — важнее ударение на 1-й слог и чёткие долгие гласные.",
        "Не переводи дословно с русского: проверяй ложных друзей (čerstvý = свежий, pozor = внимание, zapamätať si = запомнить).",
    ],
    "drill_70": {
        "title": "Упражнение «впереди 70% учеников» (10 минут в день)",
        "steps": [
            "Каждый вечер вслух (без переводчика!) скажи 5 фраз о своём дне по схеме: «Dnes som…», «Chcem…», «Zajtra pôjdem…», «Myslím si, že…», «Chcel by som…».",
            "На слове, которого не знаешь — не лезь сразу в словарь, опиши его простыми словами по-словацки.",
            "После этого запиши 2–3 недостающих слова в «Слова → Мои карточки» — завтра они сами придут на повторение.",
        ],
    },
}


# --------------------------------------------------------------------------- #
# 2. Симулятор реальных ошибок (слайд #2)
# --------------------------------------------------------------------------- #
SIMULATOR_SCENARIOS: List[Dict[str, Any]] = [
    {
        "id": "sim_age",
        "level": "A1",
        "category": "Знакомство",
        "situation": "Тебя спрашивают в деканате: «Koľko máte rokov?» Тебе 20 лет.",
        "prompt": "Ответь по-словацки: «Мне 20 лет.»",
        "answers": ["Mám 20 rokov.", "Mám dvadsať rokov.", "Mám 20 rokov", "Mám dvadsať rokov"],
        "canonical": "Mám 20 rokov.",
        "hint": "Проверь глагол (в словацком возраст «имеют», а не «мне есть») и окончание слова «год» после 5+.",
        "rule": "Возраст в словацком: Mám … rokov (для 2–4: roky, для 5 и больше: rokov).",
        "tag": "genitive",
    },
    {
        "id": "sim_neg_he",
        "level": "A1",
        "category": "Знакомство",
        "situation": "Друг спрашивает, словак ли твой брат. Нужно сказать, что он не из Словакии.",
        "prompt": "Напиши: «Он не дома.»",
        "answers": ["On nie je doma.", "Nie je doma.", "On nie je doma", "Nie je doma"],
        "canonical": "On nie je doma.",
        "hint": "Подумай: какая форма глагола byť нужна для 3-го лица (он/она) в отрицании? Точно ли «som»?",
        "rule": "Отрицание byť: ja nie som, ty nie si, on/ona nie je (НЕ «nie som» и НЕ «neje»).",
        "tag": "verb_form",
    },
    {
        "id": "sim_sa_order",
        "level": "A1",
        "category": "Учёба",
        "situation": "Ты рассказываешь преподавателю, что сегодня учишь словацкий.",
        "prompt": "Переведи: «Сегодня я учусь по-словацки.» (используй: dnes, učiť sa, po slovensky)",
        "answers": [
            "Dnes sa učím po slovensky.",
            "Dnes sa učím po slovensky",
            "Učím sa dnes po slovensky.",
            "Učím sa dnes po slovensky",
        ],
        "canonical": "Dnes sa učím po slovensky.",
        "hint": "Посчитай, на каком месте в предложении стоит частица «sa». В словацком она тяготеет строго ко 2-му месту!",
        "rule": "Возвратная частица sa/si стоит на 2-й позиции: Dnes sa učím… (а не «Dnes učím sa»).",
        "tag": "sa_verb",
    },
    {
        "id": "sim_cafe",
        "level": "A2",
        "category": "Кафе",
        "situation": "Ты в кофейне в Братиславе. Официант подходит к столику.",
        "prompt": "Вежливо закажи: «Я бы хотел один кофе без сахара, пожалуйста.»",
        "answers": [
            "Chcel by som jednu kávu bez cukru, prosím.",
            "Chcel by som kávu bez cukru, prosím.",
            "Chcela by som jednu kávu bez cukru, prosím.",
            "Chcela by som kávu bez cukru, prosím.",
            "Dal by som si kávu bez cukru, prosím.",
            "Prosím si kávu bez cukru.",
        ],
        "canonical": "Chcel by som kávu bez cukru, prosím.",
        "hint": "Проверь три вещи: вежливую конструкцию «chcel by som», винительный падеж «káva → ?» и родительный после «bez».",
        "rule": "Вежливый заказ: Chcel by som + Винительный (kávu) + bez + Родительный (cukru).",
        "tag": "accusative",
    },
    {
        "id": "sim_station",
        "level": "A2",
        "category": "Вокзал",
        "situation": "Ты на вокзале, нужно купить билет до Кошице.",
        "prompt": "Спроси в кассе: «Один билет до Кошице, пожалуйста.»",
        "answers": [
            "Jeden lístok do Košíc, prosím.",
            "Prosím si jeden lístok do Košíc.",
            "Chcel by som jeden lístok do Košíc.",
            "Jeden lístok do Košíc",
        ],
        "canonical": "Jeden lístok do Košíc, prosím.",
        "hint": "Как будет «билет» по-словацки (не путай с «билет»!) и какая форма у Košice после предлога «do»?",
        "rule": "Билет = lístok (с долгим í). После «do» нужен родительный падеж: do Košíc.",
        "tag": "diacritics",
    },
    {
        "id": "sim_past_3rd",
        "level": "A2",
        "category": "Прошедшее",
        "situation": "Ты объясняешь, почему коллега не пришёл на пару.",
        "prompt": "Напиши: «Вчера он был больной.» (chorý)",
        "answers": [
            "Včera bol chorý.",
            "Včera bol chorý",
            "On bol včera chorý.",
            "On včera bol chorý.",
        ],
        "canonical": "Včera bol chorý.",
        "hint": "В 3-м лице прошедшего времени нужна ли связка «je» или «som»? Проверь, нет ли лишнего слова.",
        "rule": "В 3-м лице прошедшего времени связка НЕ ставится: bol, bola, bolo, boli (НЕ «je bol»).",
        "tag": "past_tense",
    },
    {
        "id": "sim_future_go",
        "level": "A2",
        "category": "Планы",
        "situation": "Сосед спрашивает, куда ты идёшь завтра утром.",
        "prompt": "Ответь: «Завтра я пойду в университет.» (na univerzitu / do školy)",
        "answers": [
            "Zajtra pôjdem na univerzitu.",
            "Zajtra pôjdem do školy.",
            "Zajtra pôjdem na univerzitu",
            "Zajtra pôjdem do školy",
        ],
        "canonical": "Zajtra pôjdem na univerzitu.",
        "hint": "Глагол «пойти» в будущем времени не строится через «budem ísť» — у него своя форма с ô!",
        "rule": "Будущее от ísť — pôjdem, pôjdeš, pôjde (пишется с ô, произносится «пуойдем»).",
        "tag": "future",
    },
    {
        "id": "sim_false_friend",
        "level": "A2",
        "category": "Магазин",
        "situation": "В пекарне продавец говорит: «Tento chlieb je čerstvý.» Тебе нужен именно свежий хлеб.",
        "prompt": "Ответь: «Отлично, возьму свежий хлеб.» (výborne, vezmem si / kúpim si)",
        "answers": [
            "Výborne, vezmem si čerstvý chlieb.",
            "Výborne, kúpim si čerstvý chlieb.",
            "Výborne, zoberiem si čerstvý chlieb.",
            "Vezmem si čerstvý chlieb.",
            "Kúpim si čerstvý chlieb.",
        ],
        "canonical": "Výborne, vezmem si čerstvý chlieb.",
        "hint": "Ложный друг: «čerstvý» в словацком — это НЕ «чёрствый», а «свежий»! И не забудь «si» на 2-м месте.",
        "rule": "čerstvý = свежий (а чёрствый — starý / tvrdý). После вводного слова «si» идёт за глаголом: vezmem si.",
        "tag": "spelling",
    },
    {
        "id": "sim_dekanat",
        "level": "B1",
        "category": "Вуз (TUKE/UNIZA)",
        "situation": "Тебе нужно вежливо спросить в учебном отделе о сроке подачи документов.",
        "prompt": "Напиши: «Я бы хотел спросить о документах.» (opýtať sa na dokumenty)",
        "answers": [
            "Chcel by som sa opýtať na dokumenty.",
            "Chcela by som sa opýtať na dokumenty.",
            "Chcel by som sa opýtať na dokumenty",
            "Chcela by som sa opýtať na dokumenty",
        ],
        "canonical": "Chcel by som sa opýtať na dokumenty.",
        "hint": "Проверь порядок служебных слов после «chcel»: сначала «by», потом «som», потом «sa»!",
        "rule": "Жёсткий порядок клитик в B1: Chcel + by + som + sa + opýtať na + Вин. (dokumenty).",
        "tag": "order",
    },
    {
        "id": "sim_reason_b1",
        "level": "B1",
        "category": "Аргументация B1",
        "situation": "На собеседовании спрашивают, почему ты учишь словацкий.",
        "prompt": "Ответь: «Я учу словацкий, потому что хочу учиться в Словакии.»",
        "answers": [
            "Učím sa po slovensky, pretože chcem študovať na Slovensku.",
            "Učím sa slovenčinu, pretože chcem študovať na Slovensku.",
            "Učím sa po slovensky, lebo chcem študovať na Slovensku.",
            "Učím sa slovenčinu, lebo chcem študovať na Slovensku.",
        ],
        "canonical": "Učím sa po slovensky, pretože chcem študovať na Slovensku.",
        "hint": "Вспомни союз «потому что» (pretože / lebo) и предлог со страной Slovensko — «v» или «na»?",
        "rule": "Со Словакией ВСЕГДА предлог «na»: na Slovensku (в Словакии), na Slovensko (в Словакию).",
        "tag": "locative",
    },
]


# --------------------------------------------------------------------------- #
# 3. Детектор скрытых пробелов (слайд #5)
# --------------------------------------------------------------------------- #
GAP_QUESTIONS: List[Dict[str, Any]] = [
    {
        "id": "gap_1",
        "level": "A1",
        "prompt": "Как правильно сказать «Он не студент»?",
        "options": ["On nie som študent", "On nie je študent", "On neje študent", "On nemá študent"],
        "answer": 1,
        "gap": "Путаница в отрицании глагола byť (3-е лицо). В речи это сразу выдаёт нулевой уровень.",
        "fix_level": "A1",
        "tag": "verb_form",
    },
    {
        "id": "gap_2",
        "level": "A1",
        "prompt": "Где правильный порядок слов?",
        "options": [
            "Dnes učím sa po slovensky",
            "Dnes sa učím po slovensky",
            "Sa dnes učím po slovensky",
            "Dnes po slovensky sa učím",
        ],
        "answer": 1,
        "gap": "Нарушение закона 2-го места для частицы sa/si — самая частая калька с русского.",
        "fix_level": "A1",
        "tag": "sa_verb",
    },
    {
        "id": "gap_3",
        "level": "A2",
        "prompt": "В пекарне написано «Čerstvý chlieb». Что это значит?",
        "options": ["Чёрствый хлеб", "Свежий хлеб", "Белый хлеб", "Сладкий хлеб"],
        "answer": 1,
        "gap": "Ловушка ложных друзей переводчика: мозг подставляет русское значение вместо словацкого.",
        "fix_level": "A2",
        "tag": "spelling",
    },
    {
        "id": "gap_4",
        "level": "A2",
        "prompt": "Как сказать «в Словакии»?",
        "options": ["v Slovensku", "na Slovensku", "do Slovenska", "vo Slovensku"],
        "answer": 1,
        "gap": "Незнание базового предлога с названием страны: со Slovensko всегда используется «na».",
        "fix_level": "A2",
        "tag": "locative",
    },
    {
        "id": "gap_5",
        "level": "A2",
        "prompt": "Выбери правильную фразу: «Мне 19 лет».",
        "options": ["Som 19 rokov", "Mám 19 roky", "Mám 19 rokov", "Je mi 19 rokov"],
        "answer": 2,
        "gap": "Ошибка в конструкции возраста (mám) или в родительном множественном (2–4 roky, 5+ rokov).",
        "fix_level": "A2",
        "tag": "genitive",
    },
    {
        "id": "gap_6",
        "level": "A2",
        "prompt": "Как правильно в прошедшем времени: «Она была в школе»?",
        "options": ["Ona je bola v škole", "Ona bola v škole", "Ona som bola v škole", "Ona bol v škole"],
        "answer": 1,
        "gap": "Лишняя связка в 3-м лице прошедшего времени — частый перенос правила с 1-го лица.",
        "fix_level": "A2",
        "tag": "past_tense",
    },
    {
        "id": "gap_7",
        "level": "A2",
        "prompt": "Чем отличаются слова «byt» и «byť»?",
        "options": [
            "Ничем, это одно слово",
            "byt = квартира, byť = быть",
            "byt = быть, byť = бить",
            "byt = быт, byť = квартира",
        ],
        "answer": 1,
        "gap": "Недооценка диакритики: потеря мягкого знака (ť) буквально меняет смысл слова.",
        "fix_level": "A1",
        "tag": "diacritics",
    },
    {
        "id": "gap_8",
        "level": "B1",
        "prompt": "Как вежливо сказать «Я бы хотел спросить»?",
        "options": [
            "Chcel som by sa opýtať",
            "Chcel by som sa opýtať",
            "By som chcel sa opýtať",
            "Chcel sa by som opýtať",
        ],
        "answer": 1,
        "gap": "Плавающий порядок клитик (by + som + sa) — главный маркер перехода с A2 на B1.",
        "fix_level": "B1",
        "tag": "order",
    },
    {
        "id": "gap_9",
        "level": "B1",
        "prompt": "Какой союз нужен в фразе «Когда я приду домой, я позвоню»?",
        "options": ["Kedy prídem domov, zavolám", "Keď prídem domov, zavolám", "Kde prídem domov, zavolám", "Že prídem domov, zavolám"],
        "answer": 1,
        "gap": "Путаница kedy (вопрос: когда?) vs keď (союз: когда/если) — типичная ошибка русскоязычных на B1.",
        "fix_level": "B1",
        "tag": "grammar",
    },
    {
        "id": "gap_10",
        "level": "B1",
        "prompt": "Как правильно сказать «Завтра я пойду на вокзал»?",
        "options": [
            "Zajtra budem ísť na stanicu",
            "Zajtra pôjdem na stanicu",
            "Zajtra idem v stanicu",
            "Zajtra pôjdem na stanici",
        ],
        "answer": 1,
        "gap": "Калька «budem ísť» вместо pôjdem или путаница направления (na stanicu — Вин.) с местом (na stanici — Предл.).",
        "fix_level": "A2",
        "tag": "future",
    },
]


# --------------------------------------------------------------------------- #
# Логика маршрута и 7-дневного плана
# --------------------------------------------------------------------------- #
DAY_TEMPLATES = [
    {
        "focus": "Уроки + база",
        "criterion": "≥80% точности в уроках и 0 пропущенных мягких/долгих букв",
        "avoid": "Не перескакивай на B2 и не зубри таблицы падежей отдельно от фраз.",
    },
    {
        "focus": "Слова + уши",
        "criterion": "Закрыть все карточки на повторение + добавить 15 новых слов",
        "avoid": "Не учи слова молча глазами — проговаривай каждое слово вслух с ударением на 1-й слог.",
    },
    {
        "focus": "Симулятор ошибок",
        "criterion": "Пройти 3 реальные ситуации в симуляторе без подсказки со 2-й попытки",
        "avoid": "Не подглядывай в переводчик до первой попытки — ошибка сейчас экономит часы потом.",
    },
    {
        "focus": "Грамматика в деле",
        "criterion": "Пройти уроки дня + 1 мини-тест на закрепление",
        "avoid": "Не читай правила по кругу: 1 минута правила → 15 минут практики.",
    },
    {
        "focus": "Детектор пробелов",
        "criterion": "Пройти Детектор пробелов (5 вопросов) и закрыть минимум 1 найденную дыру",
        "avoid": "Не пропускай «понятные» вопросы — именно в них прячутся ложные друзья переводчика.",
    },
    {
        "focus": "Живая речь",
        "criterion": "Уроки дня + 5 фраз о своём дне вслух (прошлое + настоящее + будущее)",
        "avoid": "Не бойся говорить с ошибками: пауза на подбор идеального падежа тормозит B1 сильнее ошибки.",
    },
    {
        "focus": "Закрепление (без перегруза)",
        "criterion": "Тренировка ошибок + повторение слов недели (30 минут)",
        "avoid": "Не бери новые сложные темы в 7-й день — дай мозгу утрамбовать пройденное.",
    },
]


def _lesson_done_set(user_id: int) -> set:
    rows = db.query("SELECT lesson_id FROM lesson_progress WHERE user_id = ? AND done = 1", (user_id,))
    return {r["lesson_id"] for r in rows}


def build_roadmap(user_id: int) -> Dict[str, Any]:
    """Собирает живой маршрут до слабого B1 на основе реального прогресса пользователя."""
    content_mod.CONTENT.load()
    done_ids = _lesson_done_set(user_id)
    all_lessons = content_mod.all_lessons(user_id)

    a1_lessons = [l for l in all_lessons if (l.get("level") or "A2") == "A1"]
    a2_lessons = [l for l in all_lessons if (l.get("level") or "A2") == "A2"]
    b1_all = [l for l in all_lessons if (l.get("level") or "A2") == "B1"]
    b1_core = b1_all[:TARGET_B1_LESSONS]

    a1_done = sum(1 for l in a1_lessons if l["id"] in done_ids)
    a2_done = sum(1 for l in a2_lessons if l["id"] in done_ids)
    b1_done = sum(1 for l in b1_core if l["id"] in done_ids)

    target_lessons = a1_lessons + a2_lessons + b1_core
    lessons_total = len(target_lessons)
    lessons_done = a1_done + a2_done + b1_done
    lessons_left = max(0, lessons_total - lessons_done)

    words_row = db.query_one("SELECT COUNT(*) AS n FROM user_words WHERE user_id = ?", (user_id,))
    words_active = int(words_row["n"]) if words_row else 0
    words_due_row = db.query_one(
        "SELECT COUNT(*) AS n FROM user_words WHERE user_id = ? AND due <= ?",
        (user_id, db.today()),
    )
    words_due = int(words_due_row["n"]) if words_due_row else 0

    today = date.today()
    deadline = target_february_date(today)
    days_left = max(1, (deadline - today).days)

    pace_lessons = max(1, min(4, int((lessons_left + days_left - 1) // days_left))) if lessons_left else 1
    words_left = max(0, TARGET_WORDS - words_active)
    pace_words = max(10, min(25, int((words_left + days_left - 1) // days_left))) if words_left else 10

    lesson_pct = (lessons_done / lessons_total) if lessons_total else 0.0
    word_pct = min(1.0, words_active / TARGET_WORDS)
    readiness_pct = int(round((0.75 * lesson_pct + 0.25 * word_pct) * 100))

    weak_rows = db.query(
        "SELECT tag, count FROM error_tags WHERE user_id = ? ORDER BY count DESC LIMIT 3",
        (user_id,),
    )
    weak_tags = [r["tag"] for r in weak_rows]

    # Непройденные уроки по порядку A1 -> A2 -> B1 (ядро)
    pending = [l for l in target_lessons if l["id"] not in done_ids]

    week_plan: List[Dict[str, Any]] = []
    cursor = 0
    for day_idx in range(7):
        tpl = DAY_TEMPLATES[day_idx]
        day_lessons = []
        if day_idx < 6:  # 7-й день — закрепление без новых уроков
            chunk = pending[cursor : cursor + pace_lessons]
            cursor += len(chunk)
            day_lessons = [
                {"id": l["id"], "title": l.get("title", ""), "level": l.get("level", "A1")}
                for l in chunk
            ]
        if day_lessons:
            titles = ", ".join(l["title"] for l in day_lessons)
            task_text = "%d %s (%s) + %d слов в SRS" % (
                len(day_lessons),
                "урок" if len(day_lessons) == 1 else "урока",
                titles,
                pace_words,
            )
        elif day_idx == 6:
            task_text = "Тренировка ошибок + повторение слов за неделю + 5 фраз вслух"
        else:
            task_text = "Симулятор ситуаций B1 + %d слов в SRS + мини-тест" % pace_words

        week_plan.append(
            {
                "day": day_idx + 1,
                "focus": tpl["focus"],
                "minutes": 30 if day_idx == 6 else 45,
                "task": task_text,
                "lessons": day_lessons,
                "criterion": tpl["criterion"],
                "avoid": tpl["avoid"],
            }
        )

    return {
        "deadline": deadline.isoformat(),
        "days_left": days_left,
        "readiness_pct": readiness_pct,
        "lessons_done": lessons_done,
        "lessons_total": lessons_total,
        "lessons_left": lessons_left,
        "words_active": words_active,
        "words_target": TARGET_WORDS,
        "words_due": words_due,
        "pace_lessons": pace_lessons,
        "pace_words": pace_words,
        "weak_tags": weak_tags,
        "stages": [
            {"code": "A1", "name": "A1 · База", "done": a1_done, "total": len(a1_lessons)},
            {"code": "A2", "name": "A2 · Опора", "done": a2_done, "total": len(a2_lessons)},
            {"code": "B1", "name": "B1 · Старт", "done": b1_done, "total": len(b1_core)},
        ],
        "week_plan": week_plan,
        "fast_track": FAST_TRACK,
        "scenarios": [
            {
                "id": s["id"],
                "level": s["level"],
                "category": s["category"],
                "situation": s["situation"],
                "prompt": s["prompt"],
            }
            for s in SIMULATOR_SCENARIOS
        ],
    }


def check_simulator(user_id: int, scenario_id: str, given: str, attempt: int = 1) -> Optional[Dict[str, Any]]:
    """Проверяет ответ в Симуляторе ошибок (ответ раскрывается только со 2-й попытки)."""
    scenario = next((s for s in SIMULATOR_SCENARIOS if s["id"] == scenario_id), None)
    if not scenario:
        return None
    given_clean = (given or "").strip()
    attempt = max(1, int(attempt or 1))
    result, _matched = grade_text(given_clean, scenario["answers"])

    if result == RESULT_OK:
        add_stats(user_id, xp=5 if attempt == 1 else 3, tasks=1, correct=1)
        return {
            "ok": True,
            "result": result,
            "reveal": True,
            "expected": scenario["canonical"],
            "rule": scenario["rule"],
            "message": "Точно в цель! С первой попытки." if attempt == 1 else "Отлично, сам нашёл верную форму!",
        }

    if result in (RESULT_ACCENTS, RESULT_TYPO):
        missing = missing_accents(given_clean, scenario["canonical"]) if result == RESULT_ACCENTS else []
        if attempt == 1:
            nudge = (
                "Почти идеально, но потеряна диакритика (%s). Попробуй исправить сам!" % ", ".join(missing)
                if missing
                else "Очень близко! Есть небольшая опечатка — перечитай фразу и попробуй ещё раз."
            )
            return {
                "ok": False,
                "result": result,
                "reveal": False,
                "hint": nudge,
                "attempt": attempt,
            }
        add_stats(user_id, xp=2, tasks=1, correct=1)
        return {
            "ok": True,
            "result": result,
            "reveal": True,
            "expected": scenario["canonical"],
            "rule": scenario["rule"],
            "message": "Почти верно! Запомни точную форму:",
        }

    # RESULT_BAD
    if attempt == 1:
        return {
            "ok": False,
            "result": RESULT_BAD,
            "reveal": False,
            "hint": scenario["hint"],
            "attempt": attempt,
        }

    # 2-я+ попытка: раскрываем ответ и записываем тег ошибки
    tag = scenario.get("tag")
    if tag:
        db.execute(
            """INSERT INTO error_tags(user_id, tag, count, last_at) VALUES(?,?,1,?)
               ON CONFLICT(user_id, tag) DO UPDATE SET count = count + 1, last_at = excluded.last_at""",
            (user_id, tag, db.now()),
        )
    add_stats(user_id, xp=1, tasks=1, correct=0)
    return {
        "ok": False,
        "result": RESULT_BAD,
        "reveal": True,
        "expected": scenario["canonical"],
        "rule": scenario["rule"],
        "message": "Разбираем без поблажек — вот как надо было сказать:",
    }


def pick_gap_questions(count: int = 5) -> List[Dict[str, Any]]:
    """Отдаёт 5 каверзных вопросов (без правильных ответов)."""
    pool = list(GAP_QUESTIONS)
    random.shuffle(pool)
    selected = pool[:count]
    return [
        {
            "id": q["id"],
            "level": q["level"],
            "prompt": q["prompt"],
            "options": list(q["options"]),
        }
        for q in selected
    ]


def grade_gap_detector(user_id: int, answers: Dict[str, Any]) -> Dict[str, Any]:
    """Жёсткая проверка 5 ответов Детектора пробелов."""
    by_id = {q["id"]: q for q in GAP_QUESTIONS}
    items: List[Dict[str, Any]] = []
    correct = 0
    total = 0

    for qid, chosen_raw in (answers or {}).items():
        q = by_id.get(qid)
        if not q:
            continue
        total += 1
        try:
            chosen = int(chosen_raw)
        except (TypeError, ValueError):
            chosen = -1
        is_ok = chosen == int(q["answer"])
        if is_ok:
            correct += 1
        else:
            tag = q.get("tag")
            if tag:
                db.execute(
                    """INSERT INTO error_tags(user_id, tag, count, last_at) VALUES(?,?,1,?)
                       ON CONFLICT(user_id, tag) DO UPDATE SET count = count + 1, last_at = excluded.last_at""",
                    (user_id, tag, db.now()),
                )
        items.append(
            {
                "id": qid,
                "prompt": q["prompt"],
                "ok": is_ok,
                "chosen": q["options"][chosen] if 0 <= chosen < len(q["options"]) else "",
                "expected": q["options"][q["answer"]],
                "gap": "" if is_ok else q["gap"],
                "fix_level": q["fix_level"],
            }
        )

    if total:
        add_stats(user_id, xp=correct * 2 + 2, tasks=total, correct=correct)

    if total == 0:
        verdict = "Нет ответов для проверки."
    elif correct == total:
        verdict = "Отлично: базовые ловушки ты уже видишь. Можно смело давить на A2/B1 и разговор."
    elif correct >= total - 1:
        verdict = "Хорошая база, но 1 скрытый пробел нашёлся — закрой его сегодня, чтобы не тащить в B1."
    elif correct >= total // 2:
        verdict = "Есть системные дыры в базе. Не прыгай дальше, пока не закроешь отмеченные темы ниже."
    else:
        verdict = "Прямо: сейчас база слишком сырая для B1. Начни с «Быстрого старта 80/20» и первых юнитов A1/A2."

    return {
        "correct": correct,
        "total": total,
        "verdict": verdict,
        "items": items,
    }
