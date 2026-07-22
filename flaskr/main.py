# flaskr/__init__.py で作成したFlaskアプリを読み込む
from flaskr import app
# HTMLファイルを読み込んで、ブラウザへ返すための関数
from flask import render_template

# どのURLにアクセスしたときに、直後の関数を実行するか指定する
# '/' はトップページを表す
@app.route('/')
def index():

    books = [{
        'title': 'はらぺこあおむし',
        'price': 1200,
        'arrival_day': '2020年7月12日'},
            {
        'title': 'ぐりとぐら',
        'price': 990,
        'arrival_day': '2020年7月13日'},
        ]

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