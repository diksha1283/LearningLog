📚 Learning Log Management System

A web-based Learning Log Management System developed using Python and Django. It helps users organize their learning activities, manage topics, maintain learning entries, and track their learning journey.

🚀 Project Overview

Learning Log is a Django-based web application designed to make learning more organized and manageable. Users can create topics, add learning entries, and maintain their learning records in one place.

✨ Features

- Topic Management: Create and manage different learning topics.
- Learning Entries: Add and maintain detailed learning notes.
- User Management: Uses Django's user authentication system.
- User Profiles: Manage personal profiles with profile picture support.
- Database Management: Stores application data using SQLite.
- User-Friendly Interface: Colorful and attractive interface.

🛠️ Technologies Used

Technology| Purpose
Python| Backend programming
Django| Web framework
HTML| Web page structure
CSS| Styling and design
SQLite| Database
VS Code| Development environment
Git & GitHub| Version control

📂 Project Structure

LearningLog/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── journal/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── manage.py
└── README.md

⚙️ Installation and Setup

Follow these steps to run the project locally.

1. Clone the repository

git clone https://github.com/diksha1283/LearningLog.git

2. Navigate to the project folder

cd LearningLog

3. Create a virtual environment

python -m venv venv

4. Activate the virtual environment (Windows)

venv\Scripts\activate

5. Install dependencies

python -m pip install Django==5.2.18 Pillow

6. Apply database migrations

python manage.py migrate

7. Start the development server

python manage.py runserver

8. Open the application

Visit:

http://127.0.0.1:8000/

🎯 Project Objective

The main objective of this project is to develop practical skills in Python, Django, database management, and web development while creating a useful application for organizing personal learning activities.

🔮 Future Improvements

- Add learning progress tracking.
- Add search and filtering options.
- Add dashboard analytics.
- Add learning reminders.
- Deploy the application online.

👩‍💻 Developer

Diksha Misal

B.Tech – Computer Engineering

GitHub: https://github.com/diksha1283

---

⭐ If you find this project interesting, feel free to explore the repository!s