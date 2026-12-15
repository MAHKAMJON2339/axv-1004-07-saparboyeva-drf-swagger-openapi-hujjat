# DRF OpenAPI/Swagger Hujjatlashtirish va Pytest Testlar — Saparboyeva Dilnura Maqsud qizi

> **Al-Xorazmiy Vorislari • 10-sinf (1004-guruh) Choraklik Loyiha**

- **Muallif (O'quvchi):** Saparboyeva Dilnura Maqsud qizi
- **Yo'nalish:** Advanced Python Back-end va Prompt Engineering (`axvhub.uz/10-sinf-python`)
- **Mavzu:** I-bob · DRF — APIni testlash va hujjatlashtirish (Swagger, Redoc)
- **Loyiha turi:** `DYNAMIC`

## Loyiha tavsifi
drf-spectacular (OpenAPI 3.0 Swagger & Redoc) hamda pytest/unittest asosida to'liq hujjatlashtirilgan va testlangan O'quv Markazi REST API.

## Fayllar tuzilmasi
- `.env.example`
- `.gitignore`
- `Dockerfile`
- `api/__init__.py`
- `api/models.py`
- `api/permissions.py`
- `api/serializers.py`
- `api/urls.py`
- `api/views.py`
- `config/__init__.py`
- `config/settings.py`
- `config/urls.py`
- `docker-compose.yml`
- `manage.py`
- `requirements.txt`
- `static/index.html`
- `tests/test_api.py`

## Ishga tushirish (Lokal)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Docker orqali ishga tushirish
```bash
docker compose up --build
```
