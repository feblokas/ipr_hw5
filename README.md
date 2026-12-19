# Отчет по ДЗ 5

Я нарешал на **10 (десять.)**

## 4. Готовый инструмент на localhost

- `initialize`:

Команда. Предложил версию 2025-11-25
```
curl -X POST http://localhost:8000/mcp -d '{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-11-25",
    "capabilities": {
      "roots": {
        "listChanged": true
      },
      "sampling": {},
      "elicitation": {
        "form": {},
        "url": {}
      },
      "tasks": {
        "requests": {
          "elicitation": {
            "create": {}
          },
          "sampling": {
            "createMessage": {}
          }
        }
      }
    },
    "clientInfo": {
      "name": "ExampleClient",
      "title": "Example Client Display Name",
      "version": "1.0.0",
      "description": "An example MCP client application",
      "icons": [
        {
          "src": "https://example.com/icon.png",
          "mimeType": "image/png",
          "sizes": ["48x48"]
        }
      ],
      "websiteUrl": "https://example.com"
    }
  }
}' -H "Content-Type: application/json" | jq .
```

Ответ
```
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "capabilities": {
      "prompts": {
        "listChanged": false
      },
      "resources": {
        "listChanged": false,x
        "subscribe": false
      },
      "tools": {
        "listChanged": false
      }
    },
    "protocolVersion": "2025-11-25",
    "serverInfo": {
      "name": "Клубное расписание",
      "version": "0.1.0"
    }
  }
}
```
`Какую версию вернул сервер?` Удивительно!!!!! сервер вернул версию 2025-11-25!!!
- `notifications/initialized`:

Команда
```
curl -X POST http://127.0.0.1:8000/mcp -H "Content-Type: application/json" -d '{
  "jsonrpc": "2.0",
  "method": "notifications/initialized"
}' --include
```
Ответ
```
HTTP/1.1 202 Accepted
date: Sat, 19 Dec 2026 21:28:10 GMT
server: uvicorn
content-type: application/json
content-length: 0
```

✅️✅️✅️✅️✅️✅️✅️✅️✅️
- `tools/list`:

Команда
```
curl -X POST http://127.0.0.1:8000/mcp -H "Content-Type: application/json" -d '{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list",
  "params": {
    "cursor": "optional-cursor-value"
  }
}' | jq .
```

Ответ
```
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "tools": [
      {
        "description": "Проверить связь с сервером",
        "inputSchema": {
          "properties": {},
          "type": "object",
          "title": "pingArguments"
        },
        "name": "ping",
        "outputSchema": {
          "properties": {
            "result": {
              "title": "Result",
              "type": "string"
            }
          },
          "required": [
            "result"
          ],
          "type": "object",
          "title": "pingOutput"
        }
      }
    ]
  }
}
```
- `tools/call`:

Команда
```
curl -X POST http://127.0.0.1:8000/mcp -H "Content-Type: application/json" -d '{       
  "jsonrpc": "2.0",
  "id": 2,                             
  "method": "tools/call",
  "params": {
    "name": "ping",
    "arguments": {}
  }
}' | jq .
```

Ответ
```
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "content": [
      {
        "text": "pong",
        "type": "text"
      }
    ],
    "isError": false,
    "structuredContent": {
      "result": "pong"
    }
  }
}
```
- На что я посмотрел в `inputSchema`, чтобы выбрать аргументы:

Посмотрел inputSchema.properties. пустое. грустно.

## 6. Поиск аудитории на localhost

- Вывод тестов:
```
[feblokas@febarch starter]$ .venv/bin/python -m unittest discover -s tests -v
test_all_clubs (test_lookup.LookupTests.test_all_clubs) ... ok
test_lookup_is_case_sensitive (test_lookup.LookupTests.test_lookup_is_case_sensitive) ... ok
test_unknown_club (test_lookup.LookupTests.test_unknown_club) ... ok
test_ping (test_ping.PingTests.test_ping) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

амням.победа ✅️✅️✅️✅️
- Список инструментов после регистрации поиска:
```
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "tools": [
      {
        "description": "Проверить связь с сервером",
        "inputSchema": {
          "properties": {},
          "type": "object",
          "title": "pingArguments"
        },
        "name": "ping",
        "outputSchema": {
          "properties": {
            "result": {
              "title": "Result",
              "type": "string"
            }
          },
          "required": [
            "result"
          ],
          "type": "object",
          "title": "pingOutput"
        }
      },
      {
        "description": "",
        "inputSchema": {
          "properties": {
            "club_id": {
              "title": "Club Id",
              "type": "string"
            }
          },
          "required": [
            "club_id"
          ],
          "type": "object",
          "title": "lookup_club_roomArguments"
        },
        "name": "lookup_club_room",
        "outputSchema": {
          "properties": {
            "result": {
              "title": "Result",
              "type": "string"
            }
          },
          "required": [
            "result"
          ],
          "type": "object",
          "title": "lookup_club_roomOutput"
        }
      }
    ]
  }
}
```
- Мои вызовы для `orbit` и `ORBIT` и оба результата:

Маленковое orbit
```
curl -X POST http://127.0.0.1:8000/mcp -H "Content-Type: application/json" -d '{       
  "jsonrpc": "2.0",
  "id": 2,                             
  "method": "tools/call",
  "params": {
    "name": "lookup_club_room",
    "arguments": {"club_id": "orbit"}
  }
}' | jq .
```

Ответ (нашли)
```
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "content": [
      {
        "text": "Б-204",
        "type": "text"
      }
    ],
    "isError": false,
    "structuredContent": {
      "result": "Б-204"
    }
  }
}
```

Большовое orbit
```
curl -X POST http://127.0.0.1:8000/mcp -H "Content-Type: application/json" -d '{       
  "jsonrpc": "2.0",
  "id": 2,                             
  "method": "tools/call",
  "params": {
    "name": "lookup_club_room",
    "arguments": {"club_id": "ORBIT"}
  }
}' | jq .
```

Ответ (не нашли)
```
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "content": [
      {
        "text": "Клуб не найден",
        "type": "text"
      }
    ],
    "isError": false,
    "structuredContent": {
      "result": "Клуб не найден"
    }
  }
}
```
## 8. Контейнер на ВМ

- Мои команды сборки и запуска:

Сборка
```
docker build -t mcp-server .
```
Запуск
```
docker run -d --name mcp-server -p 127.0.0.1:8000:8000 mcp-server
```

- Вывод одного сеанса на ВМ: `docker ps`, список инструментов и вызов поиска с результатом:
```
root@ubuntu-1gb-hel1-1:~/starter# docker ps
CONTAINER ID   IMAGE        COMMAND                  CREATED          STATUS          PORTS                      NAMES
5735dddb5241   mcp-server   "python server.py --…"   57 seconds ago   Up 57 seconds   127.0.0.1:8000->8000/tcp   mcp-server

root@ubuntu-1gb-hel1-1:~/starter# curl -X POST http://localhost:8000/mcp -d '{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-11-25",
    "capabilities": {
      "roots": {
        "listChanged": true
      },
      "sampling": {},
      "elicitation": {
        "form": {},
        "url": {}
      },
      "tasks": {
        "requests": {
          "elicitation": {
            "create": {}
          },
          "sampling": {
            "createMessage": {}
          }
        }
      }
    },
    "clientInfo": {
      "name": "ExampleClient",
      "title": "Example Client Display Name",
      "version": "1.0.0",
      "description": "An example MCP client application",
      "icons": [
        {
          "src": "https://example.com/icon.png",
          "mimeType": "image/png",
          "sizes": ["48x48"]
        }
      ],
      "websiteUrl": "https://example.com"
    }
  }
}' -H "Content-Type: application/json" | jq .
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed
100   1143 100    275 100    868  21718  68551                              0
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "capabilities": {
      "prompts": {
        "listChanged": false
      },
      "resources": {
        "listChanged": false,
        "subscribe": false
      },
      "tools": {
        "listChanged": false
      }
    },
    "protocolVersion": "2025-11-25",
    "serverInfo": {
      "name": "Клубное расписание",
      "version": "0.1.0"
    }
  }
}

root@ubuntu-1gb-hel1-1:~/starter# curl -X POST http://127.0.0.1:8000/mcp -H "Content-Type: application/json" -d '{
  "jsonrpc": "2.0",
  "method": "notifications/initialized"
}' --include
HTTP/1.1 202 Accepted
date: Sat, 19 Dec 2026 22:13:31 GMT
server: uvicorn
content-type: application/json
content-length: 0

root@ubuntu-1gb-hel1-1:~/starter# curl -X POST http://127.0.0.1:8000/mcp -H "Content-Type: application/json" -d '{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list",
  "params": {
    "cursor": "optional-cursor-value"
  }
}' | jq .
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed
100    794 100    678 100    116 150.4k  26351                              0
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "tools": [
      {
        "description": "Проверить связь с сервером",
        "inputSchema": {
          "properties": {},
          "type": "object",
          "title": "pingArguments"
        },
        "name": "ping",
        "outputSchema": {
          "properties": {
            "result": {
              "title": "Result",
              "type": "string"
            }
          },
          "required": [
            "result"
          ],
          "type": "object",
          "title": "pingOutput"
        }
      },
      {
        "description": "",
        "inputSchema": {
          "properties": {
            "club_id": {
              "title": "Club Id",
              "type": "string"
            }
          },
          "required": [
            "club_id"
          ],
          "type": "object",
          "title": "lookup_club_roomArguments"
        },
        "name": "lookup_club_room",
        "outputSchema": {
          "properties": {
            "result": {
              "title": "Result",
              "type": "string"
            }
          },
          "required": [
            "result"
          ],
          "type": "object",
          "title": "lookup_club_roomOutput"
        }
      }
    ]
  }
}

root@ubuntu-1gb-hel1-1:~/starter# curl -X POST http://127.0.0.1:8000/mcp -H "Content-Type: application/json" -d '{       
  "jsonrpc": "2.0",
  "id": 2,                             
  "method": "tools/call",
  "params": {
    "name": "lookup_club_room",
    "arguments": {"club_id": "orbit"}
  }
}' | jq .
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed
100    319 100    135 100    184  18442  25136                              0
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "content": [
      {
        "text": "Б-204",
        "type": "text"
      }
    ],
    "isError": false,
    "structuredContent": {
      "result": "Б-204"
    }
  }
}

root@ubuntu-1gb-hel1-1:~/starter# curl -X POST http://127.0.0.1:8000/mcp -H "Content-Type: application/json" -d '{       
  "jsonrpc": "2.0",
  "id": 2,                             
  "method": "tools/call",
  "params": {
    "name": "lookup_club_room",
    "arguments": {"club_id": "ORBIT"}
  }
}' | jq .
  % Total    % Received % Xferd  Average Speed  Time    Time    Time   Current
                                 Dload  Upload  Total   Spent   Left   Speed
100    359 100    175 100    184  20673  21736                              0
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "content": [
      {
        "text": "Клуб не найден",
        "type": "text"
      }
    ],
    "isError": false,
    "structuredContent": {
      "result": "Клуб не найден"
    }
  }
}
```

## 10. Вопрос ассистенту

- Название клиента и способ подключения к серверу на ВМ (без секретов):
  Клиентик Codex CLI.

  Способ подключения: SSH туннель, как и было посоветовано :)
  ```
  ssh -N -L 127.0.0.1:18000:127.0.0.1:8000 root@5.222.118.49
  ```

  Дальше делал вот такое вот:
  ```
  [feblokas@febarch hw5]$ codex mcp add clubs --url http://127.0.0.1:18000/mcp
  Added global MCP server 'clubs'.
  MCP server may or may not require login. Run `codex mcp login clubs` to login.
  ```

- Запись диалога или скриншоты: вопрос, имя вызванного инструмента, аргументы, результат, итоговый ответ:
![Диалог с Codex](screen.png)
оперативка подорожала не зря, ура!



<p align="center">
  <b>С новым годом!!!!!!!!!!!! спасибо за курс он правда оч крутой!! хотелось бы ещё (видимо надо идти на РС)</b>
</p>

<p align="center">
  <img src="am1.png" width="23%">
  <img src="am3.png" width="53%">
  <img src="am7.png" width="23%">
</p>

<p align="center">
  <img src="am4.png" width="80%">
</p>

<p align="center">
  <img src="am2.png" width="15%">
  <img src="am5.png" width="15%">
  <img src="am6.png" width="15%">
</p>