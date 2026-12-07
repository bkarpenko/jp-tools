# Источники 2026-12-01-hyoujou-01

- B01 · 2026-12-01T07:13:47Z · BCCWJ, `python tools/jukugo/goshu.py 表情`. [Вывод скрипта](sources/B01.txt).
- J00 · 2026-12-01T07:13:47Z · 日本国語大辞典 第二版, первый переход Chromium с временным обычным профилем вернул `net::ERR_CERT_AUTHORITY_INVALID`. [Платформа](https://japanknowledge.com/personal/)
- C00 · 2026-12-01T07:13:47Z · 漢語大詞典, первый переход Chromium с временным обычным профилем вернул `net::ERR_CERT_AUTHORITY_INVALID`. [Платформа](https://www.hanyucidian.org/)

Оба словаря открывались через Playwright в Chromium, `launch_persistent_context` с временным обычным профилем. Сбой доверия TLS устранён для конкретных хостов после проверки сертификатов системным хранилищем CA и привязки их открытых ключей. Вход выполнен через штатные формы из переменных среды. Журнал содержит только адреса без данных авторизации.

## Статьи и поиски

| Время (UTC), ID | Источник, запрос и охват | Результат и материал |
|---|---|---|
| 2026-12-01T07:13:51Z · E01 | [JMdict, официальная выгрузка EDRDG](https://ftp.edrdg.org/pub/Nihongo/JMdict_e.gz), 2026-12-01 | Проверены глоссы, формы, чтения и номера групп. [Локаторы](sources/en.md) |
| 2026-12-01T07:14:50+00:00 · J00a | [JapanKnowledge Personal](https://japanknowledge.com/personal/) | Вход доступен после проверки TLS. |
| 2026-12-01T07:14:53+00:00 · J00b | [JapanKnowledge, форма входа](https://auth.japanknowledge.com/auth/login/login/jk_personal/) | Штатная авторизация выполнена. |
| 2026-12-01T07:14:57+00:00 · JQ00 | [日国 第二版, 個別検索](https://japanknowledge.com/psnl/search/nikkoku/) | HTTP 200, индекс 日本国語大辞典 第二版 доступен. |
| 2026-12-01T07:14:58+00:00 · C00a | [Hanyucidian, форма входа](https://www.hanyucidian.org/login) | Вход выполнен, но JavaScript на статическом хосте не загрузился. |
| 2026-12-01T07:15:02+00:00 · C01 | [漢語大詞典（第一版+訂補）, точный 表情](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E8%A1%A8%E6%83%85) | Заглушка приложения при HTTP 200. Ресурсы static.hanyucidian.org вернули ошибку доверия TLS. Повтор C02. |
| 2026-12-01T07:15:23+00:00 · JQ01 | [日国 第二版, 表情, 個別検索／見出し／完全一致](https://japanknowledge.com/psnl/search/nikkoku/) | 1件, J01. |
| 2026-12-01T07:15:38+00:00 · J01 | [日国 第二版, ひょう‐じょう【表情】, № 1–2](https://japanknowledge.com/psnl/display/?lid=200203971ccd5QeYLdQA) | Два японских номера, старший японский пример 1901, китайская цитата C02. [J01](sources/jp.md#j01) |
| 2026-12-01T07:15:42+00:00 · JQ02 | [日国 第二版, ひょう, 個別検索／見出し／完全一致](https://japanknowledge.com/psnl/search/nikkoku/) | 17件, заголовок 字音語素 — J02. |
| 2026-12-01T07:15:47+00:00 · JQ03 | [日国 第二版, じょう, 個別検索／見出し／完全一致](https://japanknowledge.com/psnl/search/nikkoku/) | 31件, заголовок 字音語素 — J03. |
| 2026-12-01T07:16:03+00:00 · J02 | [日国 第二版, ひょう〔字音語素〕, 表 № 1–6](https://japanknowledge.com/psnl/display/?lid=20020395a640O7q6rl0y) | 表情 только в № 2. [J02](sources/jp.md#j02) |
| 2026-12-01T07:16:05+00:00 · J03 | [日国 第二版, じょう〔字音語素〕, 情 № 1–5](https://japanknowledge.com/psnl/display/?lid=20020213a9dbQ07Oi379) | 表情 только в № 1. [J03](sources/jp.md#j03) |
| 2026-12-01T07:16:18+00:00 · C00b | [Hanyucidian, форма входа, повтор](https://www.hanyucidian.org/login) | После проверки ключа статического хоста приложение загрузилось, вход выполнен. |
| 2026-12-01T07:16:23+00:00 · C02 | [漢語大詞典（第一版+訂補）, 表情 biǎo qíng № 1–2](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E8%A1%A8%E6%83%85) | Подтверждена метка ресурса. Действие в старших контекстах и именное употребление. [C02](sources/zh.md#c02) |
| 2026-12-01T07:16:42+00:00 · C03 | [漢語大詞典（第一版+訂補）, 表 biǎo № 1–30](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E8%A1%A8) | Проверены все номера, 表情 в цитате № 13. Просмотрен омограф 錶. [C03](sources/zh.md#c03) |
| 2026-12-01T07:16:45+00:00 · C04 | [漢語大詞典（第一版+訂補）, 情 qíng № 1–16](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E6%83%85) | Проверены все номера. Точное 表情 отсутствует в тексте статьи. [C04](sources/zh.md#c04) |
| 2026-12-01T07:16:48+00:00 · C05 | [漢語大詞典（第一版+訂補）, 見³意 xiàn yì № 1–2](https://www.hanyucidian.org/dictionary/entry?dictionaryCode=hydcdcx&entryName=%E8%A6%8B%E6%84%8F) | Опора для глагольной параллели 白虎通. [C05](sources/zh.md#c05) |
| 2026-12-01T07:16:51+00:00 · C06 | [漢語大詞典（第一版+訂補）, попытка открыть точное 表意](https://www.hanyucidian.org/dictionary/default) | Переход вернул страницу приложения по умолчанию. Положительные контроли C02 и C05. Словарный результат о 表意 открыт. |
| 2026-12-01T07:17:47+00:00 · JQ04 | [日国 第二版, 表情, 個別検索／用例（本文）](https://japanknowledge.com/psnl/search/nikkoku/) | 149件. Выборочно проверены кандидаты на контекст мимики. Переходы J06, J07, J09, J10. |
| 2026-12-01T07:17:52+00:00 · JQ05 | [日国 第二版, 表意, 個別検索／見出し／完全一致](https://japanknowledge.com/psnl/search/nikkoku/) | 1件, J04. |
| 2026-12-01T07:17:57+00:00 · JQ06 | [日国 第二版, 叙情, 個別検索／見出し／完全一致](https://japanknowledge.com/psnl/search/nikkoku/) | 1件, J05. |
| 2026-12-01T07:18:03+00:00 · JQ07 | [日国 第二版, 表敬, 個別検索／見出し／完全一致](https://japanknowledge.com/psnl/search/nikkoku/) | 1件, J08. |
| 2026-12-01T07:18:18+00:00 · J04 | [日国 第二版, 表意 № 1](https://japanknowledge.com/psnl/display/?lid=20020395c90dhIN4stql) | Параллель переходному 表. [Локаторы](sources/jp.md#j04j13) |
| 2026-12-01T07:18:20+00:00 · J05 | [日国 第二版, 抒情・叙情](https://japanknowledge.com/psnl/display/?lid=20020227e839ApK6yr2S) | Параллель объектному 情. [Локаторы](sources/jp.md#j04j13) |
| 2026-12-01T07:18:22+00:00 · J06 | [日国 第二版, 芋虫眉毛](https://japanknowledge.com/psnl/display/?kw=%E8%A1%A8%E6%83%85&lid=20020051dbf8I84Zu0zG) | 『母』, 1930, прямо указано лицо. [Локаторы](sources/jp.md#j04j13) |
| 2026-12-01T07:18:24+00:00 · J07 | [日国 第二版, 一日送](https://japanknowledge.com/psnl/display/?kw=%E8%A1%A8%E6%83%85&lid=20020041418eIoGJZd21) | 『微温』, 1909, личное 表情. [Локаторы](sources/jp.md#j04j13) |
| 2026-12-01T07:18:34+00:00 · T01 | [ctext, 白虎通德論, 卷八, 姓名](https://ctext.org/bai-hu-tong/xing-ming/zh) | Полная страница закрыта проверкой соединения. Поисковый индекс подтвердил строку о поклоне. |
| 2026-12-01T07:18:34+00:00 · T02 | [ctext, справка о 白虎通](https://ctext.org/wiki.pl?if=en&remap=gb&res=845404) | Полная страница закрыта проверкой соединения. Индекс указывает Восточную Хань, Бань Гу и обсуждение 79 г. |
| 2026-12-01T07:18:34+00:00 · T03 | [ctext, 韓非子, 外儲說左上](https://ctext.org/hanfeizi/wai-chu-shuo-zuo-shang/zh) | Полная страница закрыта проверкой соединения. Цитата взята из C03. |
| 2026-12-01T07:18:34+00:00 · T04 | [ctext, 荀子, 正名](https://ctext.org/xunzi/zheng-ming/zh) | Полная страница закрыта проверкой соединения. Цитата взята из C04. |
| 2026-12-01T07:18:34+00:00 · T05 | [ctext, 金瓶梅, гл. 36](https://ctext.org/jinpingmei/ch36) | Полная страница закрыта проверкой соединения. Поисковый индекс подтвердил цитату о подарке. |
| 2026-12-01T07:19:10+00:00 · J08 | [日国 第二版, 表敬](https://japanknowledge.com/psnl/display/?lid=2002039649a3L3gGqFMI) | Параллель переходному 表 с объектом. [Локаторы](sources/jp.md#j04j13) |
| 2026-12-01T07:19:12+00:00 · J09 | [日国 第二版, 戯顔](https://japanknowledge.com/psnl/display/?kw=%E8%A1%A8%E6%83%85&lid=200200a1f12bx93OA5oH) | 『鶫の巣』, 1930, 表情 гнева. [Локаторы](sources/jp.md#j04j13) |
| 2026-12-01T07:19:14+00:00 · J10 | [日国 第二版, 開広・明広 № 2](https://japanknowledge.com/psnl/display/?kw=%E8%A1%A8%E6%83%85&lid=2002000e585ew6tGdtUH) | 『あの道この道』, 1928, выражение в словах и мимике. [Локаторы](sources/jp.md#j04j13) |
| 2026-12-01T07:22:53+00:00 · JQ08 | [日国 第二版, 表情, повтор 個別検索／用例（本文）](https://japanknowledge.com/psnl/search/nikkoku/) | 149件. База для дополнительного ограничения в JQ09. |
| 2026-12-01T07:22:57+00:00 · JQ09 | [日国 第二版, 表情 в 用例（本文） и 18 в 用例（出典情報）](https://japanknowledge.com/psnl/search/nikkoku/) | 55件. Условия применяются на уровне статьи и могут совпасть в разных примерах. Выборочно открыты J11–J13. Этот поиск не датирует слово XVIII или XIX веком. |
| 2026-12-01T07:23:12+00:00 · J11 | [日国 第二版, 詞藻](https://japanknowledge.com/psnl/display/?kw=%E8%A1%A8%E6%83%85%250918&lid=200201e4a9a2afXMwmpS) | 『大道無門』, 1926, параллель в описании слога. [Локаторы](sources/jp.md#j04j13) |
| 2026-12-01T07:23:14+00:00 · J12 | [日国 第二版, 芸術](https://japanknowledge.com/psnl/display/?kw=%E8%A1%A8%E6%83%85%250918&lid=200201542ac3I32Uwx6S) | 『吾輩は猫である』, 1905–1906, описание наигранной выразительности. [Локаторы](sources/jp.md#j04j13) |
| 2026-12-01T07:23:17+00:00 · J13 | [日国 第二版, 輝・耀 № 4](https://japanknowledge.com/psnl/display/?kw=%E8%A1%A8%E6%83%85%250918&lid=200200c20ca4RgtgG6QU) | 『破戒』, VII, 2, 1906, 表情 на лице. [Локаторы](sources/jp.md#j04j13) |

## Повторная японская сверка 7 декабря 2026

J05 (2026-12-07T06:59:39+00:00), J12 (2026-12-07T07:00:21+00:00) и J10 (2026-12-07T07:00:09+00:00) в групповом журнале фиксируют повторное открытие статьи 表情 и статей 表 и 情 при нужных чтениях. Короткие выдержки подтверждают конструкцию с 感情を и оба номера 字音語素. [Новые источники](../2026-12-07-jou-group-01/sources.md) · [Выдержки](../2026-12-07-jou-group-01/sources/jp.md)
