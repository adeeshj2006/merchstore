# Instructions
* Install miniconda installer (https://repo.anaconda.com/miniconda/Miniconda3-latest-Windows-x86_64.exe) and run the file
* Download the code as a zip file and unzip.
* Open command prompt / powershell in the folder
* Run the following commands
    * python -m venv venv
    * venv\Scripts\activate
    * pip install -r requirements.txt
    * python manage.py migrate
    * python manage.py runserver
* Now in the browser, go to http://127.0.0.1:8000/
