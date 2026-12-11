"""Реальный пробный экзамен по словацкому языку (формат UNIZA / TUKE B1).

Структура максимально приближена к реальному вступительному экзамену:
  - 4 части, 22 задания, 100 баллов максимум;
  - Все задания, тексты и варианты — на словацком (как на реальном экзамене);
  - Смешанный формат: выбор с близкими ловушками + активный письменный ввод
    (тут знание русского не помогает угадывать, а наоборот проверяет реальную базу);
  - Строгий учёт диакритики (за потерянную диакритику — частичный балл);
  - Правило сдачи UNIZA: ≥ 60% в сумме и проходной балл в каждой части.

Правильные ответы хранятся только на сервере и в клиент не уходят.
"""

from __future__ import annotations

from typing import Any, Dict, List

from app.scoring import RESULT_ACCENTS, RESULT_OK, RESULT_TYPO, grade_text
from app.utils import add_stats

EXAM_MINUTES = 20

TEXT_B1_EXAM = (
    "Univerzitné štúdium na Slovensku je pre mnohých zahraničných študentov atraktívne, "
    "pretože verejné vysoké školy ponúkajú štúdium v slovenskom jazyku bez školného. "
    "Podmienkou prijatia na väčšinu technických fakúlt je však úspešné absolvovanie "
    "jazykovej skúšky na úrovni B1. Uchádzači musia preukázať nielen znalosť gramatiky, "
    "ale aj schopnosť porozumieť odbornému a bežnému textu. Najčastejšou chybou uchádzačov "
    "zo slovanských krajín býva podcenenie pravopisu, najmä dĺžňov a mäkčeňov, ako aj "
    "nesprávne používanie predložiek. Kto sa na skúšku pripravuje systematicky aspoň "
    "tri mesiace, zvyčajne ju zvládne už na prvý pokus."
)

PLACEMENT_QUESTIONS: List[Dict[str, Any]] = [
    # ==================== ČASŤ 1: Gramatika a slovná zásoba (8 × 3 = 24 b.) ====================
    {
        "id": "e1",
        "part": 1,
        "section": "Časť 1 · Gramatika (výber)",
        "level": "A1",
        "kind": "choice",
        "points": 3,
        "prompt": "Vyberte správnu vetu:",
        "options": [
            "Môj brat nie som ešte na univerzite.",
            "Môj brat neje ešte na univerzite.",
            "Môj brat nie je ešte na univerzite.",
            "Môj brat nemá ešte na univerzite.",
        ],
        "answer": 2,
        "explain": "Отрицание глагола byť в 3-м лице ед.ч. — nie je.",
    },
    {
        "id": "e2",
        "part": 1,
        "section": "Časť 1 · Gramatika (výber)",
        "level": "A2",
        "kind": "choice",
        "points": 3,
        "prompt": "Doplňte predložku času: «Vlak odchádza ___ desať minút.» (через 10 минут)",
        "options": ["za", "o", "po", "do"],
        "answer": 1,
        "explain": "«Через (время)» в словацком — предлог «o» (o desať minút, o hodinu), а НЕ «za»!",
    },
    {
        "id": "e3",
        "part": 1,
        "section": "Časť 1 · Gramatika (výber)",
        "level": "A2",
        "kind": "choice",
        "points": 3,
        "prompt": "Vyberte správny tvar podstatného mena: «Pripravujem sa na skúšku bez ___.» (деньги)",
        "options": ["peniaze", "peňazí", "peniazov", "peňazoch"],
        "answer": 1,
        "explain": "Родительный мн.ч. от peniaze — peňazí (bez peňazí).",
    },
    {
        "id": "e4",
        "part": 1,
        "section": "Časť 1 · Gramatika (výber)",
        "level": "A2",
        "kind": "choice",
        "points": 3,
        "prompt": "Ktoré prídavné meno je napísané správne podľa rytmického zákona?",
        "options": ["krásný deň", "krásny deň", "krasný deň", "krásný deń"],
        "answer": 1,
        "explain": "Ритмический закон словацкого: после долгого слога (krá-) следующий слог укорачивается → krásny (не krásný!).",
    },
    {
        "id": "e5",
        "part": 1,
        "section": "Časť 1 · Gramatika (výber)",
        "level": "B1",
        "kind": "choice",
        "points": 3,
        "prompt": "Doplňte správnu predložku (pozitívny dôvod): «___ tebe som tú skúšku zvládol.»",
        "options": ["Kvôli", "Vďaka", "Pretože", "Okrem"],
        "answer": 1,
        "explain": "Vďaka = благодаря (позитивная причина); kvôli = из-за (нейтральная/негативная).",
    },
    {
        "id": "e6",
        "part": 1,
        "section": "Časť 1 · Gramatika (výber)",
        "level": "B1",
        "kind": "choice",
        "points": 3,
        "prompt": "Vyberte vetu so správnym slovosledom:",
        "options": [
            "Chcel som by sa opýtať na výsledky.",
            "By som sa chcel opýtať na výsledky.",
            "Chcel by som sa opýtať na výsledky.",
            "Chcel sa by som opýtať na výsledky.",
        ],
        "answer": 2,
        "explain": "Строгий порядок клитик: Chcel + by + som + sa + инфинитив.",
    },
    {
        "id": "e7",
        "part": 1,
        "section": "Časť 1 · Gramatika (výber)",
        "level": "B1",
        "kind": "choice",
        "points": 3,
        "prompt": "Doplňte väzbu slovesa: «Veľmi sa teším ___ prázdniny.»",
        "options": ["z", "na", "o", "pre"],
        "answer": 1,
        "explain": "Управление глагола: tešiť sa na niečo (ждать с радостью чего-то).",
    },
    {
        "id": "e8",
        "part": 1,
        "section": "Časť 1 · Gramatika (výber)",
        "level": "B1",
        "kind": "choice",
        "points": 3,
        "prompt": "Čo znamená veta «Ráno bola na diaľnici veľká zápcha»?",
        "options": [
            "На трассе утром был сильный запах",
            "На трассе утром была большая пробка",
            "На трассе утром был туман",
            "На трассе утром шёл ремонт",
        ],
        "answer": 1,
        "explain": "Ложный друг: dopravná zápcha = дорожная пробка (а не «запах»!).",
    },
    # ==================== ČASŤ 2: Doplňte správny tvar — письменный ввод (6 × 5 = 30 b.) ====================
    {
        "id": "e9",
        "part": 2,
        "section": "Časť 2 · Písomná gramatika (doplňte)",
        "level": "A2",
        "kind": "type",
        "points": 5,
        "prompt": "Napíšte chýbajúci tvar (1 slovo): «Včera (byť, ona) ___ v knižnici.»",
        "answers": ["bola"],
        "canonical": "bola",
        "explain": "3-е лицо прошедшего времени без связки: ona bola (НЕ «je bola»).",
    },
    {
        "id": "e10",
        "part": 2,
        "section": "Časť 2 · Písomná gramatika (doplňte)",
        "level": "A2",
        "kind": "type",
        "points": 5,
        "prompt": "Napíšte chýbajúci tvar (1 slovo): «Zajtra (ísť, ja) ___ vlakom do Žiliny.»",
        "answers": ["pôjdem"],
        "canonical": "pôjdem",
        "explain": "Будущее от ísť — pôjdem (обязательно с ô!).",
    },
    {
        "id": "e11",
        "part": 2,
        "section": "Časť 2 · Písomná gramatika (doplňte)",
        "level": "A2",
        "kind": "type",
        "points": 5,
        "prompt": "Napíšte chýbajúci tvar (1 slovo): «Prepáčte, dnes (nemať, ja) ___ čas.»",
        "answers": ["nemám"],
        "canonical": "nemám",
        "explain": "Отрицание mať пишется слитно + долгая á: nemám.",
    },
    {
        "id": "e12",
        "part": 2,
        "section": "Časť 2 · Písomná gramatika (doplňte)",
        "level": "B1",
        "kind": "type",
        "points": 5,
        "prompt": "Napíšte chýbajúci tvar (1 slovo): «V našej skupine je dvadsať (študent) ___.»",
        "answers": ["študentov"],
        "canonical": "študentov",
        "explain": "Родительный мн.ч. после 5+: dvadsať študentov (с мягкой š!).",
    },
    {
        "id": "e13",
        "part": 2,
        "section": "Časť 2 · Písomná gramatika (doplňte)",
        "level": "B1",
        "kind": "type",
        "points": 5,
        "prompt": "Napíšte chýbajúci tvar (1 slovo): «Bývam v (Košice) ___ už tretí mesiac.»",
        "answers": ["Košiciach"],
        "canonical": "Košiciach",
        "explain": "Предложный падеж от Košice (мн.ч.): v Košiciach.",
    },
    {
        "id": "e14",
        "part": 2,
        "section": "Časť 2 · Písomná gramatika (doplňte)",
        "level": "B1",
        "kind": "type",
        "points": 5,
        "prompt": "Napíšte správnu spojku (1 slovo): «___ prídem domov, hneď ti zavolám.» (когда)",
        "answers": ["Keď", "keď"],
        "canonical": "Keď",
        "explain": "Союз «когда/если» — keď (с мягкой ď; kedy — только в вопросах).",
    },
    # ==================== ČASŤ 3: Čítanie s porozumením B1 (4 × 6 = 24 b.) ====================
    {
        "id": "e15",
        "part": 3,
        "section": "Časť 3 · Čítanie s porozumením (B1)",
        "level": "B1",
        "kind": "choice",
        "points": 6,
        "passage": TEXT_B1_EXAM,
        "prompt": "Prečo je podľa textu štúdium na verejných vysokých školách na Slovensku atraktívne?",
        "options": [
            "Pretože prijímajú všetkých uchádzačov bez jazykovej skúšky.",
            "Pretože v slovenskom jazyku sa za štúdium neplatí školné.",
            "Pretože všetky prednášky prebiehajú online v angličtine.",
            "Pretože študenti automaticky dostávajú vysoké štipendium.",
        ],
        "answer": 1,
        "explain": "В тексте: «ponúkajú štúdium v slovenskom jazyku bez školného» (без платы за обучение).",
    },
    {
        "id": "e16",
        "part": 3,
        "section": "Časť 3 · Čítanie s porozumením (B1)",
        "level": "B1",
        "kind": "choice",
        "points": 6,
        "passage": TEXT_B1_EXAM,
        "prompt": "Čo musia uchádzači preukázať na jazykovej skúške B1 podľa textu?",
        "options": [
            "Len schopnosť plynule rozprávať bez gramatiky.",
            "Znalosť gramatiky aj porozumenie odbornému a bežnému textu.",
            "Schopnosť prekladať literárne diela z latinčiny.",
            "Len písanie motivačného listu bez testu.",
        ],
        "answer": 1,
        "explain": "В тексте: «nielen znalosť gramatiky, ale aj schopnosť porozumieť odbornému a bežnému textu».",
    },
    {
        "id": "e17",
        "part": 3,
        "section": "Časť 3 · Čítanie s porozumením (B1)",
        "level": "B1",
        "kind": "choice",
        "points": 6,
        "passage": TEXT_B1_EXAM,
        "prompt": "Akú chybu robia uchádzači zo slovanských krajín najčastejšie?",
        "options": [
            "Nevedia používať prítomný čas slovies.",
            "Podceňujú pravopis (diakritiku) a nesprávne používajú predložky.",
            "Nepoznajú vôbec žiadnu odbornú slovnú zásobu.",
            "Majú problém iba s výslovnosťou cudzích slov.",
        ],
        "answer": 1,
        "explain": "В тексте: «podcenenie pravopisu, najmä dĺžňov a mäkčeňov, ako aj nesprávne používanie predložiek».",
    },
    {
        "id": "e18",
        "part": 3,
        "section": "Časť 3 · Čítanie s porozumením (B1)",
        "level": "B1",
        "kind": "choice",
        "points": 6,
        "passage": TEXT_B1_EXAM,
        "prompt": "Ktoré tvrdenie vyplýva zo záveru textu?",
        "options": [
            "Skúšku B1 nikto nezvládne na prvý pokus.",
            "Na prípravu nestačí ani celý rok každodenného učenia.",
            "Systematická príprava aspoň tri mesiace zvyčajne stačí na úspech.",
            "Skúška sa dá opakovať každý týždeň bez obmedzenia.",
        ],
        "answer": 2,
        "explain": "В тексте: «systematicky aspoň tri mesiace, zvyčajne ju zvládne už na prvý pokus».",
    },
    # ==================== ČASŤ 4: Súvetia a transformácia B1/B2 (4 задания = 22 b.) ====================
    {
        "id": "e19",
        "part": 4,
        "section": "Časť 4 · Súvetia a presnosť (B1/B2)",
        "level": "B2",
        "kind": "choice",
        "points": 5,
        "prompt": "Doplňte správnu väzbu: «Tento problém úzko súvisí ___ nedostatkom času.»",
        "options": ["od", "s", "na", "pre"],
        "answer": 1,
        "explain": "Управление глагола: súvisieť s niečím (быть связанным с чем-то, Твор. падеж).",
    },
    {
        "id": "e20",
        "part": 4,
        "section": "Časť 4 · Súvetia a presnosť (B1/B2)",
        "level": "B2",
        "kind": "choice",
        "points": 5,
        "prompt": "Doplňte presnú spojku: «Prihlášku som podal včas, ___ som nezmeškal termín.»",
        "options": ["aby", "keby", "hoci", "kým"],
        "answer": 0,
        "explain": "Союз цели «чтобы» — aby (keby = если бы, hoci = хотя, kým = пока).",
    },
    {
        "id": "e21",
        "part": 4,
        "section": "Časť 4 · Súvetia a presnosť (B1/B2)",
        "level": "B1",
        "kind": "type",
        "points": 6,
        "prompt": "Preložte do slovenčiny (celá veta): «Я бы хотел учиться в Словакии.»",
        "answers": [
            "Chcel by som študovať na Slovensku.",
            "Chcela by som študovať na Slovensku.",
            "Chcel by som študovať na Slovensku",
            "Chcela by som študovať na Slovensku",
        ],
        "canonical": "Chcel by som študovať na Slovensku.",
        "explain": "Chcel(a) by som + инфинитив (študovať) + na Slovensku (всегда предлог na!).",
    },
    {
        "id": "e22",
        "part": 4,
        "section": "Časť 4 · Súvetia a presnosť (B1/B2)",
        "level": "B2",
        "kind": "type",
        "points": 6,
        "prompt": "Doplňte kondicionál (2 slová): «Keby (mať, ja) ___ viac času, čítal by som viac.»",
        "answers": ["som mal", "som mala"],
        "canonical": "som mal",
        "explain": "После «keby» связка «by» уже внутри союза, поэтому пишется только: Keby som mal(a) (НЕ «keby by som mal»!).",
    },
]

PART_NAMES = {
    1: "1. Gramatika",
    2: "2. Písomná časť",
    3: "3. Čítanie B1",
    4: "4. Súvetia B1/B2",
}


def get_exam_questions() -> List[Dict[str, Any]]:
    """Отдаёт 22 задания экзамена без правильных ответов."""
    out: List[Dict[str, Any]] = []
    for i, q in enumerate(PLACEMENT_QUESTIONS):
        item: Dict[str, Any] = {
            "i": i,
            "id": q["id"],
            "part": q["part"],
            "section": q["section"],
            "level": q["level"],
            "kind": q["kind"],
            "points": q["points"],
            "prompt": q["prompt"],
        }
        if q.get("options"):
            item["options"] = list(q["options"])
        if q.get("passage"):
            item["passage"] = q["passage"]
        out.append(item)
    return out


def grade_exam(user_id: int, answers: Dict[str, Any]) -> Dict[str, Any]:
    """Строго проверяет экзамен по 100-балльной шкале и правилам UNIZA/TUKE B1."""
    part_earned = {1: 0, 2: 0, 3: 0, 4: 0}
    part_max = {1: 0, 2: 0, 3: 0, 4: 0}
    mistakes: List[Dict[str, Any]] = []
    earned_total = 0
    max_total = 0
    correct_count = 0

    for q in PLACEMENT_QUESTIONS:
        part = int(q["part"])
        pts = int(q["points"])
        max_total += pts
        part_max[part] += pts
        raw = (answers or {}).get(q["id"])

        if q["kind"] == "choice":
            try:
                chosen = int(raw)
            except (TypeError, ValueError):
                chosen = -1
            is_ok = chosen == int(q["answer"])
            got = pts if is_ok else 0
            if is_ok:
                correct_count += 1
            else:
                mistakes.append(
                    {
                        "id": q["id"],
                        "level": q["level"],
                        "prompt": q["prompt"],
                        "chosen": q["options"][chosen] if 0 <= chosen < len(q["options"]) else "—",
                        "expected": q["options"][q["answer"]],
                        "explain": q["explain"],
                    }
                )
        else:
            given = str(raw or "").strip()
            res, _ = grade_text(given, q.get("answers") or [])
            if res == RESULT_OK:
                got = pts
                correct_count += 1
            elif res == RESULT_ACCENTS:
                # На реальном экзамене потеря диакритики — минус 40% баллов за задание
                got = max(1, int(round(pts * 0.6)))
                mistakes.append(
                    {
                        "id": q["id"],
                        "level": q["level"],
                        "prompt": q["prompt"],
                        "chosen": given or "—",
                        "expected": q["canonical"],
                        "explain": "Потеряна диакритика (частичный балл %d/%d). %s" % (got, pts, q["explain"]),
                    }
                )
            elif res == RESULT_TYPO:
                got = max(1, int(round(pts * 0.4)))
                mistakes.append(
                    {
                        "id": q["id"],
                        "level": q["level"],
                        "prompt": q["prompt"],
                        "chosen": given or "—",
                        "expected": q["canonical"],
                        "explain": "Опечатка (частичный балл %d/%d). %s" % (got, pts, q["explain"]),
                    }
                )
            else:
                got = 0
                mistakes.append(
                    {
                        "id": q["id"],
                        "level": q["level"],
                        "prompt": q["prompt"],
                        "chosen": given or "—",
                        "expected": q["canonical"],
                        "explain": q["explain"],
                    }
                )

        earned_total += got
        part_earned[part] += got

    percent = int(round(100 * earned_total / max_total)) if max_total else 0
    breakdown = []
    min_part_pct = 100
    for p in (1, 2, 3, 4):
        p_pct = int(round(100 * part_earned[p] / part_max[p])) if part_max[p] else 0
        min_part_pct = min(min_part_pct, p_pct)
        breakdown.append(
            {
                "part": p,
                "level": PART_NAMES[p],
                "correct": part_earned[p],
                "total": part_max[p],
                "percent": p_pct,
            }
        )

    writing_pct = breakdown[1]["percent"]
    part4_pct = breakdown[3]["percent"]
    passed_b1 = percent >= 60 and min_part_pct >= 50

    if percent < 35:
        cefr = "A1"
        title = "Начальный A1 · Экзамен не сдан"
        summary = "Базовая грамматика и письменные формы ещё не закреплены. Начинай с A1 и ежедневных 5 шагов."
    elif percent < 55:
        cefr = "A2"
        title = "Уровень A2 · До B1 не хватает базы"
        summary = "Понимаешь общий смысл, но падежи, предлоги и письменный ввод с диакритикой пока не дотягивают до проходного B1."
    elif not passed_b1 or percent < 70:
        cefr = "B1"
        title = "Слабый B1 · На грани проходного"
        summary = (
            "По сумме близко к порогу, но одна из частей ниже 50% (на экзамене UNIZA нужен минимум в каждой части!). "
            "Подтяни слабую секцию — и в феврале сдашь уверенно."
            if not passed_b1
            else "Ты уже на слабом B1 и формально проходишь порог 60%, но запас маленький — добей письменный ввод и диакритику."
        )
    elif percent < 88 or writing_pct < 80 or part4_pct < 80:
        cefr = "B1"
        title = "Уверенный B1 · Экзамен СДАН ✅"
        summary = "Отличный рабочий B1: все 4 части выше порога, ты готов к вступительному экзамену UNIZA / TUKE!"
    else:
        cefr = "B2"
        title = "Сильный B2 · Экзамен сдан с запасом 🏆"
        summary = "Высокая точность и в чтении, и в письменной грамматике, и в сложных конструкциях — настоящий уровень B2."

    add_stats(user_id, xp=25, tasks=len(PLACEMENT_QUESTIONS), correct=correct_count)

    return {
        "correct": earned_total,
        "total": max_total,
        "percent": percent,
        "passed_b1": passed_b1,
        "cefr": cefr,
        "title": title,
        "summary": summary,
        "breakdown": breakdown,
        "mistakes": mistakes,
    }
