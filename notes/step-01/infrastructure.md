# Інфраструктура (PostgreSQL, Redis, MinIO)

## 1. Виконані команди

```powershell
cp .env.example .env
docker compose up -d --wait
docker compose ps

# Створення схеми в PostgreSQL
docker compose exec postgres psql -U platform -d integration_platform -c "CREATE SCHEMA IF NOT EXISTS ingestion;"

# Перезапуск контейнерів без видалення вольюмів
docker compose down
docker compose up -d --wait

# Перевірки після перезапуску
docker compose ps
docker compose exec postgres psql -U platform -d integration_platform -c "\dn"
docker compose exec minio ls /data
```

## 2. Статус сервісів після перезапуску
```
NAME                                   IMAGE                                      COMMAND                  SERVICE    CREATED          STATUS                    PORTS
integration_platform_2026-minio-1      pgsty/minio:RELEASE.2026-08-04T00-00-00Z   "/usr/bin/docker-ent…"   minio      32 seconds ago   Up 31 seconds (healthy)   0.0.0.0:9000-9001->9000-9001/tcp, [::]:9000-9001->9000-9001/tcp
integration_platform_2026-postgres-1   pgvector/pgvector:pg17                     "docker-entrypoint.s…"   postgres   32 seconds ago   Up 31 seconds (healthy)   0.0.0.0:5432->5432/tcp, [::]:5432->5432/tcp
integration_platform_2026-redis-1      redis:7.4-alpine                           "docker-entrypoint.s…"   redis      32 seconds ago   Up 31 seconds (healthy)   0.0.0.0:6379->6379/tcp, [::]:6379->6379/tcp
```

## 3. Схема в PostgreSQL
```
List of schemas
   Name    |       Owner
-----------+-------------------
 ingestion | platform
 public    | pg_database_owner
(2 rows)
```

## 4. Список бакетів
```
originals
```
## 5. Що зробила б команда docker compose down -v?
* Прапорець -v видаляє разом із контейнерами усі підключені volumes і наступний запуск почався б із порожніх сховищ.
* env нема тому що там зберігаються чутливі дані: паролі, ключі і т.д.
