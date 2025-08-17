# Тестовое задание (сервис авторизации)

Добро пожаловать в репозиторий сервиса авторизации. Меня зовут Петров Николай я проживаю в Новосибирске, Заельцовский район! Этот проект является тестовым заданием. Здесь вы найдете описание проекта, инструкции по запуску и развертыванию, а также другую полезную информацию.

## Основные функции
- **Регистрация и аутентификация:** В сервисе можно зарегистрироваться и пройти аутентификацию.
- **Получение токенов:** Получение refresh и access токена, также реализована система замены access токена через refresh
- **Получение информации пользователя:** Получение информации текущего пользователя (id и email)

## Технологии

- **Python - 3.12**
- **PostgreSQL - 13.3**
- **Docker - 4.19**

## Установка и запуск

```bash
# Установка репозитория
git clone git@github.com:NikolayPetrow23/testing-auth.git
```

### Для запуска сервиса понадобится файл .env . Я использовал такие данные для работы сервиса:
#### DB_HOST=localhost
#### DB_PORT=5432
#### DB_NAME=postgres
#### DB_USER=postgres
#### DB_PASS=postgres

#### JWT_SECRET_KEY= (Используйте команду для получения уникального ключа секретного кода для подписи: openssl rand -hex 32)
#### JWT_REFRESH_SECRET_KEY= (Используйте команду для получения уникального ключа секретного кода для подписи: openssl rand -hex 32)
#### ALGORITHM=HS256

```bash
# Поднятие сервиса через docker-compose в фоновом режиме
docker compose up -d
```

## API

### Регистрация

##### Endpoint

```
POST  /api/register
```

#### Запрос
```
{
    "email": "user@mail.com",
    "password": "testuser123"
}
```

#### Ответ
```
{
    "detail": "Пользователь успешно создан!",
    "user_id": 1
}

```

### Аутентификация

##### Endpoint

```
POST  /api/login
```

#### Запрос
```
{
    "email": "user@mail.com",
    "password": "testuser123"
}
```

#### Ответ
```
{
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwiZXhwIjoxNzU1NDgzOTQzfQ.INjotPN0-URI8jUwJ72SQ1vAa-AMjg_Hn0TMz8BBlUY",
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwiZXhwIjoxNzU1NDgzMjIzfQ.gkvDF0AKgxjN_B_vhCbMpSUXEBvFgwZ4OP99-PlFa_U",
    "token_type": "bearer"
}

```

### Получение нового токена по refresh токену

##### Endpoint

```
POST  /api/refresh
```

#### Запрос
```
{
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIyIiwiZXhwIjoxNzU1NDgzMjIzfQ.gkvDF0AKgxjN_B_vhCbMpSUXEBvFgwZ4OP99-PlFa_U"
}
```

#### Ответ
```
{
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOjIsImV4cCI6MTc1NTQ4NDA0Nn0.bBf9buQAmcQRcOepwcnVMS82gxv7Ab3as_VUNsV6paw",
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOjIsImV4cCI6MTc1NTQ4MzMyNn0.itP-YLsILB2IOYyjbeHjHl0S_kGLY-qjWpIPc_KI9b8",
    "token_type": "bearer"
}

```

### Получение информации о текущем пользователе

##### Endpoint

```
GET  /api/me
```

#### Ответ
```
{
    "id": 1,
    "email": "user@mail.com"
}

```




## Автор
[Николай Петров](https://github.com/NikolayPetrow23)
