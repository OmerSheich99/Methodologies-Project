# הזמנת חדרי לימוד בספרייה

פרויקט בקורס מתודולוגיות פיתוח. צוות: שי חדד, עומר שייך.

## הרצה

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac / Linux:
source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

האתר נפתח בכתובת http://127.0.0.1:5000

## בדיקות

```bash
ruff check .
python -m pytest --cov=.
```

## מסמכים

- [החלטות](docs/decisions.md)
- [שימוש ב-AI](docs/ai-usage.md)
