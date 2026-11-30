# Источники 2026-11-30-kekkou-01

Время в журнале — UTC, 2026-11-30. Словарные обращения через Playwright, Chromium, `launch_persistent_context` с временным профилем. Вход выполнен через штатные формы с переменными среды. В постоянных материалах краткие выдержки без состояния входа.

| ID и время (UTC) | Источник, запрос и охват | Результат и материал |
|---|---|---|
| B01 · 07:35Z | BCCWJ, точная форма 結構, `python tools/jukugo/goshu.py 結構` | ケッコウ, 漢語. [Вывод](sources/bccwj.md). |
| J00 · 07:34Z | JapanKnowledge Personal, [форма входа через страницу подписки](https://japanknowledge.com/personal/) | HTTP 200, штатный вход. Первый запуск Chromium в системной песочнице прерван Crashpad с `setsockopt: Operation not permitted`. Повтор через разрешённый запуск успешен. |
| C00 · 07:35Z | hanyucidian.org, [форма входа](https://www.hanyucidian.org/login) | HTTP 200, штатный вход. |
| C01 · 07:36:38Z | 漢語大詞典（第一版+訂補）, [結構 jié gòu](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E7%B5%90%E6%A7%8B), точный заголовок | Т. 18, 糸部, 結. № 1–5, вариант 結搆. [Выдержки](sources/zh.md#c01). |
| JQ01 · 07:36Z | 日国 第二版, [個別検索](https://japanknowledge.com/psnl/search/nikkoku/), 結構, 見出し／完全一致 | Две статьи, J01 и J02. |
| J02 · 07:36:58Z | 日国 第二版, [けっ‐こ【結構】](https://japanknowledge.com/psnl/display/?lid=2002015c6353rR4CLjYx) | Вариант けっこう, пример 1563 г. [Выдержка](sources/jp.md#j02). |
| J01 · 07:37:03Z | 日国 第二版, [けっ‐こう【結構】](https://japanknowledge.com/psnl/display/?lid=2002015c6cc35lP97646), 【一】–【三】, 発音, 表記 | Именные, предикативные и наречное употребления. Японская фиксация 1031 г., китайская параллель 王延寿. [Выдержки](sources/jp.md#j01). |
| JQ02 · 07:37Z | 日国 第二版, [個別検索](https://japanknowledge.com/psnl/search/nikkoku/), 結搆, 見出し／完全一致 | Отдельного заголовка в выдаче нет при положительном JQ01. Написание есть в 表記 и примерах J01. |
| JQ03 · 07:37–07:41Z | 日国 第二版, [個別検索](https://japanknowledge.com/psnl/search/nikkoku/), けつ, こう, 見出し／完全一致 | Оба заголовка 字音語素 найдены. На одном заходе истекла сессия. После повторного входа открылись J03 и J04. |
| C02 · 07:39:56Z | 漢語大詞典（第一版+訂補）, [結](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E7%B5%90), точный заголовок | 結¹ jié, № 1–14, 結² jiē и 結³ jì. Для стройки проверены № 3 и № 6. Поиск 結構, 结构, 結搆 без вхождений по открытому тексту статьи. Первый заход вернул форму входа, повтор успешен. [Выдержки](sources/zh.md#c02). |
| C03 · 07:39:57Z | 漢語大詞典（第一版+訂補）, [構 gòu](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E6%A7%8B), точный заголовок | № 1–14. Проверены № 1–2, точных вхождений целого по трём написаниям нет. Первый заход вернул форму входа, повтор успешен. [Выдержки](sources/zh.md#c03). |
| C04 · 07:39:59Z | 漢語大詞典（第一版+訂補）, [結搆 jié gòu](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E7%B5%90%E6%90%86), точный заголовок | Отсылка к 結構. [Выдержка](sources/zh.md#c04). |
| C05 · 07:40:00Z | 漢語大詞典（第一版+訂補）, [結屋 jié wū](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E7%B5%90%E5%B1%8B), точный заголовок | Строительная параллель для 結¹ № 6. [Выдержка](sources/zh.md#c05). |
| C06 · 07:40:01Z | hanyucidian.org, пробный точный заголовок 營構 в ресурсе hydcdcx, [открывшаяся главная](https://www.hanyucidian.org/dictionary/default?page=home) | Перенаправление без статьи. В выводе не использовано. |
| T01 · 07:39:42Z | 中國哲學書電子化計劃, [поиск книги 文選](https://ctext.org/searchbooks.pl?if=gb&searchu=%E6%96%87%E9%81%B8) | HTTP 200, экран `Checking the security of your connection…`. Текст и независимая датировка отсутствуют. |
| J03 · 07:40:54Z | 日国 第二版, [けつ〔字音語素〕](https://japanknowledge.com/psnl/display/?lid=2002015bae3eHR4nW6t3), 結 № 1–6 | Точное 結構 под № 4. [Выдержка](sources/jp.md#j03). |
| J04 · 07:41:01Z | 日国 第二版, [こう〔字音語素〕](https://japanknowledge.com/psnl/display/?lid=2002016c0ab9i1eyuOf1), 構 № 1–3 | Точное 結構 под № 1. [Выдержка](sources/jp.md#j04). |
| J05 · 07:41:29Z | 日国 第二版, [けっ‐こう【結講】](https://japanknowledge.com/psnl/display/?lid=2002015c6f1ft38z3Ie2), 見出し／完全一致 | Отдельный буддийский термин. В J01 結講 встречается также как написание в цитате со значением подготовки. [Выдержка](sources/jp.md#j05). |
| J06 · 07:41:36Z | 日国 第二版, [結廬](https://japanknowledge.com/psnl/display/?lid=2002015e01fchOLP53X6), 見出し／完全一致 | Японская параллель к 結 № 4 с явным объектом. [Выдержка](sources/jp.md#j06). |
| J07 · 07:41:45Z | 日国 第二版, [構築](https://japanknowledge.com/psnl/display/?lid=20020178e997I0Q31KkQ), 見出し／完全一致 | Японская параллель к 構 № 1 и к переходу от строительства к устройству результата. [Выдержка](sources/jp.md#j07). |
| JQ04 · 07:41Z | 日国 第二版, [個別検索](https://japanknowledge.com/psnl/search/nikkoku/), 魯霊光殿賦 и 王延寿, 見出し／完全一致 | Отдельных заголовков в выдаче нет, контроль JQ01 положительный. Атрибуция берётся из J01 и C01. |
| E01 · 07:35Z | [Официальный JMdict от EDRDG](https://ftp.edrdg.org/pub/Nihongo/JMdict_e.gz), английская XML-выгрузка от 2026-11-30 | Проверены написания, чтения и группы глосс. [Выдержки](sources/en.md). |
| C07 · 07:46:48Z | 漢語大詞典（第一版+訂補）, [靈光殿](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E9%9D%88%E5%85%89%E6%AE%BF) | Дворец и цитата из предисловия к оде, повтор общего свидетельства C08. |
| C08 · 07:46:49Z | 漢語大詞典（第一版+訂補）, [魯靈光殿](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E9%AD%AF%E9%9D%88%E5%85%89%E6%AE%BF) | № 1, название дворца, предисловие ханьского 王延寿. [Выдержки](sources/zh.md#c08). |
| C09 · 07:46:51Z | 漢語大詞典（第一版+訂補）, [文選](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E6%96%87%E9%81%B8) | № 2, словарная статья об антологии, полный текст оды здесь отсутствует. |
| C10 · 07:46:52Z | Поиск 王延壽 с запросом hydcdcx. Открылся [大辞海·中国文学卷](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=dacihai_zhongguowenxue&entryName=%E7%8E%8B%E5%BB%B6%E5%A3%BD) | Открыт другой словарь. Для датировки не использован. |
| C11 · 07:47:13Z | 漢語大詞典（第一版+訂補）, [班輸](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E7%8F%AD%E8%BC%B8) | Основное толкование — Лу Бань, указана и трактовка как имён двух мастеров. Та же цитата, что в C01 № 1. [Выдержка](sources/zh.md#c11). |
| C12 · 07:47:15Z | 漢語大詞典（第一版+訂補）, [魯班](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E9%AD%AF%E7%8F%AD) | Подтверждает имя ремесленника и связь с 公輸子. |
| C13 · 07:47:16Z | Поиск 公輸般 с запросом hydcdcx, открылся [大辞海·中国古代史卷](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=dacihai_zhongguo_gudaishi&entryName=%E5%85%AC%E8%BC%B8%E8%88%AC) | Другой словарь, в выводе не использован. |
