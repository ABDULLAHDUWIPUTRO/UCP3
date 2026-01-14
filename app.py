import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "songs.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    judul VARCHAR(100) NOT NULL,
                    rilis VARCHAR(100) NOT NULL
                );''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = connectdb()
    songs = conn.execute("SELECT * FROM songs").fetchall()
    conn.close()
    return render_template('index.html', songs=songs)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        judul = request.form['judul']
        rilis = request.form['rilis']
        conn = connectdb()
        conn.execute("INSERT INTO songs (judul, rilis) VALUES (?, ?)", (judul, rilis))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')



@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    songs = conn.execute("SELECT * FROM songs WHERE id = ?", (id,)).fetchone()
    if not songs:
        return "lagu tidak ditemukan", 404
    
    if request.method == 'POST':
        judul = request.form['judul lagu']
        rilis = request.form['rilis']
        conn.execute("UPDATE songs SET judul = ?, rilis = ? WHERE id = ?", (judul, rilis, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('edit.html', songs=songs)


@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute("DELETE FROM songs WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=6002, debug=True)

#commit lagi 