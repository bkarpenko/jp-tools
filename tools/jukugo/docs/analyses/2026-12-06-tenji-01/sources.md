# Источники 展示（てんじ）

Время Europe/Moscow. JapanKnowledge и JMdict открыты в Chromium через Playwright с временными обычными профилями (`launch_persistent_context`). Вход в JapanKnowledge через переменные среды. Штатный выход подтверждён страницей JapanKnowledge Personal.

| ID | Время | Издание и запрос | Результат | Материал |
|---|---|---|---|---|
| J0 | 2026-12-06T11:05:58+03:00 | JapanKnowledge Personal, [страница участника](https://japanknowledge.com/psnl/) · [страница входа](https://auth.japanknowledge.com/auth/login/login/jk_personal/) | Вход подтверждён индивидуальным поиском | — |
| S1 | 2026-12-06T11:05:58+03:00 | 日本国語大辞典 第二版, 展示, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | 1 результат · てん‐じ【展示】 | — |
| J1 | 2026-12-06T11:05:58+03:00 | 日本国語大辞典 第二版, [てん‐じ【展示】](https://japanknowledge.com/psnl/display/?lid=200202eded2a4S7kND3G) | Единственное толкование и обе датированные цитаты | [выдержка](sources/jp-word.md) |
| E1 | 2026-12-06T11:06:47+03:00 | EDRDG, [англоязычная XML-выгрузка JMdict](https://ftp.edrdg.org/pub/Nihongo/JMdict_e.gz) | `JMdict created: 2026-12-06`, проверены статьи и отдельные группы | [глоссы](sources/jmdict.md) |
| S2 | 2026-12-06T11:07:41+03:00 | 日本国語大辞典 第二版, てん, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | найдена нужная статья 字音語素 · てん〔字音語素〕 | — |
| J2 | 2026-12-06T11:07:41+03:00 | 日本国語大辞典 第二版, [てん〔字音語素〕](https://japanknowledge.com/psnl/display/?lid=200202eb112b21B7P3iw) | 展（テン）, все номера; 展示 под № 1 в группе 展観、展示、展覧 | [выдержка](sources/jp-ten.md) |
| S3 | 2026-12-06T11:08:18+03:00 | 日本国語大辞典 第二版, じ, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | найдена нужная статья 字音語素 · じ〔字音語素〕 | — |
| J3 | 2026-12-06T11:08:18+03:00 | 日本国語大辞典 第二版, [じ〔字音語素〕](https://japanknowledge.com/psnl/display/?lid=200201d2d7c87OAusXdl) | 示（ジ）, единственная группа значений без номера; есть 展示 | [выдержка](sources/jp-ji.md) |
| S4 | 2026-12-06T11:09:07+03:00 | 日本国語大辞典 第二版, 展覧, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | 1 результат · てん‐らん【展覧】 | — |
| J4 | 2026-12-06T11:09:07+03:00 | 日本国語大辞典 第二版, [てん‐らん【展覧】](https://japanknowledge.com/psnl/display/?lid=200202f292e16WWWK688) | Выдержка из 展覧: расстановка или разворачивание | [выдержка](sources/jp-tenran.md) |
| S5 | 2026-12-06T11:09:17+03:00 | 日本国語大辞典 第二版, 掲示, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | 1 результат · けい‐じ【掲示】 | — |
| J5 | 2026-12-06T11:09:17+03:00 | 日本国語大辞典 第二版, [けい‐じ【掲示】](https://japanknowledge.com/psnl/display/?lid=20020153a026u2btQ64s) | 掲示 № 2, выдержка о вывешивании для публики или адресатов | [выдержка](sources/jp-keiji.md) |
| S6 | 2026-12-06T11:09:27+03:00 | 日本国語大辞典 第二版, 示す, 見出し / 完全一致, [индивидуальный поиск](https://japanknowledge.com/psnl/search/nikkoku/) | 1 результат · しめ・す【示】 | — |
| J6 | 2026-12-06T11:09:27+03:00 | 日本国語大辞典 第二版, [しめ・す【示】](https://japanknowledge.com/psnl/display/?lid=200201f6f467n8Mofdbp) | しめす № 1, толкование и фрагмент примера о показе памятной вещи | [выдержка](sources/jp-shimesu.md) |
| B1 | 2026-12-06T11:11:58+03:00 | BCCWJ, `goshu.py 展示`, `e9a3e8bfd554e91e2c8068eddcda986200a7595a` | テンジ, 漢語 | [вывод](sources/bccwj.txt) |

При первом наборе `じ` к запросу дописалось прежнее `てん`. Выдача `てんじ` отброшена, `じ` повторён после очистки поля. При повторном входе JapanKnowledge вернул `JKAPI_A0301` из-за оставшейся предыдущей сессии. Штатная очистка этой сессии восстановила доступ. [Страница очистки сессии](https://auth.japanknowledge.com/auth/login/force_logout/jk_personal/)
