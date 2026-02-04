import MySQLdb
from flask import Flask, get_flashed_messages, request, url_for, render_template, redirect, session
import mysql.connector as mc
from werkzeug.security import generate_password_hash, check_password_hash
import os
from dotenv import load_dotenv


load_dotenv()

app=Flask(__name__)
app.secret_key = 'key.dev'
mysql = (app)

MYSQL_HOST= os.getenv('dbh')
MYSQL_USER= os.getenv('dbu')
MYSQL_PASSWORD= os.getenv('dbp')
MYSQL_DB= os.getenv('dbd')



app.config['MYSQL_HOST']= MYSQL_HOST
app.config['MYSQL_USER']= MYSQL_USER
app.config['MYSQL_PASSWORD']= MYSQL_PASSWORD
app.config['MYSQL_DB']= MYSQL_DB
app.config['MYSQL_DICTCURSOR'] = 'DictCursor'

def init_db():
    conn = mc.connect(
        host = MYSQL_HOST,
        user = MYSQL_USER,
        password = MYSQL_PASSWORD
    )
    cur = conn.cursor()
    cur.execute(f'CREATE DATABASE IF NOT EXISTS {MYSQL_DB}')
    cur.execute(f'USE {MYSQL_DB}')
    cur.execute('''CREATE TABLE IF NOT EXISTS users(
                id int unsigned primary key auto_increment,
                name varchar(80) not null,
                email varchar(100) not null,
                password varchar(255) not null)''')
    conn.commit()
    cur.close()
    conn.close()


@app.route('/')
def index():
    return render_template('home.html')


@app.route('/about')
def about():
    return render_template('about.html')

@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def register_submit():
    name = request.form.get('nombre')
    email = request.form.get('email')
    password = request.form.get('password')
    conn = mc.connect(
        host = MYSQL_HOST,
        user = MYSQL_USER,
        password = MYSQL_PASSWORD,
        database = MYSQL_DB
    )
    cur= conn.cursor()
    cur.execute('''INSERT INTO users (name, email, password) VALUES (%s, %s, %s)''', (name, email,password))
    conn.commit()
    cur.close()




@app.route('/login')
def login():
    return render_template('login.html')
    



if __name__ == '__main__':
    try:
        init_db()
    except Exception as e:
        print('No se ha iniciado init_db()',e)
    app.run(debug= True, host='0.0.0.0')
