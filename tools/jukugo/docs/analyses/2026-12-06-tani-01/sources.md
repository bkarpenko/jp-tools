# Источники 単位（たんい）

Время Europe/Moscow. JapanKnowledge и JMdict открыты в Chromium через Playwright с временными обычными профилями (`launch_persistent_context`). Вход в JapanKnowledge через переменные среды.

| ID | Время | Издание и запрос | Результат | Материал |
|---|---|---|---|---|
| J0 | 2026-12-06T12:28:44+03:00 и 2026-12-06T12:29:09+03:00 | JapanKnowledge Personal, [страница участника](https://japanknowledge.com/psnl/) · [форма входа](https://auth.japanknowledge.com/auth/login/login/jk_personal/) | Подтверждён вход и проверены поля индивидуального поиска | — |
| S1 | 2026-12-06T12:29:10+03:00 | 日本国語大辞典 第二版, 単位, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | 1 заголовок, たん‐い［‥ヰ］【単位】 | — |
| J1 | 2026-12-06T12:29:13+03:00 | 日本国語大辞典 第二版, [たん‐い［‥ヰ］【単位】](https://japanknowledge.com/psnl/display/?lid=200202ac7979f5NNhSUR) | Пять значений, для композиции выбрано № 1 и прочитан пример 『舎密開宗』 | [выдержка](sources/jp-word.md) |
| S2 | 2026-12-06T12:29:18+03:00 | 日本国語大辞典 第二版, たん, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | Найдена статья たん〔字音語素〕 | — |
| J2 | 2026-12-06T12:29:21+03:00 | 日本国語大辞典 第二版, [たん〔字音語素〕](https://japanknowledge.com/psnl/display/?lid=200202ac4ca5tXk5rAXl) | 単（タン） № 1, прямой пример 単位. Проверены оба номера | [выдержка](sources/jp-morphemes.md) |
| S3 | 2026-12-06T12:29:26+03:00 | 日本国語大辞典 第二版, い, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | Найдена статья い〔字音語素〕 | — |
| J3 | 2026-12-06T12:29:28+03:00 | 日本国語大辞典 第二版, [い〔字音語素〕](https://japanknowledge.com/psnl/display/?lid=2002002d1f803iR24li8) | 位（イ） № 5, прямой пример 単位. Проверены пять номеров | [выдержка](sources/jp-morphemes.md) |
| S4 | 2026-12-06T12:30:24+03:00 | 日本国語大辞典 第二版, 単価, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | 1 заголовок | — |
| J4 | 2026-12-06T12:30:27+03:00 | 日本国語大辞典 第二版, [たん‐か【単価】](https://japanknowledge.com/psnl/display/?lid=200202acbf13lvqetf02) | Ненумерованное значение, параллель к 単 «один» | [выдержка](sources/jp-parallels.md) |
| S5 | 2026-12-06T12:30:32+03:00 | 日本国語大辞典 第二版, 単元, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | 1 заголовок | — |
| J5 | 2026-12-06T12:30:34+03:00 | 日本国語大辞典 第二版, [たん‐げん【単元】](https://japanknowledge.com/psnl/display/?lid=200202adab039t3b9PVN) | № 3, параллель с идеей цельности учебного блока | [выдержка](sources/jp-parallels.md) |
| S6 | 2026-12-06T12:30:38+03:00 | 日本国語大辞典 第二版, 本位, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | 1 заголовок | — |
| J6 | 2026-12-06T12:30:40+03:00 | 日本国語大辞典 第二版, [ほん‐い［‥ヰ］【本位】](https://japanknowledge.com/psnl/display/?lid=200203e48403axTawk3G) | № 4, параллель к 位 «основа, критерий» | [выдержка](sources/jp-parallels.md) |
| E1 | 2026-12-06T12:29:02+03:00 | EDRDG, [англоязычная XML-выгрузка JMdict](https://ftp.edrdg.org/pub/Nihongo/JMdict_e.gz) | Выгрузка `JMdict created: 2026-12-06`, сверены группы для целого слова и глосс | [глоссы](sources/jmdict.md) |
| B1 | 2026-12-06T12:29:13+03:00 | BCCWJ, `goshu.py 単位`, метод `41cc64d2beb7cf2e802327e807f6a5f9e6d62bde` | タンイ, 漢語 | [вывод](sources/bccwj.txt) |

Первоначальный запуск Chromium без настройки доверия к прокси вернул `ERR_CERT_AUTHORITY_INVALID`. Повтор в обычном временном профиле с ключами, сверенными по системному CA и именам хостов, открыл словари. Штатный выход подтверждён в 12:28:46, 12:29:33 и 12:30:45 (+03:00). [Страница после выхода](https://japanknowledge.com/personal/index.html)

## Уточнение к J1

- 2026-12-06T13:48:01+03:00 · CiNii, [『舍密開宗 外篇三巻』](https://ci.nii.ac.jp/ncid/BB06078078), отдельная запись, включающая цитируемый 外篇巻一. Выходные данные — 弘化4 [1847]. [Сопоставление с китайским свидетельством](../2026-12-06-danwei-01/origins.md)
