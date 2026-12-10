"""Экзаменационный тест на определение уровня словацкого языка (CEFR A1–B2).

Структура приближена к реальным сертификационным и вступительным экзаменам
(уровни A1, A2, B1, B2: лексика, грамматика и падежи, чтение с пониманием текста,
сложные предложения и стилистика).

Правильные ответы хранятся только на сервере и в клиент не уходят.
"""

from __future__ import annotations

from typing import Any, Dict, List

from app.utils import add_stats

TEXT_B1 = (
    "Ahoj, volám sa Martin a od septembra študujem informatiku v Košiciach. "
    "Na začiatku som mal trochu strach, pretože som po slovensky rozumel lepšie, "
    "než som hovoril. Teraz však chodím na prednášky každý deň a s kamarátmi na internáte "
    "rozprávam len po slovensky. Keď mám voľný čas, rád cestujem vlakom do Tatier."
)

TEXT_B2 = (
    "Hoci digitalizácia verejnej správy na Slovensku v posledných rokoch pokročila, "
    "mnohí občania stále upozorňujú na zložitosť elektronických formulárov. "
    "Odborníci preto navrhujú, aby štát nielen zavádzal nové systémy, ale aj "
    "zjednodušil ich používanie pre ľudí bez technického vzdelania."
)

PLACEMENT_QUESTIONS: List[Dict[str, Any]] = [
    # ==================== ČASŤ 1: A1 (5 вопросов) ====================
    {
        "id": "p1",
        "section": "Časť 1 · Základy (A1)",
        "level": "A1",
        "prompt": "Выбери правильный перевод: «Он не студент».",
        "options": [
            "On nie som študent.",
            "On nie je študent.",
            "On neje študent.",
            "On nemá študent.",
        ],
        "answer": 1,
        "explain": "Отрицание глагола byť в 3-м лице — nie je.",
    },
    {
        "id": "p2",
        "section": "Časť 1 · Základy (A1)",
        "level": "A1",
        "prompt": "Какое предложение построено грамматически правильно?",
        "options": [
            "Dnes učím sa po slovensky.",
            "Sa dnes učím po slovensky.",
            "Dnes sa učím po slovensky.",
            "Dnes po slovensky sa učím.",
        ],
        "answer": 2,
        "explain": "Возвратная частица sa/si в словацком всегда стремится ко 2-му месту.",
    },
    {
        "id": "p3",
        "section": "Časť 1 · Základy (A1)",
        "level": "A1",
        "prompt": "Как вежливо спросить незнакомого человека: «Как вас зовут?»",
        "options": [
            "Ako sa voláš?",
            "Ako sa voláte?",
            "Čo sa voláte?",
            "Kto sa voláš?",
        ],
        "answer": 1,
        "explain": "Вежливая форма на «вы» — voláte (на «ты» — voláš).",
    },
    {
        "id": "p4",
        "section": "Časť 1 · Základy (A1)",
        "level": "A1",
        "prompt": "Выбери правильную фразу: «У меня нет времени».",
        "options": [
            "Nie mám čas.",
            "Nemám čas.",
            "Nie som čas.",
            "Ne mám čas.",
        ],
        "answer": 1,
        "explain": "Отрицание всех глаголов, кроме byť, пишется слитно с ne-: nemám.",
    },
    {
        "id": "p5",
        "section": "Časť 1 · Základy (A1)",
        "level": "A1",
        "prompt": "На какой слог падает ударение в словацком слове «univerzita»?",
        "options": [
            "На первый: Ú-niverzita",
            "На третий: uni-VÉR-zita",
            "На предпоследний: univer-ZÍ-ta",
            "На последний: univerzi-TÁ",
        ],
        "answer": 0,
        "explain": "В словацком языке ударение всегда фиксировано на первом слоге.",
    },
    # ==================== ČASŤ 2: A2 (5 вопросов) ====================
    {
        "id": "p6",
        "section": "Časť 2 · Gramatika a pády (A2)",
        "level": "A2",
        "prompt": "Вставь правильную форму: «Moja sestra má 21 ___.»",
        "options": ["rok", "roky", "rokov", "rokoch"],
        "answer": 2,
        "explain": "Для 2–4 используется roky, для 5 и больше (в т.ч. 21) — rokov.",
    },
    {
        "id": "p7",
        "section": "Časť 2 · Gramatika a pády (A2)",
        "level": "A2",
        "prompt": "Как правильно сказать: «Вчера она была на вокзале»?",
        "options": [
            "Včera je bola na stanici.",
            "Včera bola na stanici.",
            "Včera bola v stanicu.",
            "Včera som bola na stanicu.",
        ],
        "answer": 1,
        "explain": "В 3-м лице прошедшего связка не ставится (bola), а место = na stanici (Предл.).",
    },
    {
        "id": "p8",
        "section": "Časť 2 · Gramatika a pády (A2)",
        "level": "A2",
        "prompt": "Вставь глагол будущего времени: «Zajtra ___ do Bratislavy vlakom.»",
        "options": ["budem ísť", "pôjdem", "išiel som", "chodím"],
        "answer": 1,
        "explain": "Будущее от ísť образуется особой формой pôjdem (а не «budem ísť»).",
    },
    {
        "id": "p9",
        "section": "Časť 2 · Gramatika a pády (A2)",
        "level": "A2",
        "prompt": "Что означает объявление в магазине: «Čerstvé pečivo — pozor, horúce!»?",
        "options": [
            "Чёрствая выпечка — позор, горькая!",
            "Свежая выпечка — осторожно, горячая!",
            "Вчерашний хлеб — скидка, срочно!",
            "Сладкая выпечка — смотри, дешёвая!",
        ],
        "answer": 1,
        "explain": "Ложные друзья: čerstvý = свежий, pozor = осторожно/внимание, horúci = горячий.",
    },
    {
        "id": "p10",
        "section": "Časť 2 · Gramatika a pády (A2)",
        "level": "A2",
        "prompt": "Выбери правильную форму: «Chcem študovať ___ a bývať ___.»",
        "options": [
            "v Slovensku / v internáte",
            "na Slovensku / na internáte",
            "do Slovenska / do internátu",
            "na Slovensko / na internát",
        ],
        "answer": 1,
        "explain": "Место «где?»: na Slovensku, na internáte.",
    },
    # ==================== ČASŤ 3: B1 (5 вопросов) ====================
    {
        "id": "p11",
        "section": "Časť 3 · Porozumenie textu a B1",
        "level": "B1",
        "passage": TEXT_B1,
        "prompt": "Прочитай текст выше. Чего Мартин боялся в начале учёбы?",
        "options": [
            "Что не найдёт комнату в общежитии",
            "Что он понимал лучше, чем говорил по-словацки",
            "Что лекции будут слишком рано утром",
            "Что билеты на поезд в Татры дорогие",
        ],
        "answer": 1,
        "explain": "В тексте: «mal trochu strach, pretože som po slovensky rozumel lepšie, než som hovoril».",
    },
    {
        "id": "p12",
        "section": "Časť 3 · Porozumenie textu a B1",
        "level": "B1",
        "passage": TEXT_B1,
        "prompt": "По тексту выше: как Мартин проводит свободное время?",
        "options": [
            "Работает программистом в Кошице",
            "Ездит поездом в Татры",
            "Учит друзей русскому языку",
            "Остаётся в общежитии и читает",
        ],
        "answer": 1,
        "explain": "В тексте: «Keď mám voľný čas, rád cestujem vlakom do Tatier».",
    },
    {
        "id": "p13",
        "section": "Časť 3 · Porozumenie textu a B1",
        "level": "B1",
        "prompt": "Выбери правильный порядок слов в вежливой просьбе:",
        "options": [
            "Chcel som by sa opýtať na termín skúšky.",
            "Chcel by som sa opýtať na termín skúšky.",
            "By som chcel sa opýtať na termín skúšky.",
            "Chcel sa by som opýtať na termín skúšky.",
        ],
        "answer": 1,
        "explain": "Жёсткий порядок клитик в B1: Chcel + by + som + sa + инфинитив.",
    },
    {
        "id": "p14",
        "section": "Časť 3 · Porozumenie textu a B1",
        "level": "B1",
        "prompt": "Вставь правильный союз: «___ prídem domov, hneď ti zavolám.»",
        "options": ["Kedy", "Keď", "Že", "Kde"],
        "answer": 1,
        "explain": "Союз «когда/если» — keď (kedy используется только в вопросах).",
    },
    {
        "id": "p15",
        "section": "Časť 3 · Porozumenie textu a B1",
        "level": "B1",
        "prompt": "Выбери естественную фразу для выражения мнения на B1:",
        "options": [
            "Myslím sa, čo je to dobré riešenie.",
            "Myslím si, že je to dobré riešenie.",
            "Myslím si, kedy je to dobré riešenie.",
            "Myslím, čo to dobré riešenie.",
        ],
        "answer": 1,
        "explain": "Правильная конструкция: myslieť si, že… (союз «что» = že).",
    },
    # ==================== ČASŤ 4: B2 (5 вопросов) ====================
    {
        "id": "p16",
        "section": "Časť 4 · Pokročilá slovenčina (B2)",
        "level": "B2",
        "passage": TEXT_B2,
        "prompt": "Прочитай текст выше. На что жалуются граждане?",
        "options": [
            "На отсутствие интернета в регионах",
            "На сложность электронных форм",
            "На высокую стоимость госуслуг",
            "На слишком медленную работу почты",
        ],
        "answer": 1,
        "explain": "В тексте: «upozorňujú na zložitosť elektronických formulárov».",
    },
    {
        "id": "p17",
        "section": "Časť 4 · Pokročilá slovenčina (B2)",
        "level": "B2",
        "passage": TEXT_B2,
        "prompt": "Что предлагают эксперты согласно тексту выше?",
        "options": [
            "Отменить электронные системы и вернуться к бумаге",
            "Сделать системы проще для людей без технического образования",
            "Обязать всех пройти компьютерные курсы",
            "Передать госуслуги частным компаниям",
        ],
        "answer": 1,
        "explain": "В тексте: «zjednodušil ich používanie pre ľudí bez technického vzdelania».",
    },
    {
        "id": "p18",
        "section": "Časť 4 · Pokročilá slovenčina (B2)",
        "level": "B2",
        "prompt": "Вставь точную связку уступки: «___ pršalo celý deň, výlet sa nám vydaril.»",
        "options": ["Napriek tomu, že", "Pretože", "Aby", "Kým"],
        "answer": 0,
        "explain": "Napriek tomu, že = несмотря на то, что.",
    },
    {
        "id": "p19",
        "section": "Časť 4 · Pokročilá slovenčina (B2)",
        "level": "B2",
        "prompt": "Вставь правильный предлог и падеж: «Všetko závisí ___ toho, koľko času máme.»",
        "options": ["z", "od", "na", "o"],
        "answer": 1,
        "explain": "Управление глагола: závisieť od niekoho / niečoho (зависеть от).",
    },
    {
        "id": "p20",
        "section": "Časť 4 · Pokročilá slovenčina (B2)",
        "level": "B2",
        "prompt": "Что означает идиома «mať toho plné zuby»?",
        "options": [
            "Очень вкусно поужинать",
            "Быть сытым по горло (надоело до предела)",
            "Срочно нуждаться в стоматологе",
            "Иметь много свободного времени",
        ],
        "answer": 1,
        "explain": "Устойчивый разговорный фразеологизм уровня B2: mať niečoho plné zuby = надоело до предела.",
    },
]


def get_exam_questions() -> List[Dict[str, Any]]:
    """Отдаёт 20 вопросов экзамена без правильных ответов."""
    out: List[Dict[str, Any]] = []
    for i, q in enumerate(PLACEMENT_QUESTIONS):
        item: Dict[str, Any] = {
            "i": i,
            "id": q["id"],
            "section": q["section"],
            "level": q["level"],
            "prompt": q["prompt"],
            "options": list(q["options"]),
        }
        if q.get("passage"):
            item["passage"] = q["passage"]
        out.append(item)
    return out


def grade_exam(user_id: int, answers: Dict[str, Any]) -> Dict[str, Any]:
    """Проверяет экзамен и выставляет реальный уровень CEFR (A1–B2)."""
    by_id = {q["id"]: q for q in PLACEMENT_QUESTIONS}
    level_scores = {"A1": 0, "A2": 0, "B1": 0, "B2": 0}
    level_totals = {"A1": 0, "A2": 0, "B1": 0, "B2": 0}
    mistakes: List[Dict[str, Any]] = []
    correct = 0

    for q in PLACEMENT_QUESTIONS:
        lvl = q["level"]
        level_totals[lvl] += 1
        raw = (answers or {}).get(q["id"])
        try:
            chosen = int(raw)
        except (TypeError, ValueError):
            chosen = -1
        is_ok = chosen == int(q["answer"])
        if is_ok:
            correct += 1
            level_scores[lvl] += 1
        else:
            mistakes.append(
                {
                    "id": q["id"],
                    "level": lvl,
                    "prompt": q["prompt"],
                    "chosen": q["options"][chosen] if 0 <= chosen < len(q["options"]) else "—",
                    "expected": q["options"][q["answer"]],
                    "explain": q["explain"],
                }
            )

    total = len(PLACEMENT_QUESTIONS)
    percent = int(round(100 * correct / total)) if total else 0

    # Определение реального уровня CEFR по порогам секций и общему баллу
    if level_scores["A1"] <= 2 or correct <= 5:
        cefr = "A1"
        title = "Начальный (до A1)"
        summary = "Базовые правила (byť, sa, отрицание) ещё шаткие — начинай уверенно с A1."
    elif level_scores["A2"] <= 2 or correct <= 9:
        cefr = "A1"
        title = "Уверенный A1 (старт A2)"
        summary = "Основы уже есть, но на падежах, временах и ложных друзьях A2 теряются баллы."
    elif level_scores["B1"] <= 2 or correct <= 13:
        cefr = "A2"
        title = "Уверенный A2"
        summary = "Хорошая разговорная база A2! До рабочего B1 осталось подтянуть союзы, условное наклонение и чтение."
    elif level_scores["B2"] <= 2 or correct <= 16:
        cefr = "B1"
        title = "Рабочий B1"
        summary = "Ты уже на уровне B1: понимаешь связные тексты, знаешь порядок клитик и можешь поступать/сдавать тест."
    else:
        cefr = "B2"
        title = "Продвинутый B2"
        summary = "Сильный уровень B2 — ты уверенно читаешь сложные тексты и знаешь тонкости словацкого!"

    add_stats(user_id, xp=20, tasks=total, correct=correct)

    return {
        "correct": correct,
        "total": total,
        "percent": percent,
        "cefr": cefr,
        "title": title,
        "summary": summary,
        "breakdown": [
            {"level": lv, "correct": level_scores[lv], "total": level_totals[lv]}
            for lv in ("A1", "A2", "B1", "B2")
        ],
        "mistakes": mistakes,
    }
