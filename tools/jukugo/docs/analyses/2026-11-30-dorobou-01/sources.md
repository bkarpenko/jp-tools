# Источники 2026-11-30-dorobou-01

- B01 · 2026-11-30T00:35:23+03:00 · BCCWJ, `python tools/jukugo/goshu.py 泥棒`, точная форма. Результат: ドロボウ, существительное, 混種語, 8.14 pmw LUW2, 9.9 pmw SUW. Ветка Ж. Вход: таблицы `shared/data/`.
- J00 · 2026-11-30T00:35:23+03:00 · 日本国語大辞典 第二版, вход на платформу. Chromium в первом доступном запуске вернул `net::ERR_CERT_AUTHORITY_INVALID`. [JapanKnowledge](https://japanknowledge.com/psnl/)
- C00 · 2026-11-30T00:35:23+03:00 · 漢語大詞典, вход на платформу. Chromium в первом доступном запуске вернул `net::ERR_CERT_AUTHORITY_INVALID`. [漢語辭典總匯](https://www.hanyucidian.org/)

## Статьи и поиски

Все времена ниже — UTC. Вошёл на обе площадки через Playwright Chromium с временным профилем и штатными формами. Проверка TLS работала с CA среды, добавленным в профиль. Сохраняются выбранные выдержки из статьи или только результат проверки. Настройки входа и полные страницы исключены.

| ID, время | Запрос, охват и открытая страница | Результат и материал |
|---|---|---|
| J00a · 2026-11-29 21:38:16 | 日本国語大辞典 第二版, 泥棒, 個別検索／見出し／完全一致. [Выдача POST](https://japanknowledge.com/psnl/search/nikkoku/) | Две статьи, どろぼ и どろぼう. См. J01–J02. |
| C01 · 2026-11-29 21:38:17 | 漢語大詞典（第一版+訂補）, точный заголовок [泥棒](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E6%B3%A5%E6%A3%92) | После перенаправления на [домашнюю страницу словарного приложения](https://www.hanyucidian.org/dictionary/default?page=home) получено `No search results for "泥棒"`. Положительный контроль C03. |
| J01 · 2026-11-29 21:38:29 | 日本国語大辞典 第二版, [どろ‐ぼ【泥棒・泥坊】](https://japanknowledge.com/psnl/display/?lid=2002031607fcuAT4sz9V) | Вариант формы. Пример 1678 г. [Выдержки](sources/jp.md#j01). |
| J02 · 2026-11-29 21:38:34 | 日本国語大辞典 第二版, [どろ‐ぼう【泥棒・泥坊（バウ）】](https://japanknowledge.com/psnl/display/?lid=20020316092a7yEt7obq) | Значения (1), (2), 語源説, 方言 и 表記. [Выдержки](sources/jp.md#j02). |
| C02 · 2026-11-29 21:39:01 | 漢語大詞典（第一版+訂補）, точный заголовок [泥坊](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E6%B3%A5%E5%9D%8A) | Та же [страница переадресации](https://www.hanyucidian.org/dictionary/default?page=home), `No search results for "泥坊"`. Положительный контроль C03. |
| C03 · 2026-11-29 21:39:02 | 漢語大詞典（第一版+訂補）, точный заголовок [日課](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E6%97%A5%E8%AA%B2) | Положительный контроль: статья rì kè, т. 10, три значения. В строке пути подтверждён нужный словарь. [Выдержки](sources/zh.md#c03). |
| C04 · 2026-11-29 21:39:04 | 漢語大詞典（第一版+訂補）, [光棍](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E5%85%89%E6%A3%8D), guāng gùn | Историческое значение № 1, сопоставлено по японской версии 語源説 (4). [Выдержки](sources/zh.md#c04). |
| J03 · 2026-11-29 21:39:07 | 日本国語大辞典 第二版, 泥坊, 個別検索／見出し／完全一致. [Выдача POST](https://japanknowledge.com/psnl/search/nikkoku/) | Те же две статьи и どろんぼ, проверенная отдельно в J07. |
| J04 · 2026-11-29 21:39:11 | То же, とろぼう. [Выдача POST](https://japanknowledge.com/psnl/search/nikkoku/) | Один одноимённый заголовок J08. |
| J05 · 2026-11-29 21:39:14 | То же, 泥田棒. [Выдача POST](https://japanknowledge.com/psnl/search/nikkoku/) | Один заголовок J06. |
| J05a · 2026-11-29 21:39:18 | То же, 土呂坊. [Выдача POST](https://japanknowledge.com/psnl/search/nikkoku/) | Заголовка в выдаче нет. Версия 語源説 (5) остаётся открытой. |
| J06 · 2026-11-29 21:39:33 | 日本国語大辞典 第二版, [どろた‐ぼう【泥田棒】](https://japanknowledge.com/psnl/display/?lid=20020315d9faI0l3wWIc) | Датированные примеры 1706 и 1709 гг. Японская параллель к региональному значению. [Выдержки](sources/jp.md#j06). |
| J07 · 2026-11-29 21:39:38 | 日本国語大辞典 第二版, [どろん‐ぼ【泥坊】](https://japanknowledge.com/psnl/display/?lid=200203164847oKq2K6L4) | Другой заголовок, пример 1729 г. [Выдержки](sources/jp.md#j07). |
| J08 · 2026-11-29 21:39:41 | 日本国語大辞典 第二版, [とろぼう](https://japanknowledge.com/psnl/display/?lid=200203160893nTL1C2p1) | Жаргонное «свеча», ссылка на словарную фиксацию 1931 г. [Выдержки](sources/jp.md#j08). |
| T01 · 2026-11-29 21:39:42 | 中國哲學書電子化計劃, [漢代之後, 泥棒](https://ctext.org/post-han?searchu=%E6%B3%A5%E6%A3%92) | HTTP 200, страница `Checking the security of your connection…` с запретом автоматического доступа. Выдача и число попаданий недоступны. Проверка прекращена на барьере доступа, заключение об охвате корпуса не делается. |
| C05 · 2026-11-29 21:40:07 | 漢語大詞典（第一版+訂補）, [泥](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E6%B3%A5), все пять чтений | Проверены статья и вхождения 泥棒／泥坊. Выбрано ní (1); прямых вхождений пары нет. [Выдержки](sources/zh.md#c05) |
| C06 · 2026-11-29 21:40:08 | То же, [棒](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E6%A3%92), bàng | Проверены семь номеров и вхождения 泥棒／泥坊. Выбрано (1); прямых вхождений пары нет. [Выдержки](sources/zh.md#c06) |
| J09 · 2026-11-29 21:40:12–15 | 日本国語大辞典 第二版, 泥, 個別検索／見出し／完全一致, [どろ【泥】](https://japanknowledge.com/psnl/display/?lid=200203158473NwjiIoY4) | (1) «грязь», (2) «вор» как сокращение от どろぼう. [Выдержки](sources/jp.md#j09) |
| J10 · 2026-11-29 21:40:22, 21:41:46 | То же, 棒, [ぼう【棒】](https://japanknowledge.com/psnl/display/?lid=200203cdf3ac23VH25yA) | Предметное (1), в том числе ранние примеры. Глоссы проверены также под 字音語素 в J11. [Выдержки](sources/jp.md#j10) |
| J11 · 2026-11-29 21:41:50 | То же, [ぼう〔字音語素〕](https://japanknowledge.com/psnl/display/?lid=200203cde90e96m4zemD), 棒 (1)–(2), 坊 (1)–(4) | Слово どろぼう отсутствует в списках примеров при обоих знаках. [Выдержки](sources/jp.md#j11) |
| J12a · 2026-11-29 21:41:57 | То же, 坊, 個別検索／見出し／完全一致. [Выдача POST](https://japanknowledge.com/psnl/search/nikkoku/) | Пять заголовков. Проверены 坊（ぼう） и ぼう〔字音語素〕. |
| J13a · 2026-11-29 21:42:00 | То же, 光棍, 個別検索／見出し／完全一致. [Выдача POST](https://japanknowledge.com/psnl/search/nikkoku/) | Один заголовок, こうこん (J13). |
| J14 · 2026-11-29 21:42:04–10 | То же, отдельные запросы でるほう, 押取坊 и 取奪 с тем же охватом. [Выдача POST](https://japanknowledge.com/psnl/search/nikkoku/) | Три пустые выдачи. Целиком исходные формы в этих поисках не найдены. |
| J12 · 2026-11-29 21:42:28 | 日本国語大辞典 第二版, [ぼう［バウ］【坊】](https://japanknowledge.com/psnl/display/?lid=200203cdec01kX4uHso3), 接尾 (1)–(2) | Суффикс, называющий человека. Словарные параллели в 接尾 (2) включают 暴れん坊 и 朝寝坊. Датированная цитата этого номера — 1756 г. [Выдержки](sources/jp.md#j12) |
| J13 · 2026-11-29 21:42:32 | То же, [こう‐こん【光棍】](https://japanknowledge.com/psnl/display/?lid=20020172658381wps3HP) | Японское заимствование с чтением クヮウコン. 『東見記』 (1686) толкует как искусного вора. [Выдержки](sources/jp.md#j13) |
| J15a · 2026-11-29 21:42:39 | То же, 取る, 個別検索／見出し／完全一致. [Выдача POST](https://japanknowledge.com/psnl/search/nikkoku/) | Один заголовок, とる (J15). |
| C07a · 2026-11-29 21:42:41 | 漢語大詞典（第一版+訂補）, [盗](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E7%9B%97), dào | 盗 отсылает к 盜. Запрос по японскому варианту написания из 表記 J02. |
| C07 · 2026-11-29 21:42:42 | То же, [盜](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E7%9B%9C), dào | № 1 «красть, грабить», № 3 «вор, грабитель». Китайское лексическое и графическое соответствие отдельного знака. [Выдержки](sources/zh.md#c07) |
| E01 · 2026-11-29 21:40–21:42 | JMdict (выгрузка 2026-11-29), [официальный XML](https://ftp.edrdg.org/pub/Nihongo/JMdict_e.gz) | Проверены статьи по написанию и чтению, номера групп и английские глоссы. [Выдержки](sources/en.md) |
| J15 · 2026-11-29 21:42:55 | 日本国語大辞典 第二版, [と・る【取・執・採・捕・撮】](https://japanknowledge.com/psnl/display/?lid=20020314f51eL9hD7nQz), (4) | Значение «отнять, украсть», с датированным ранним контекстом. [Выдержки](sources/jp.md#j15) |
