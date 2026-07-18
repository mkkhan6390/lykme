# LykMe AI Service

FastAPI microservice for facial analysis. It validates an uploaded image,
detects a single face, evaluates quality, and returns a normalized InsightFace
embedding for the Django backend to store and match.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main.main:app --reload
```

## Endpoints

- `GET /api/v1/health`
- `POST /api/v1/images/validate`
- `POST /api/v1/faces/process`

The face service is intentionally stateless. It does not know about users,
profiles, authentication, storage, payments, or matching rules.
