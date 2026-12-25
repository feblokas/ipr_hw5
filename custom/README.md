
# PastVu MCP

MCP-сервер для поиска исторических фотографий в архиве
[PastVu](https://pastvu.com/).

Позволяет искать старые фотографии по названию места или адресу,
просматривать сами изображения, узнавать их происхождение и читать
комментарии пользователей архива.

Может быть полезен историкам, любителям краеведения и просто людям,
которые хотят узнать, как раньше выглядел их город :3

Для поиска координат используется Photon (OpenStreetMap).

## Запуск

Python 3.10+

```bash
python -m venv .venv
source .venv/bin/activate
pip install fastmcp requests
python server.py
```

Сервер доступен по адресу `http://localhost:7000/mcp`.

Также сервер задеплоен публично: `https://mcp.feblokas.me/mcp`.

Пример подключения к Codex:

```bash
codex mcp add pastvu --url http://localhost:7000/mcp
```

Или без локального запуска:

```bash
codex mcp add pastvu --url https://mcp.feblokas.me/mcp
```

## Пример использования

TBA (когда подключу к чату джбд)
