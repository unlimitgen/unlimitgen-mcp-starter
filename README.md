# unlimitgen-mcp-starter
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-unlimitgen-unlimitgen-mcp-starter-980acd3a/badge.svg)](https://www.tensorblock.co/mcp/servers/github-unlimitgen-unlimitgen-mcp-starter-980acd3a)


## Проверка без ключа

Проверьте конфигурацию MCP и список поддерживаемых клиентов.

```sh
python3 -B verify_unlimitgen_mcp.py --dry-run
```

![Фрагмент результата локальной проверки](offline-preview.png)

[Перейти к инструкции](https://unlimitgen.com/connect/claude-code?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=quickstart)

## От настроек Cursor до первого ответа

1. Выведите образец командой `python3 -B verify_unlimitgen_mcp.py --client cursor --format config`. Скопируйте только запись `unlimitgen` в раздел `mcpServers` своего файла. Сохраните остальные серверы.
2. Запустите `python3 -B check_cursor.py ~/.cursor/mcp.json`. Проверка сверит адрес и шаблон заголовка без отправки данных. Если видите `Template matches`, передайте ключ через переменную окружения `UNLIMITGEN_API_KEY` процессу Cursor и перезапустите клиент.
3. Попросите клиента «Вызови только инструмент usage сервера unlimitgen и покажи доступные лимиты». Проверьте выбранный инструмент перед подтверждением. При ошибке 401 проверьте доступность переменной в процессе клиента. Не вставляйте ключ в чат.
4. Для первой генерации попросите «Через models найди доступную текстовую модель. Покажи её название и дождись подтверждения». После проверки лимита попросите один вызов `create_request` с типом `chat` и текстом «Придумай заголовок заметки о Киото». Генерация расходует лимит. Если ответ ещё не готов, проверьте `request_status` по тому же requestId без повторной генерации.

Локальная проверка подтверждает совпадение с шаблоном. Доступ к серверу подтверждает ответ на `usage`.

Стартер и офлайн-валидатор конфигураций удалённого MCP-сервера [UnlimitGen](https://unlimitgen.com?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide) для Claude Code, Codex, Cursor, VS Code, Gemini CLI и n8n.

> **English summary:** Zero-dependency Python 3.10+ generator and offline verifier for UnlimitGen Remote MCP Server (`https://api.unlimitgen.com/mcp`, Streamable HTTP, Bearer `ug_` key) covering Claude Code, Codex, Cursor, VS Code, Gemini CLI, and n8n without ever writing real secrets to config files.

## Параметры MCP-сервера UnlimitGen

| Параметр | Значение |
| --- | --- |
| Название подключения | `unlimitgen` |
| Транспорт | Streamable HTTP (`JSON-RPC 2.0`) |
| URL | `https://api.unlimitgen.com/mcp` |
| Авторизация | `Authorization: Bearer <API-ключ UnlimitGen>` (префикс `ug_`) |
| Переменная окружения | `UNLIMITGEN_API_KEY` |

Создать ключ можно в кабинете `https://studio.unlimitgen.com/client/keys`. Ключ показывается один раз; отозвать его можно там же.

## Инструменты MCP

| Инструмент | Аргументы | Назначение |
| --- | --- | --- |
| `models` | `{}` | Получить доступные модели аккаунта |
| `usage` | `{}` | Прочитать счётчики запросов и остаток часовых квот |
| `create_request` | `requestId`, `kind`, `model` и входные данные | Запустить генерацию (`kind`: `chat`, `image`, `speech`, `transcription`, `video`) |
| `request_status` | `requestId` | Получить состояние и результат ранее созданной задачи |

## Быстрый старт и офлайн-проверка

```bash
python3 -B verify_unlimitgen_mcp.py --dry-run
```

Скрипт не делает сетевых вызовов (`"network_calls": 0`), генерирует и проверяет конфигурации для всех 6 клиентов, убеждается, что ни один реальный `ug_`-ключ не записан в шаблоны, и валидирует примеры JSON-RPC 2.0 для `initialize`, `tools/list`, `models`, `usage`, `create_request` и `request_status`.

Получить конфиг только для одного клиента (например, Cursor или VS Code):

```bash
python3 -B verify_unlimitgen_mcp.py --client cursor --format config
python3 -B verify_unlimitgen_mcp.py --client vscode --format config
```

## Поддерживаемые клиенты

- **Claude Code:** [инструкция на сайте](https://unlimitgen.com/connect/claude-code?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- **Codex:** [инструкция на сайте](https://unlimitgen.com/connect/codex?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- **Cursor:** [инструкция на сайте](https://unlimitgen.com/connect/cursor?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- **VS Code:** [инструкция на сайте](https://unlimitgen.com/connect/vscode?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- **Gemini CLI:** [инструкция на сайте](https://unlimitgen.com/connect/gemini?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- **n8n:** [инструкция на сайте](https://unlimitgen.com/connect/n8n?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)

## Документация и ссылки

- [Подключение по MCP](https://unlimitgen.com/docs/mcp?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- [Все инструкции подключения клиентов](https://unlimitgen.com/connect?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- [Документация HTTP API](https://unlimitgen.com/docs/api?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- [Спецификация OpenAPI 3.1](https://unlimitgen.com/openapi.json?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- [Тарифы UnlimitGen](https://unlimitgen.com/pricing?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- [Гайд: контент-план и автоматизация через MCP](https://unlimitgen.com/blog/kontent-plan-i-avtomatizaciya-smm-cherez-mcp?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide)
- Поддержка: [@Unlimitgen_bot](https://t.me/Unlimitgen_bot) ([unlimitgen.com/support](https://unlimitgen.com/support?utm_source=github&utm_medium=readme&utm_campaign=unlimitgen-mcp-starter&utm_content=guide))

## Лицензия

[MIT](./LICENSE) — Copyright (c) 2026 UnlimitGen.
