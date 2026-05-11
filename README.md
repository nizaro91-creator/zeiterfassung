# ⏱ Zeiterfassung – Timetracker

Ein webbasiertes Zeiterfassungstool, entwickelt mit Python und Flask.  
Mitarbeiter können ihre Arbeitszeiten erfassen. Der Admin hat eine vollständige Übersicht über alle Einträge.

---

## 📸 Screenshots

> *(Screenshots hier einfügen)*

| Login | Dashboard | Admin-Bereich |
|-------|-----------|---------------|
| ![Login](screenshots/login.png) | ![Dashboard](screenshots/dashboard.png) | ![Admin](screenshots/admin.png) |

| Chronik |
|---------|
| ![Chronik](screenshots/chronik.png) |

---

## ✅ Funktionen

- 🔐 Login / Logout mit verschlüsselten Passwörtern
- 👤 Benutzerverwaltung (Admin kann Benutzer anlegen und löschen)
- ▶ Start / ■ Stopp Zeiterfassung mit Tätigkeitsbeschreibung
- ✏ Einträge bearbeiten und 🗑 löschen
- 📊 Chronik für den Admin – gefiltert nach Tag / Woche / Monat / Jahr
- 🎨 Sauberes, responsives Design mit CSS

---

## 🛠 Technologien

| Technologie | Verwendung |
|-------------|------------|
| Python 3 | Backend-Logik |
| Flask | Web-Framework |
| SQLite | Datenbank |
| SQLAlchemy | ORM – Datenbankzugriff |
| Flask-Login | Session & Login-Verwaltung |
| Werkzeug | Passwort-Hashing |
| HTML + CSS | Frontend / Benutzeroberfläche |

---

## 🚀 Installation und Ausführung

### 1. Repository klonen

```bash
git clone https://github.com/nizaro91-creator/zeiterfassung.git
cd zeiterfassung
```

### 2. Virtuelle Umgebung erstellen und aktivieren

```bash
python -m venv venv
```

**Windows:**
```bash
venv\Scripts\activate
```

**Mac / Linux:**
```bash
source venv/bin/activate
```

### 3. Abhängigkeiten installieren

```bash
pip install flask flask-sqlalchemy flask-login
```

### 4. Datenbank erstellen

```bash
python
```

```python
from app import app
from extensions import db
from models import User, Zeiteintrag
with app.app_context():
    db.create_all()
exit()
```

### 5. Admin-Benutzer anlegen

```bash
python
```

```python
from app import app
from extensions import db
from models import User
from werkzeug.security import generate_password_hash
with app.app_context():
    admin = User(username='admin', password=generate_password_hash('admin123'), rolle='admin')
    db.session.add(admin)
    db.session.commit()
exit()
```

### 6. Anwendung starten

```bash
python app.py
```

### 7. Im Browser öffnen

```
http://127.0.0.1:5000
```

---

## 🔑 Standard-Login

| Benutzername | Passwort | Rolle |
|--------------|----------|-------|
| admin | admin123 | Admin |

> ⚠️ Passwort nach dem ersten Login ändern!

---

## 📁 Projektstruktur

```
zeiterfassung/
│
├── app.py                  ← Startpunkt der Anwendung
├── extensions.py           ← Datenbank & Login-Manager
├── models.py               ← Datenbankmodelle (User, Zeiteintrag)
├── auth.py                 ← Login / Logout
├── admin.py                ← Admin-Bereich & Chronik
├── tracking.py             ← Start / Stopp / Bearbeiten / Löschen
│
├── templates/
│   ├── index.html          ← Dashboard
│   ├── login.html          ← Login-Seite
│   ├── admin.html          ← Admin-Übersicht
│   ├── chronik.html        ← Chronik aller Mitarbeiter
│   ├── bearbeiten.html     ← Eintrag bearbeiten
│   └── neuer_user.html     ← Neuen Benutzer anlegen
│
├── static/
│   └── css/
│       └── style.css       ← Stylesheet
│
├── instance/
│   └── zeiterfassung.db    ← SQLite-Datenbank (wird automatisch erstellt)
│
└── .gitignore
```

---

## 👤 Autor

**Nizar**  
Lernfeld VT3 – Praxislabor  
GFN – Designing Education, Connecting People

---

## 📄 Lizenz

Dieses Projekt wurde im Rahmen einer schulischen Ausbildung erstellt.
