Запуск тестов

```shell
make run_tests
```

----
Запуск сервера:
```shell
make run_server
```

## Примеры запросов

```shell
$ curl -X POST \ -H "Content-Type: application/json" -d '{"account": "horns&hoofs", "login": "h&f", "method": "online_score", "token": "55cc9ce545bcd144300fe9efc28e65d415b923ebb6be1e19d2750a2c03e80dd209a27954dca045e5bb12418e7d89b6d718a9e35af34e14e1d5bcd5a08f21fc95", "arguments": {"phone": "79175002040", "email": "stupnikov@otus.ru", "first_name": "Стансилав", "last_name": "Ступников", "birthday": "01.01.1990", "gender": 1}}' http://127.0.0.1:8080/method/
```

Для админа токены протухают каждый час, так что для успешного запуска необходимо обновить свой токен.
```shell
$ curl -X POST  -H "Content-Type: application/json" -d '{"account": "horns&hoofs", "login": "admin", "method": "clients_interests", "token": "68fbae24d40e6d98542c872fb1561be66aea354413f0aeb67231cc40dd38ff3736c07e88cc57865d67d8fb3fd9846582054d35a0272b0277a4870db28dec28da", "arguments": {"client_ids": [1,2,3,4], "date": "20.07.2017"}}' http://127.0.0.1:8080/method/
```
