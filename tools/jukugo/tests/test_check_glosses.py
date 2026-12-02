# -*- coding: utf-8 -*-
"""
Тест предупреждений W7–W9 сверщика check_glosses.py.

Синтетический разбор нарочно нарушает все три правила: «окончательно» в теле,
голое *it* в связном прочтении, ветка A без разделов «Матрица прочтений»
и «Тексты употребления». Контрольный разбор — тот же, но исправленный: в нём
W7–W9 молчат. Отдельно проверено, что W9 берёт ветку из заголовка «Где сложено»,
а W7 не трогает «точно так же», но ловит «не окончательно». Образцы examples/
должны давать ноль ошибок (W9 на 上達.md ожидаем: его §2 написан до шагов М1–М2).

ЗАПУСК:
    python3 -m unittest discover tools/jukugo/tests
"""

import contextlib
import io
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.dirname(HERE)
sys.path.insert(0, TOOL)

import check_glosses  # noqa: E402

BAD = """# 甲乙

Ветка A. Конкурент отсечён окончательно.

## Итоговая формула

**связное прочтение [ВЫВОД]:** *"to require it of him"* / «требовать этого от него» — на чём держится: роль.

# §6. Единицы перевода

| ID | Оригинал | RU | EN | Помета |
|---|---|---|---|---|
| С1 | — | «требовать этого от него» | "to require it of him" | формулировка разбора |
"""

GOOD = """# 甲乙

Ветка A. Конкурент ослаблен: довод назван в §2.

## §2. Связные прочтения и отсечение

### Матрица прочтений

### Тексты употребления

## Итоговая формула

**связное прочтение [ВЫВОД]:** *"to require something of someone"* / «требовать чего-л. от кого-л.» — на чём держится: роль.

# §6. Единицы перевода

| ID | Оригинал | RU | EN | Помета |
|---|---|---|---|---|
| С1 | — | «требовать чего-л. от кого-л.» | "to require something of someone" | формулировка разбора |
"""


# Ветка В, где ветка A упомянута лишь для сравнения, и «точно так же» — сравнение:
# ни W9, ни W7 здесь срабатывать не должны.
BRANCH_V = GOOD.replace(
    "Ветка A. Конкурент ослаблен: довод назван в §2.",
    "## Где сложено [ВЫВОД] — в Японии, ветка В\n\n"
    "В отличие от ветки A, сложения в Китае не было; точно так же и запись японская.",
).replace("### Матрица прочтений\n\n### Тексты употребления\n\n", "")

EXPRESS_GOOD = """## Композиция

**Буквально** — つくる + 一道を専門とする人
**EN (JMdict / по частям JMdict):** to make 作 + a person who takes one field as their speciality 家
**RU:** создавать 作 + человек, который специализируется в одной области 家

**Связное прочтение [вывод]** — 芸術作品をつくることを専門とする人。

- **作（サク）** — 「つくる。こしらえる。わざとする。」
  **В сумме** — 「つくる」.
  **EN (JMdict, 1597890, группа 1):** to make
  **RU:** создавать
- **家（カ）** — 「一道を専門とする人。それにすぐれている人。行動にある特徴をもつ人。」
  **В сумме** — 「一道を専門とする人」
  **EN (по частям JMdict):** a person who takes one field as their speciality
  **RU:** человек, который специализируется в одной области
"""

EXPRESS_TIME_BAD = """### Композиция

**Буквально** — ある長さの時 + 範囲
**EN** — a length of time 時間 + range 帯
**RU** — отрезок времени 時間 + диапазон 帯

**Связное прочтение [вывод]** — 一日のうちの時間の範囲。

- **時間（ジカン）** — 「時刻と時刻との間。ある長さの時。」
  **В сумме** — 「ある長さの時」
  **EN** — a length of time
  **RU** — отрезок времени
- **帯（タイ）** — 「おびのような地域。あたり。」
  **В сумме** — 「範囲」
  **EN** — range
  **RU** — диапазон

В определении 周波数帯 встречается 範囲.
"""


class ExpressComposition(unittest.TestCase):
    def test_exact_fragments_and_translations_pass(self):
        self.assertEqual(check_glosses.check_express_composition(EXPRESS_GOOD), [])

    def test_parallel_gloss_fails_even_if_repeated_in_all_three_lines(self):
        errors = check_glosses.check_express_composition(EXPRESS_TIME_BAD)
        self.assertEqual(len(errors), 1)
        self.assertIn("«範囲» отсутствует в глоссе 帯", errors[0])

    def test_source_wording_does_not_excuse_different_translations(self):
        text = EXPRESS_TIME_BAD.replace("範囲", "おびのような地域")
        text = text.replace("**EN** — range\n", "**EN** — a belt-shaped region\n")
        text = text.replace("**RU** — диапазон\n", "**RU** — территория в форме полосы\n")
        errors = check_glosses.check_express_composition(text)
        self.assertEqual(len(errors), 2)
        self.assertTrue(any("EN суммы" in error for error in errors))
        self.assertTrue(any("RU суммы" in error for error in errors))

    def test_missing_component_gloss_is_flagged(self):
        text = EXPRESS_GOOD.split("  **В сумме** — 「一道を専門とする人」")[0]
        self.assertTrue(any("у 家 нет фрагмента" in error
                            for error in check_glosses.check_express_composition(text)))

    def test_pending_literal_allows_a_contextual_reading(self):
        text = """## Композиция

**Буквально** — сумма не установлена.

**Связное прочтение [вывод]** — 一日のうちの時間の範囲。
**EN** — A range of time.
"""
        self.assertEqual(check_glosses.check_express_composition(text), [])

    def test_variants_are_checked_independently(self):
        second = EXPRESS_GOOD.split("**Буквально**", 1)[1]
        text = EXPRESS_GOOD + "\n**Буквально**" + second.replace("つくる +", "芸術作品をつくる +", 1)
        errors = check_glosses.check_express_composition(text)
        self.assertEqual(len(errors), 1)
        self.assertIn("оригинал суммы", errors[0])

    def test_group_checks_compounds_around_a_simple_word(self):
        first = EXPRESS_GOOD.replace("## Композиция", "### Композиция")
        simple = "## 帯びる\n\n### Композиция\n\n**Роль знака** — основа おび-.\n"
        summary = "## Значения 帯 в разобранных употреблениях\n"
        text = "## 作家\n\n" + first + "\n" + simple + "\n## 時間帯\n\n" + EXPRESS_TIME_BAD + "\n" + summary
        errors = check_glosses.check_express_composition(text)
        self.assertEqual(len(errors), 1)
        self.assertIn("«範囲» отсутствует в глоссе 帯", errors[0])


def run(text):
    """Прогнать сверщик по тексту разбора; вернуть (код возврата, вывод)."""
    with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8",
                                     delete=False) as f:
        f.write(text)
        path = f.name
    try:
        return run_path(path)
    finally:
        os.unlink(path)


def run_path(path):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = check_glosses.main(path)
    return code, out.getvalue()


class NewWarnings(unittest.TestCase):

    def test_bad_fires_w7_w8_w9(self):
        _, out = run(BAD)
        for w in ("[W7]", "[W8]", "[W9]"):
            self.assertEqual(out.count(w), 1, f"{w} должен сработать ровно раз:\n{out}")

    def test_good_is_silent(self):
        _, out = run(GOOD)
        for w in ("[W7]", "[W8]", "[W9]"):
            self.assertNotIn(w, out, out)

    def test_branch_from_heading_and_comparison_not_flagged(self):
        _, out = run(BRANCH_V)
        self.assertNotIn("[W9]", out, out)
        self.assertNotIn("[W7]", out, out)

    def test_negated_certainty_is_flagged(self):
        _, out = run(GOOD.replace("Конкурент ослаблен", "Конкурент отсечён не окончательно"))
        self.assertIn("[W7]", out, out)

    def test_chain_link_rejects_analysis_gloss_in_both_formats(self):
        for label in ("**1. (Китай)**", "**1. (Япония)**", "**1. Китайское:**"):
            with self.subTest(label=label):
                link = label + ' *"to require something of someone"* / «требовать чего-л. от кого-л.»'
                text = GOOD.replace("# §6.", "## Связь значений\n\n" + link + "\n\n# §6.")
                _, out = run(text)
                self.assertIn("[E4]", out, out)
                self.assertIn("звене «Связи значений»", out, out)

    def test_examples_have_no_errors(self):
        ex = os.path.join(TOOL, "examples")
        for name in ("上達.md", "小遣い.md"):
            code, out = run_path(os.path.join(ex, name))
            self.assertEqual(code, 0, f"{name}:\n{out}")
            self.assertIn("Ошибок: 0", out, name)


if __name__ == "__main__":
    unittest.main()
