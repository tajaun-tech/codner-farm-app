from flask import Flask, render_template, url_for, redirect, request
import sqlite3


app = Flask(__name__)

# creates the connection to my database
def init_db():
    conn = sqlite3.connect('test.db')
    conn.row_factory = sqlite3.Row
    return conn

# creates the tables in database with the connection
def tables():
    conn = init_db()
    c = conn.cursor()

    c.execute("""   CREATE TABLE IF NOT EXISTS password(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      password TEXT NOT NULL)""")

    c.execute("""CREATE TABLE IF NOT EXISTS daddy(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       eggs INTEGER NOT NULL,
       flats TEXT NOT NULL,
       section TEXT NOT NULL,
       feeding TEXT NOT NULL,
       deaths TEXT NOT NULL, 
       date TEXT NOT NULL )""")
    
    c.execute("""CREATE TABLE IF NOT EXISTS aunty_camille(
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       eggs INTEGER NOT NULL,
       flats TEXT NOT NULL,
       section TEXT NOT NULL,
       feeding TEXT NOT NULL,
       deaths TEXT NOT NULL, 
       date TEXt NOT NULL )""")
    conn.commit()
    conn.close()
tables()


# route that renders my login page
@app.route('/')
def index():
    return render_template('index.html')


# route that renders my main page
@app.route('/main')
def main():
    return render_template('main.html')


# route that renders the form to input daddy egg collection
@app.route('/daddy')
def daddy():
    return render_template('d.html')


# route that renders aunty camille input form
@app.route('/aunty_camille')
def aunty_camille(): 
    return render_template('a.html')


# route that carries the form data from daddy form input and inserts it into the database
@app.route('/daddy_egg', methods=['POST'])
def daddy_egg():
    eggs = request.form['eggs']
    flats = request.form['flats']
    section = request.form['section']
    feeding = request.form['feeding']
    deaths = request.form['deaths']
    date = request.form['date']
    tables()

    eggs = int(eggs)
    conn = init_db()

    try:
            c = conn
            cur = c.cursor()

            cur.execute(""" INSERT INTO daddy(eggs, flats, section, feeding, deaths, date) values(?,?,?,?,?,?)""", (eggs, flats, section, feeding, deaths, date))
            c.commit()

    except sqlite3.IntegrityError:
        c.rollback()
        return "<h1>Something went wrong</h1>"

    finally:
        c.close()

    return redirect(url_for('main'))

            
         

@app.route('/aunty_egg', methods=['POST'])
def aunty_egg():
    eggs = request.form['eggs']
    flats = request.form['flats']
    section = request.form['section']
    feeding = request.form['feeding']
    deaths = request.form['deaths']
    date = request.form['date']
    tables()

    eggs = int(eggs)
    conn = init_db()

    try:
            c = conn
            cur = c.cursor()

            cur.execute(""" INSERT INTO aunty_camille(eggs, flats, section, feeding, deaths, date) values(?,?,?,?,?,?)""", (eggs, flats, section, feeding, deaths, date))
            c.commit()

    except sqlite3.IntegrityError:
        c.rollback()
        return "<h1>Something went wrong</h1>"

    finally:
        c.close()

    return redirect(url_for('main'))

@app.route('/password', methods=['POST'])
def password():
     password = request.form['password']

     conn = init_db()
     tables()
     cur = conn.cursor()
     cur.execute("""INSERT INTO password(password)
            values(?)""", (password,))

     return redirect(url_for('main'))

@app.route('/login', methods=['POST'])
def login():
     password = request.form['password']

     conn = init_db()
     tables()
     cur = conn.cursor()

     cur.execute("SELECT * FROM password  WHERE password=?", (password,))

     user = cur.fetchone()

     conn.close()

     if user is None:
          return "<h1>password wrong</h1>"
     else:
          return redirect(url_for('main'))


@app.route('/search_daddy', methods=['post'])
def search_daddy():
     search = request.form['daddy']

     conn = init_db()
     tables()
     cur = conn.cursor()

     cur.execute("SELECT * FROM daddy WHERE date=?", (search,))
     search = cur.fetchall()
     conn.close()

     message= "nothing found"
     return render_template('main.html', search=search, message=message)

@app.route('/search_aunty', methods=['post'])
def search_aunty():
     data = request.form['aunty']

     conn = init_db()
     tables()
     cur = conn.cursor()

     cur.execute("SELECT * FROM aunty_camille WHERE date=?", (data,))

     data = cur.fetchall()
     conn.close()
     message= "nothing found"
     
     return render_template('main.html', data=data, message=message)

def password():
     Password = 'co$ner'
     conn = init_db()
     tables()
     cur = conn.cursor()
     cur.execute("""
     INSERT INTO password (Password) values(?)""",(Password,))
     conn.commit()
     conn.close()
password()
            
if __name__ == '__main__':
    app.run(debug=True)



