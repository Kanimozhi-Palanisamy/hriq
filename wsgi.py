# HRIQ — Employee Management ML App 🧠

A full-stack Flask app with 4 ML-powered modules for HR analytics.

## Features
| Module | Algorithm | Purpose |
|--------|-----------|---------|
| Attrition Risk | Logistic Regression + Random Forest | Predict employee attrition probability |
| Performance | Gradient Boosting Regressor | Predict performance score |
| Salary Predictor | Linear Regression | Predict fair salary + auto-increment roadmap |
| Anomaly Detection | Isolation Forest + Z-score | Detect HR pattern anomalies |

## Project Structure
```
hriq/
├── app.py              # Flask app + all routes
├── wsgi.py             # Production entry point
├── requirements.txt    # Python dependencies
├── Procfile            # Heroku deploy
├── render.yaml         # Render deploy
├── models/
│   ├── database.py     # SQLAlchemy models + seed data
│   └── ml_models.py    # All ML prediction functions
└── templates/
    ├── base.html       # Shared layout + sidebar
    ├── dashboard.html
    ├── employees.html
    ├── attrition.html
    ├── performance.html
    ├── salary.html
    └── anomaly.html
```

## Run Locally

```bash
# 1. Install Python 3.11+
# 2. Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py

# 5. Open browser at:
#    http://localhost:5000
```

## Deploy to Render (Free) 🚀

1. Push this folder to a **GitHub repository**
2. Go to [render.com](https://render.com) → **New Web Service**
3. Connect your GitHub repo
4. Render auto-detects `render.yaml` — click **Deploy**
5. Your app is live at `https://hriq-xxxx.onrender.com` 🎉

## Deploy to Heroku 🚀

```bash
# Install Heroku CLI, then:
heroku create hriq-app
git push heroku main
heroku open
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/employees` | List all employees |
| POST | `/api/employees` | Add new employee |
| PUT | `/api/employees/<id>` | Update employee |
| DELETE | `/api/employees/<id>` | Delete employee |
| POST | `/api/predict/attrition` | Predict attrition risk |
| POST | `/api/predict/performance` | Predict performance score |
| POST | `/api/predict/salary` | Predict salary + roadmap |
| GET | `/api/predict/anomaly` | Detect all anomalies |
| GET | `/api/stats` | Dashboard stats |

## Sample API Call

```bash
curl -X POST http://localhost:5000/api/predict/attrition \
  -H "Content-Type: application/json" \
  -d '{"age":28,"experience":2,"salary":6,"satisfaction":2,"overtime":1,"department":"Sales","num_companies":4}'
```

Response:
```json
{
  "score": 74,
  "level": "High",
  "factors": ["Low job satisfaction", "Working overtime regularly", "Short company tenure"]
}
```
