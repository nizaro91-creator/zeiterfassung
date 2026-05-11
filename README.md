# ⏱ Zeiterfassung – Timetracker

Ein webbasiertes Zeiterfassungstool, entwickelt mit Python und Flask.  
Mitarbeiter können ihre Arbeitszeiten erfassen. Der Admin hat eine vollständige Übersicht über alle Einträge.

---

💡 Projektidee – Hintergrund und Entstehung

Die Ausgangssituation:
Die Firma Sportless GmbH aus Abentheuer stand vor einem Problem: Seit der Pandemie arbeiten viele Mitarbeiter im Homeoffice.
Die Chefetage hatte keine Möglichkeit mehr, die Arbeitszeiten ihrer Mitarbeiter nachzuvollziehen und zu kontrollieren.
Es fehlte ein einfaches, digitales Werkzeug zur Zeiterfassung.
Die Idee:
Dieses Projekt wurde als Aufgabe während der Umschulung im Rahmen des Lernfelds VT3 – Praxislabor entwickelt.
Der Auftrag kam von der fiktiven Firma Sportless GmbH und sollte die realen Herausforderungen eines
Softwareentwicklungsprojekts simulieren – von der Anforderungsanalyse bis zur fertigen Anwendung.
Die Umsetzung:
Das Tool wurde in 5 Tagen mit Python und Flask entwickelt.
Jeder Mitarbeiter kann sich anmelden, seine Arbeitszeit per Knopfdruck starten und stoppen, und seine Tätigkeiten beschreiben.
Der Admin sieht alle Einträge gefiltert nach Tag, Woche, Monat und Jahr – und kann Benutzer verwalten.
Das Ergebnis:
Ein funktionsfähiges Zeiterfassungstool, das das Problem der Sportless GmbH löst – einfach,
sicher und direkt im Browser nutzbar, ohne zusätzliche Software.

---

## 📸 Screenshots

> *(Screenshots)*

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
🔧 Probleme und Lösungen

Problem 1: Circular Import
Das Problem:
app.py hat von models.py importiert, und models.py hat gleichzeitig von app.py importiert.
Python konnte diese geschlossene Schleife nicht auflösen.
Die Lösung:
Eine separate Datei extensions.py wurde erstellt, die db und login_manager enthält.
Alle anderen Dateien importieren von dort – ohne sich gegenseitig zu blockieren.

Problem 2: Flask-Login ohne user_loader
Das Problem:
Flask-Login wusste nicht, wie es den aktuellen Benutzer aus der Datenbank laden soll.
Das führte zu einem Fehler beim Laden jeder Seite.
Die Lösung:
In app.py wurde die Funktion load_user mit dem Decorator @login_manager.user_loader hinzugefügt,
die den Benutzer anhand seiner ID aus der Datenbank lädt.

Problem 3: Flask-Pakete nicht in der virtuellen Umgebung
Das Problem:
Obwohl (venv) aktiv war, waren Flask und die anderen Pakete nicht
installiert – sie wurden zuvor global installiert, nicht in der virtuellen Umgebung.
Die Lösung:
Die Pakete wurden direkt in der aktiven virtuellen Umgebung neu installiert
mit pip install flask flask-sqlalchemy flask-login.

Problem 4: Blueprint nach Registrierung erweitert
Das Problem:
Eine neue Route wurde versehentlich in app.py statt in admin.py
hinzugefügt, nachdem der Blueprint bereits registriert war. Flask erlaubt das nicht.
Die Lösung:
Alle neuen Routen eines Blueprints müssen in der zugehörigen
Datei stehen – vor der Registrierung in app.py.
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
