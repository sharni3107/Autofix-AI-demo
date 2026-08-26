# AutoFix Demo API

A deliberately broken API repository for the AutoFix AI hackathon prototype.

## Intentional incident

`User.username` was removed from `app/models/user.py`, but
`app/routes/users.py` still references `User.username`.

This produces an `AttributeError` when `POST /api/users` is called.

## Run

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:

http://127.0.0.1:8000/docs

## Run tests

```bash
pytest
```

The test is expected to fail until AutoFix generates and applies a fix.

## Intended Git history

The repository is designed to be committed in two stages:

1. `feat: add username to user model`
2. `refactor: remove username field`

The second commit intentionally leaves the route broken so AutoFix can correlate
the stack trace, source code, and recent Git change.
