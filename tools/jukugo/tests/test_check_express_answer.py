"""Регрессии на подмену ответа в чате отчётом о завершении работы."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_check_glosses import EXPRESS_GOOD

from check_express_answer import SECTIONS, common_kanji, validate_answer


STATUS_ONLY = """Сделал японский экспресс-разбор всех семи слов и сводку значений 治.
Сохранил отчёт, источники и состояние исследования. Коммит f6df617.

Чтение チ охватывает два разных значения.

[Отчёт](report.md) · [Источники](sources.md) · [Состояние](state.md)
"""
SUMMARY = r"""## Значения 治 в разобранных употреблениях

**治（なおる） — 治る**

「病気がなおる。」\
**EN (JMdict)** — to get better, to get well\
**RU** — Болезнь проходит.
"""
VALUE = r"""**Толкование** — 「病気がなおる。」\
**EN** — To recover.\
**RU** — Выздороветь.

**Пример** — 「けがが治る」\
**EN** — An injury heals.\
**RU** — Травма заживает.
"""
SECTION_CONTENT = {
    "Общее резюме": "治る обозначает выздоровление.",
    "Значение": VALUE.split("\n\n", 1)[0],
    "Тип происхождения слова": "和語.",
    "Место сложения": "Япония.",
    "Старшее значение": VALUE,
    "Современное значение": VALUE,
    "Остальные значения": "Рассмотрено одно значение.",
    "Связь значений": "Употребления относятся к одному значению.",
    "Композиция": "**Роль знака** — запись лексической основы.",
    "Тип связи": "Глагольная основа и окончание.",
}


def word_block(word, *, sections=SECTIONS, group=True):
    word_heading, section_heading = ("##", "###") if group else ("#", "##")
    blocks = [f"{word_heading} {word}"]
    blocks.extend(f"{section_heading} {section}\n\n{SECTION_CONTENT[section]}" for section in sections)
    return "\n\n".join(blocks) + "\n\n"


class ExpressAnswer(unittest.TestCase):
    def test_summary_of_work_and_links_is_not_a_chat_answer(self):
        words = ("明治", "治療", "政治", "治る", "治す", "治まる", "自治体")
        errors = validate_answer(STATUS_ONLY, words, kanji=("治",))
        self.assertIn("Начни ответ с заголовка первого слова", errors[0])

    def test_seven_word_answer_requires_sections_under_every_word(self):
        words = ("明治", "治療", "政治", "治る", "治す", "治まる", "自治体")
        complete = "".join(word_block(word) for word in words) + SUMMARY
        self.assertEqual(validate_answer(complete, words, kanji=("治",)), [])
        incomplete = complete.replace(word_block("治す"), word_block("治す", sections=SECTIONS[:-1]))
        self.assertTrue(any(error.startswith("治す:") for error in validate_answer(incomplete, words, kanji=("治",))))

    def test_requested_word_order_and_group_summary_are_enforced(self):
        words = ("治る", "治す")
        complete = "".join(word_block(word) for word in words) + SUMMARY
        self.assertEqual(validate_answer(complete, words, kanji=("治",)), [])
        self.assertTrue(validate_answer(complete, tuple(reversed(words)), kanji=("治",)))
        self.assertTrue(validate_answer(complete.removesuffix(SUMMARY), words, kanji=("治",)))

    def test_explicit_composition_only_still_includes_summary_in_chat(self):
        words = ("治る", "治す")
        sections = ("Композиция",)
        answer = "".join(word_block(word, sections=sections) for word in words)
        self.assertEqual(validate_answer(answer, words, sections), [])
        self.assertTrue(validate_answer(answer, words, sections, kanji=("治",)))
        self.assertEqual(validate_answer(answer + SUMMARY, words, sections, kanji=("治",)), [])

    def test_summary_translations_must_be_contiguous_and_match_format(self):
        words = ("治る", "治す")
        prefix = "".join(word_block(word) for word in words)
        for altered in (
            SUMMARY.replace("**EN (JMdict)**", "\n**EN (JMdict)**"),
            SUMMARY.replace("**EN (JMdict)**", "**RU**", 1),
            SUMMARY.replace("to get better, to get well", "“to get better” / “to get well”"),
            SUMMARY.replace("\n\n「病気がなおる。」", " — 「病気がなおる。」"),
        ):
            with self.subTest(altered=altered):
                self.assertTrue(validate_answer(prefix + altered, words, kanji=("治",)))

    def test_single_word_needs_no_summary(self):
        self.assertEqual(validate_answer(word_block("治る（なおる）", group=False), ("治る",)), [])

    def test_cli_accepts_the_requested_short_answer_sections(self):
        sections = ("Общее резюме", "Значение", "Композиция", "Тип связи")
        answer = word_block("治る（なおる）", sections=sections, group=False)
        checker = Path(__file__).resolve().parents[1] / "check_express_answer.py"
        with tempfile.TemporaryDirectory() as temp:
            draft = Path(temp) / "answer.md"
            draft.write_text(answer, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(checker), str(draft), "--words", "治る", "--sections", *sections],
                capture_output=True, text=True,
            )
        self.assertEqual(result.returncode, 0, result.stderr or result.stdout)

    def test_connection_type_codes_require_the_corresponding_russian_names(self):
        answer = word_block("手頃（てごろ）", sections=("Тип связи",), group=False)
        name = "Определяющее и определяемое"
        for body, missing in (
            ("**2-4, 修飾・被修飾.** 頃 задаёт размер.", [name]),
            (f"**{name}** (2-4, 修飾・被修飾).", []),
            (f"**{name}** (2-4). Возможен также 2-8.", ["С суффиксом"]),
            (f"**{name}** (2-4). [Схема](SCHEMA.md#2-8)", []),
            ("修飾・被修飾", ["по-русски"]),
            ("Точный тип остаётся открытым.", []),
        ):
            with self.subTest(body=body):
                draft = answer.replace(SECTION_CONTENT["Тип связи"], body)
                errors = validate_answer(draft, ("手頃",), ("Тип связи",))
                self.assertEqual(len(errors), len(missing))
                for part in missing:
                    self.assertTrue(any(part in error for error in errors))

    def test_chat_draft_runs_literal_sum_check(self):
        answer = "# 作家（さっか）\n\n" + EXPRESS_GOOD.replace(
            "専門とする人。\n", "専門とする人。\n**EN** — An artistic creator.\n**RU** — Создатель произведений.\n",
        )
        self.assertEqual(validate_answer(answer, ("作家",), ("Композиция",)), [])
        errors = validate_answer(
            answer.replace("to make 作 +", "to create artistic works 作 +"),
            ("作家",),
            ("Композиция",),
        )
        self.assertTrue(any("EN суммы" in error for error in errors))

    def test_shared_kanji_can_be_inferred(self):
        self.assertEqual(common_kanji(("治る", "治療", "政治")), ["治"])
        self.assertEqual(common_kanji(("治療", "帯びる")), [])
