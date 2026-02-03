### clone, install and run Django app
1. Clone the project
 - git clone <your-repo-url>
 - cd your-project
 - 
 - 
 - - Generate a requirements.txt
 - - - source venv/bin/activate
 - - - pip freeze > requirements.txt
 - can delete old virtual environment
 - - - deactivate
 - 
 - 
2. Create a new virtual environment (on the new PC)
 - python -m venv venv
 - source venv/bin/activate # Linux and Mac
 - venv\Scripts\activate # Windows
3. Install dependencies (MOST IMPORTANT)
 - pip install -r requirements.txt
4. Run Django
 - pip install django # if not installed Django
 - python manage.py migrate
 - python manage.py runserver
 - can port change here: venv/lib/python3.12/site-packages/django/core/management/commands/runserver.py as default_port
<!-- need to be add this line into pc -->

- sudo apt install python3.12-venv

# vertual environment
- Dependency Isolation
- Version Control
- Reproducibility
- 

### Create vertual environment
- python -m venv venv
### activate the vertual environment
- windows: venv\Scripts\activate
- Linux/macOS: source venv/bin/activate
### install Django inside project folder
- pip install django
### Create start the Django Project
- django-admin startproject config .
### Run your project
- python manage.py runserver
### inside the project directory, use the startapp command to add apps
- python manage.py startapp myapp

### confgure after create app
- config/settings.py => INSTALLED_APPS need to be add
- newapp => urls.py need to crate a app into new app
- newapp => templates need to be crate a directory into new app
- need to be add new app urls to roots config/urls.py into urlpatterns
- example:
    - from django.urls import path, include
    - urlpatterns => path('sampleapp/', include('sampleapp.urls')),

