# Профили авторов и подбора голоса для Arena.ai Agent Mode

Эта папка хранит **человекочитаемые и агент-читаемые карточки авторов** для прямой работы в чате Arena.ai (по регламенту [`../ARENA_VIDEO_EDITORIAL_WORKFLOW.md`](../ARENA_VIDEO_EDITORIAL_WORKFLOW.md)).

## Важное ограничение (читай обязательно!)

- **Arena `voice_id` (например, `voice-17`) — НЕПЕРЕНОСИМЫЙ идентификатор сессии.** Вызывать старый `voice_id` в новом чате невозможно; новый чат всегда начинает с вызова `add_voice`.
- Карточка автора **не** подключается к коду Telegram-бота и **не** заменяет `tools/voxcpm2/recipes/` (там лежат локальные Windows/PowerShell-рецепты для VoxCPM2).
- Если нужен **абсолютно один и тот же тембр** в десятках роликов подряд — это задача локального **VoxCPM2** (`reference-only` WAV 5–12 с, 16 kHz mono, вне Git; перед использованием любого стороннего TTS-вывода как референса отдельно проверь лицензию провайдера).

## Что хранит карточка `<author>.arena.json`

1. `canonical_ru_name` / `rejected_ru_aliases` — единственно верное русское имя (сверено с `core/person_names.py`).
2. `official_ru_books` — опубликованные русские издания автора для сверки богословских формулировок.
3. `arena_add_voice` — параметры `add_voice` (`language: "ru"`, `gender`, `use_case`) и готовый **эталонный текст прослушивания ~35–45 слов** с фонетическими/смысловыми ловушками этого автора.
4. `session_voice_history` — только историческая память: какой `voice_id` когда сработал, а какой был **отклонён** и почему (чтобы не наступать на те же грабли).
5. `glossary` — проверенные формулы автора, пары «ошибка → правильно» и библейские ориентиры.
6. `stress_checks` — слова и имена с подтверждёнными ударениями (`bible.by/synu/`, `gramota.ru`).
7. `mix_profile` — проверенный профиль сведения Dub Studio v4.5 (`EN=0.18`, без sidechain, `-16.0 LUFS / -1.5 dBTP / LRA 9.0`, `-c:v copy`).
8. `delivery_presets` — различие между `drive_review_pack` (`MP4 + RU MP3 + RU SRT`) и `downloads_mp4_only`.

## Существующие файлы

- [`rc_sproul.arena.json`](rc_sproul.arena.json) — **Р. Ч. Спроул** (`R. C. Sproul`), на базе кейса [`../SPROUL_4EDWKAMBlFI_CASE.md`](../SPROUL_4EDWKAMBlFI_CASE.md).
- [`_template.arena.json`](_template.arena.json) — чистый шаблон для новых авторов (Джон Пайпер, Джон МакАртур, Пол Вошер и др.).
