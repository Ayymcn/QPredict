QPredict
QPredict is a simple Flask web application for supermarket queue prediction. It uses a MySQL database and project data to help generate queue-related results through a web interface.

How to run the app
If you want to use this project on your own computer, follow the steps below.

1. Clone the project
First, download the project from GitHub and move into the project folder.

bash
git clone https://github.com/Ayymcn/QPredict
cd QPredict (be careful on the highercase "P")
2. Install the required packages
Install the Python packages needed for the app.

bash
pip install -r requirements.txt
If there is no requirements.txt file, install the main packages manually.

bash
pip install flask mysql-connector-python pandas scikit-learn requests
3. Create the database
Before running the app, make sure MySQL is installed and running on your computer. Then run the SQL setup file.

bash
mysql -u root -p < create_database.sql
This will create the qpredict database and insert the store data needed by the application.

4. Start the app
Once the database is ready, run the Flask application.

bash
python app.py
If your main Python file has a different name, replace app.py with the correct filename.

5. Open it in your browser
After the server starts, open your browser and go to:

bash
http://127.0.0.1:5000
You should then be able to use the QPredict web application locally on your machine.

Notes
The database should be created first, otherwise the app may not run properly.

Make sure your MySQL connection settings match the ones used in the project.

If needed, you can also run the SQL file through MySQL Workbench instead of the terminal.