# ✅ Django To-Do App

A clean, premium to-do application built with **Django templates** — no
JavaScript framework, just server-rendered pages, a tidy stylesheet, and a
database that scales from SQLite to PostgreSQL.

![Django](https://img.shields.io/badge/Django-5.x-0C4B33?logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

> 📸 **Screenshot:** add a screenshot of the task list here
> (`docs/screenshot.png`) once you run the app.

## ✨ Features

- Add tasks with title, description, **priority** (Low / Medium / High),
  **category** and **due date**
- Mark tasks complete / pending with one click
- Edit and delete tasks (with a confirmation page)
- **Search** across title, description and category
- **Filters:** All · Pending · Completed · High priority
- Dashboard stats (total / pending / completed / high) with a progress bar
- Overdue tasks are highlighted automatically
- Clear all completed tasks in one click
- Friendly empty states for "no tasks" and "nothing matches"
- Fully responsive — works nicely on mobile and desktop
- Environment-based settings (`SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`)
- SQLite by default, **PostgreSQL** via `DATABASE_URL`
- Static files served in production with WhiteNoise, ready for Gunicorn

## 🛠 Tech Stack

| Layer    | Technology                          |
|----------|-------------------------------------|
| Backend  | Python, Django 5 (templates)        |
| Frontend | HTML, CSS (`static/css/style.css`)  |
| Database | SQLite (default) / PostgreSQL       |
| Serving  | Gunicorn + WhiteNoise               |

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/GautamNarayanYadav/django-todo-app.git
cd django-todo-app
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment (optional)

Copy `.env.example` to `.env` and adjust the values, or export them:

```bash
export DJANGO_SECRET_KEY="your-long-random-secret"
export DJANGO_DEBUG=True
# Optional PostgreSQL:
# export DATABASE_URL=postgres://user:password@localhost:5432/todo_db
```

### 5. Run migrations

```bash
python manage.py migrate
```

### 6. Start the development server

```bash
python manage.py runserver
```

Open <http://127.0.0.1:8000/> in your browser. 🎉

### Optional: admin panel

```bash
python manage.py createsuperuser
```

Then visit <http://127.0.0.1:8000/admin/> to manage tasks.

## 🧪 Running Tests

```bash
python manage.py test
```

## 📁 Project Structure

```
django-todo-app/
├── config/                  # Project settings, URLs, WSGI/ASGI
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── tasks/                   # The to-do app
│   ├── models.py            # Task model
│   ├── views.py             # List / create / update / toggle / delete
│   ├── forms.py             # TaskForm
│   ├── urls.py
│   ├── admin.py
│   ├── tests.py
│   ├── templates/tasks/
│   │   ├── base.html
│   │   ├── task_list.html
│   │   ├── task_form.html
│   │   └── task_confirm_delete.html
│   └── static/css/
│       └── style.css
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## 👨‍💻 Author

**Gautam Yadav** — Python / Django Developer

- Portfolio: <https://gautamyadav-portfolio.netlify.app/>
- GitHub: <https://github.com/GautamNarayanYadav>
- LinkedIn: <https://in.linkedin.com/in/gautam-yadav-a142681b8>

## 📄 License

This project is licensed under the [MIT License](LICENSE).
