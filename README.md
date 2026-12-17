# unlimitgen-mcp-starter
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-unlimitgen-unlimitgen-mcp-starter-980acd3a/badge.svg)](https://www.tensorblock.co/mcp/servers/github-unlimitgen-unlimitgen-mcp-starter-980acd3a)


Стартер и офлайн-валидатор конфигураций удалённого MCP-сервера [UnlimitGen](https://unlimitgen.com) для Claude Code, Codex, Cursor, VS Code, Gemini CLI и n8n.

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

- **Claude Code:** [инструкция на сайте](https://unlimitgen.com/connect/claude-code)
- **Codex:** [инструкция на сайте](https://unlimitgen.com/connect/codex)
- **Cursor:** [инструкция на сайте](https://unlimitgen.com/connect/cursor)
- **VS Code:** [инструкция на сайте](https://unlimitgen.com/connect/vscode)
- **Gemini CLI:** [инструкция на сайте](https://unlimitgen.com/connect/gemini)
- **n8n:** [инструкция на сайте](https://unlimitgen.com/connect/n8n)

## Документация и ссылки

- [Подключение по MCP](https://unlimitgen.com/docs/mcp)
- [Все инструкции подключения клиентов](https://unlimitgen.com/connect)
- [Документация HTTP API](https://unlimitgen.com/docs/api)
- [Спецификация OpenAPI 3.1](https://unlimitgen.com/openapi.json)
- [Тарифы UnlimitGen](https://unlimitgen.com/pricing)
- [Гайд: контент-план и автоматизация через MCP](https://unlimitgen.com/blog/kontent-plan-i-avtomatizaciya-smm-cherez-mcp)
- Поддержка: [@Unlimitgen_bot](https://t.me/Unlimitgen_bot) ([unlimitgen.com/support](https://unlimitgen.com/support))

## Лицензия

[MIT](./LICENSE) — Copyright (c) 2026 UnlimitGen.
