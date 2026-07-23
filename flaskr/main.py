# flaskr/__init__.py で作成したFlaskアプリを読み込む
from flaskr import app
# HTMLファイルを読み込んで、ブラウザへ返すための関数
from flask import render_template, redirect, request, url_for

import sqlite3
DATABASE = 'database.db'

# どのURLにアクセスしたときに、直後の関数を実行するか指定する
# '/' はトップページを表す
@app.route('/')
def index():
    con = sqlite3.connect(DATABASE)
    db_books = con.execute('SELECT * FROM books').fetchall()
    con.close()

    '''
    books = [
        {'title': '赤本',
         'price': 1200,
         'arrival_day': '2020年7月12日'},
        {'title': '青本',
         'price': 1300,
         'arrival_day': '2021年7月15日'},
    ]
    '''

    books = []
    for row in db_books:
        books.append({
    'title': row[0],
    'price': row[1],
    'arrival_day': row[2]
    })
    # flaskr/templates/index.html を読み込み、その内容をブラウザへ返す
    return render_template(
        'index.html',
        books=books
        )

@app.route('/form')
def form():
    return render_template(
        'form.html'
    )

@app.route('/register', methods=['POST'])
def register():
    title = request.form['title']
    price = request.form['price']
    arrival_day = request.form['arrival_day']

    con = sqlite3.connect(DATABASE)
    con.execute('INSERT INTO books VALUES(?,?,?)',
    [title, price, arrival_day])

    con.commit()
    con.close()
    return redirect(url_for('index'))