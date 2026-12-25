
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

Также сервер задеплоен публично: `https://omnom.feblokas.me/mcp`.

## Пример использования

Вот так я подключил свой MCP к моему любимому чату джбд:
<p align="center">
  <img src="setup.png" width="48%">
  <img src="added.png" width="48%">
</p>

[Демонстрация работы](https://disk.yandex.ru/i/b8kK9w-TDItJIA)

там моделька несколько минут thinking, это можно пропустить :)

## Амнямчики. мяу.
<table>
  <tr>
    <td align="center"><img src="am1.png" width="150"></td>
    <td align="center"><img src="am2.png" width="150"></td>
    <td align="center"><img src="am3.png" width="150"></td>
  </tr>
  <tr>
    <td align="center">кусь ням в коробки</td>
    <td align="center">новогодний. ёлка.</td>
    <td align="center">амням исторический. <br> мой mcp юзает наверна)
    </td>
  </tr>
</table>