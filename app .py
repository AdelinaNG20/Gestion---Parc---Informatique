from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('parc.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS equipements
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  nom TEXT, type TEXT, etat TEXT)''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('parc.db')
    c = conn.cursor()
    c.execute('SELECT * FROM equipements')
    equipements = c.fetchall()
    conn.close()
    return render_template('index.html', equipements=equipements)

@app.route('/ajouter', methods=['POST'])
def ajouter():
    nom = request.form['nom']
    type_eq = request.form['type']
    etat = request.form['etat']
    conn = sqlite3.connect('parc.db')
    c = conn.cursor()
    c.execute('INSERT INTO equipements (nom, type, etat) VALUES (?,?,?)',
              (nom, type_eq, etat))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/supprimer/<int:id>')
def supprimer(id):
    conn = sqlite3.connect('parc.db')
    c = conn.cursor()
    c.execute('DELETE FROM equipements WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/modifier/<int:id>')
def modifier(id):
    conn = sqlite3.connect('parc.db')
    c = conn.cursor()
    c.execute('SELECT * FROM equipements WHERE id=?', (id,))
    eq = c.fetchone()
    conn.close()
    return render_template('modifier.html', eq=eq)

@app.route('/modifier/<int:id>', methods=['POST'])
def modifier_post(id):
    nom = request.form['nom']
    type_eq = request.form['type']
    etat = request.form['etat']
    conn = sqlite3.connect('parc.db')
    c = conn.cursor()
    c.execute('UPDATE equipements SET nom=?, type=?, etat=? WHERE id=?',
              (nom, type_eq, etat, id))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)