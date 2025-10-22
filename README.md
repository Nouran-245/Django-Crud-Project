# Django-Crud-Project
Full Stack website using Django 
👇

# 🧠 BrainGame

A Django CRUD Application built as part of the General Assembly Career Bridging Program
--- 

## 📖 About the Project

BrainGame is an interactive web application that challenges players with level-based questions and dynamically tracks their scores as they play.

The project demonstrates full CRUD (Create, Read, Update, Delete) functionality using Django and PostgreSQL, allowing players to manage game levels, questions, and scores through a clean and simple interface.

Developed during the General Assembly Software Engineering Career Bridging Program, it showcases practical backend development skills with Python, Django ORM, and SQL integration.
---

## ⚙️ Features

🎮 Level-based quiz game — players answer questions and watch their scores roll as they progress.

1. 🧩 Full CRUD functionality for managing questions and difficulty levels.

2. 💾 Database powered by PostgreSQL using pgAdmin for management.

3. 🌐 Frontend built with HTML and CSS for a simple, responsive UI.

4. ⚙️ Backend powered by Python and Django, following the MVC pattern.

--- 

## 🛠️ Tech Stack

**Backend**: Python, Django

**Frontend**: HTML, CSS

**Database**: PostgreSQL (managed via pgAdmin)

---
## 🧠 ERD Structure
```
        +---------------------+
        |      User           |
        |---------------------|
        | id (PK)             |
        | username            |
        | email               |
        | password            |
        +----------+----------+
                   |
                   | 1-to-many
                   |
        +----------v----------+
        |       Score         |
        |---------------------|
        | id (PK)             |
        | user_id (FK)        |
        | level_id (FK)       |
        | points              |
        | date_played         |
        +----------+----------+
                   |
                   | many-to-one
                   |
        +----------v----------+
        |       Level         |
        |---------------------|
        | id (PK)             |
        | name                |
        | difficulty          |
        | description         |
        +---------------------+
```
## 💡 Relationships

- A User can play many Levels (through Scores).

- A Level can be played by many Users (through Scores).

- The Score table acts as the bridge for the many-to-many relationship between User and Level, while also storing each user’s score for that level.

---
## Version Control: Git & GitHub

---

## 🚀 Installation & Setup

Follow these steps to run BrainGame locally:

1. **Fork** this repository to your GitHub account.  
2. **Clone** your forked repository to your local machine by write this in your **Terminal**:
  ```bash
    git clone git@github.com:<YOUR_USERNAME>/Capstone_Project.git
  ```
3. Navigate to the project directory:
  ```bash
    cd Django-crud-Project
  ```

4. Initialize a new virtual environment and install Django:
  ```bash
    pipenv install django
  ```

5. Activate the virtual environment
  ```bash
    pipenv shell
  ```
6. Start a new Django project inside your current directory:
  ```bash
    django-admin startproject <project_name> .
  ```
7. Connected to the Database and create one
  ```bash
    pip install psycopg2-binary
    ctreatedb <database_name>
  ```

8. Apply migrations to set up the database:
  ```bash
    python manage.py makemigrations
    python manage.py migrate
  ```

9. Run the development server:
  ```bash
    python manage.py runserver
  ```

10. Open your browser and go to:
  ```bash
    http://127.0.0.1:8000/
  ```
11. ✅ To deactivate the virtual environment when you're done working:
  ```bash
    exit
  ```

🎉 Now the project should be running locally!

---

🧩 Future Work

Add multiple quiz categories or topics.

Integrate user authentication and progress tracking.

Add timers or challenge modes for gameplay variety.

Improve UI using Bootstrap or JavaScript animations.

Deploy the app to a live server (e.g., Render, Railway, or Heroku).

🗂️ Database & CRUD Overview

BrainGame uses Django ORM with PostgreSQL, managing game data through models and views:

Create: Add new levels and questions.

Read: Display available questions by difficulty.

Update: Edit or adjust questions and answers.

Delete: Remove unwanted questions or levels.

## 👩‍💻 Author

### Nouran F. Abo-Jwaied
Software Engineer | Full-Stack Web Developer
📍 Jordan
📧 nouranabojwayed@gmail.com

