# Redis-like Server

Простой Redis-подобный сервер на Python с поддержкой основных команд.

## Поддерживаемые команды

- `GET key` - получить значение ключа
- `SET key value [EX seconds]` - установить значение ключа
- `TTL key` - получить оставшееся время жизни ключа
- `EXPIRE key seconds` - установить TTL для ключа

## Запуск

### Локальный запуск

```bash
python -m src.server