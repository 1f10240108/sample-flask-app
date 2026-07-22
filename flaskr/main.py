# flaskr/__init__.py で作成したFlaskアプリを読み込む
from flaskr import app
# HTMLファイルを読み込んで、ブラウザへ返すための関数
from flask import render_template

# どのURLにアクセスしたときに、直後の関数を実行するか指定する
# '/' はトップページを表す
@app.route('/')
def index():
    # flaskr/templates/index.html を読み込み、その内容をブラウザへ返す
    return render_template('index.html')