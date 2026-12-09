#!/usr/bin/env python3
"""Проверка текста экспресс-разбора, подготовленного к отправке в чат."""

import argparse
import re
from pathlib import Path

from check_glosses import EXPRESS_LITERAL, check_express_composition, express_translation


SECTIONS = (
    "Тип происхождения слова",
    "Место сложения",
    "Старшее значение",
    "Современное значение",
    "Остальные значения",
    "Связь значений",
    "Композиция",
    "Тип связи",
)
GLOSS = re.compile(r"^「.+」$")
VALUE_BLOCK = re.compile(r"^\*\*(Толкование|Пример)(?:\s*\[[^]]+\])?\*\*")
COMPOSITION_BLOCK = re.compile(
    r"^\*\*(Буквально(?: [^*]+)?|Роль знака|Сокращение|Глосса знака|Открыто)\*\*"
)
TYPE_CODE = re.compile(r"(?<![\w-])[234]-\d+(?![\w-])")
SCHEMA_TYPE_ROW = re.compile(
    r"^\|\s*([234]-\d+)\s*\|[^|\n]*\|\s*([^|\n]+?)\s*\|",
    re.MULTILINE,
)
SCHEMA_TYPE_NAMES = dict(SCHEMA_TYPE_ROW.findall(
    Path(__file__).with_name("references").joinpath("SCHEMA.md").read_text(encoding="utf-8")
))


def heading_blocks(lines, level):
    """Вернуть текст до первого заголовка и блоки заданного уровня."""
    heading = re.compile(rf"^{'#' * level} +(.+)$")
    introduction, blocks = [], []
    body = introduction
    for line in lines:
        match = heading.fullmatch(line)
        if match:
            body = []
            blocks.append((match.group(1).strip(), body))
        else:
            body.append(line)
    return introduction, blocks


def plain_line(line):
    return line.strip().rstrip("\\").rstrip()


def translation_pair(lines, start):
    pair = lines[start:start + 2]
    return len(pair) == 2 and all(
        express_translation(line, language) for line, language in zip(pair, ("EN", "RU"))
    )


def validate_section(word, section, body):
    label = f"{word}, «{section}»"
    if not any(line.strip() for line in body):
        return [f"{label}: раздел пуст."]
    lines = [plain_line(line) for line in body]
    errors = []
    if section == "Композиция":
        blocks = [line for line in lines if COMPOSITION_BLOCK.match(line.removeprefix("- "))]
        if not blocks:
            errors.append(f"{label}: нужен блок «Буквально», «Роль знака» или другой применимый блок композиции.")
        for index, line in enumerate(lines):
            if line.removeprefix("- ").startswith("**Связное прочтение [вывод]**"):
                if not translation_pair(lines, index + 1):
                    errors.append(f"{label}: связное прочтение должно иметь последовательные EN и RU.")
    if section in SECTIONS[2:5]:
        value_blocks = [(index, match.group(1)) for index, line in enumerate(lines)
                        if (match := VALUE_BLOCK.match(line))]
        expected = "Толкование"
        for index, kind in value_blocks:
            unavailable = lines[index].endswith("пока не подтверждён.") or lines[index].endswith(
                "пока не подтверждено."
            )
            if not unavailable and not translation_pair(lines, index + 1):
                errors.append(f"{label}: после «{kind}» нужны последовательные EN и RU.")
            if expected == "Пример" and kind == "Толкование":
                errors.append(f"{label}: перед следующим толкованием нужен пример.")
            expected = "Пример" if kind == "Толкование" else "Толкование"
        if expected == "Пример":
            errors.append(f"{label}: после толкования нужен пример.")
        if section in SECTIONS[2:4] and not any(kind == "Толкование" for _, kind in value_blocks):
            if not any(line.startswith("**Открыто**") for line in lines):
                errors.append(f"{label}: укажи толкование с примером или явно обозначь пробел.")
    if section == "Тип связи":
        # Адрес ссылки может содержать код типа, даже когда его нет в тексте.
        text = re.sub(r"\]\([^\n)]*\)", "]", "\n".join(lines)).casefold()
        for code in dict.fromkeys(TYPE_CODE.findall(text)):
            name = SCHEMA_TYPE_NAMES.get(code)
            if name and name.casefold() not in text:
                errors.append(f"{label}: для {code} укажи русское название «{name}».")
        if not errors and not re.search(r"[а-яё]", text):
            errors.append(f"{label}: назови тип связи или опиши отношение по-русски.")
    return errors


def validate_summary(title, body):
    lines = [plain_line(line) for line in body]
    glosses = [index for index, line in enumerate(lines) if GLOSS.fullmatch(line)]
    if not glosses and not any(line.startswith("**Открыто**") for line in lines):
        return [f"«{title}»: нужны словарные глоссы или явно обозначенный пробел."]

    errors = []
    translations = set()
    for index in glosses:
        if not translation_pair(lines, index + 1):
            errors.append(f"«{title}»: после оригинала {lines[index]} нужны отдельные строки EN и RU подряд.")
            continue
        translations.update((index + 1, index + 2))
        english = express_translation(lines[index + 1], "EN")
        if re.search(r'[/"“”«»]', english):
            errors.append(f"«{title}»: английские глоссы перечисли через запятую, без кавычек и косых черт.")
    for index, line in enumerate(lines):
        if index not in translations and (express_translation(line, "EN") or express_translation(line, "RU")):
            errors.append(f"«{title}»: каждый блок перевода начинай с отдельной строки оригинала.")
    return errors


def validate_answer(markdown, words, sections=SECTIONS, kanji=()):
    """Сверить итоговое сообщение с объёмом исходного запроса."""
    group = len(words) > 1
    introduction, blocks = heading_blocks(markdown.splitlines(), 2 if group else 1)
    if any(line.strip() for line in introduction):
        return ["Начни ответ с заголовка первого слова. Содержательный разбор должен быть в чате."]

    summaries = [f"Значения {character} в разобранных употреблениях" for character in kanji]
    names = [re.split(r"\s*[（(]|\s+—\s+", title, maxsplit=1)[0] for title, _ in blocks[:len(words)]]
    if names != list(words) or [title for title, _ in blocks[len(words):]] != summaries:
        return ["В чате нужны заголовки всех запрошенных слов по порядку, затем запрошенная сводка."]

    errors = []
    for word, (_, body) in zip(words, blocks):
        preface, selected = heading_blocks(body, 3 if group else 2)
        if any(line.strip() for line in preface) or [title for title, _ in selected] != list(sections):
            errors.append(f"{word}: в чате нужны разделы по порядку — {', '.join(sections)}.")
            continue
        for section, content in selected:
            errors.extend(validate_section(word, section, content))
    for title, body in blocks[len(words):]:
        errors.extend(validate_summary(title, body))

    if any(EXPRESS_LITERAL.fullmatch(plain_line(line)) for line in markdown.splitlines()):
        errors.extend(check_express_composition(markdown))
    return list(dict.fromkeys(errors))


def common_kanji(words):
    common = set.intersection(*(set(word) for word in words))
    return sorted(character for character in common if re.fullmatch(r"[㐀-鿿]", character))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answer", type=Path, help="Файл с точным текстом ответа в чат.")
    parser.add_argument("--words", nargs="+", required=True, help="Слова из исходного запроса по порядку.")
    summary = parser.add_mutually_exclusive_group()
    summary.add_argument("--kanji", nargs="+", help="Целевой кандзи или несколько знаков для сводки.")
    summary.add_argument("--no-summary", action="store_true", help="Пользователь исключил сводку.")
    parser.add_argument("--sections", nargs="+",
                        choices=(*SECTIONS, "Общее резюме", "Значение"), default=SECTIONS,
                        help="Разделы, которые пользователь запросил явно.")
    args = parser.parse_args()
    kanji = () if args.no_summary or len(args.words) == 1 else args.kanji or common_kanji(args.words)
    errors = validate_answer(args.answer.read_text(encoding="utf-8"), args.words, args.sections, kanji)
    for error in errors:
        print(f"[ANSWER] {error}")
    if not errors:
        print("Экспресс-разбор: текст для чата проверен.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
