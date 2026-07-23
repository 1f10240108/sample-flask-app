# Flask入門 ― あかどら書店

## このアプリについて

「あかどら書店」は、Flaskの基本を学ぶための小さなWebアプリです。

ブラウザから本の情報を登録し、トップページに一覧表示できます。

- トップページで本の一覧を表示する
- 入力フォームから「入荷日・タイトル・金額」を登録する
- 登録した内容をSQLiteデータベースに保存する
- HTMLにJinja2でデータを埋め込む
- CSSで文字の色などを変更する

このアプリを読むことで、Pythonの処理がどのようにHTMLやデータベースとつながるのかを学べます。

## 使用している技術

| 技術 | このアプリでの役割 |
| --- | --- |
| Python | アプリの処理を書く |
| Flask | URLとPythonの処理を結び付ける |
| Jinja2 | PythonのデータをHTMLに埋め込む |
| SQLite | 登録された本の情報を保存する |
| HTML | ページの内容や構造を作る |
| CSS | 文字の色や見た目を整える |

Jinja2はFlaskをインストールすると一緒にインストールされます。

## ディレクトリ構成

```text
sample-flask-app/
├── README.md
├── database.db
└── flaskr/
    ├── __init__.py
    ├── db.py
    ├── main.py
    ├── static/
    │   └── style.css
    └── templates/
        ├── form.html
        └── index.html
```

各ファイルの役割は次のとおりです。

| ファイル | 役割 |
| --- | --- |
| `flaskr/__init__.py` | Flaskアプリを作成し、必要なファイルを読み込む |
| `flaskr/main.py` | URLごとに実行する処理を書く |
| `flaskr/db.py` | 本を保存するテーブルを作る |
| `flaskr/templates/index.html` | 本の一覧を表示する |
| `flaskr/templates/form.html` | 本の情報を入力するフォームを表示する |
| `flaskr/static/style.css` | ページの見た目を整える |
| `database.db` | 登録された本の情報を保存するSQLiteファイル |

## セットアップ方法（WSL2 Ubuntu）

### 1. リポジトリを取得する

```bash
git clone <リポジトリのURL>
cd sample-flask-app
```

`<リポジトリのURL>` は、GitHubなどでコピーしたURLに置き換えてください。

すでにプロジェクトを取得している場合、この手順は不要です。

### 2. 仮想環境を作成する

```bash
python3 -m venv .venv
```

仮想環境とは、このプロジェクト専用のPython実行環境です。ほかのプロジェクトとパッケージのバージョンが混ざるのを防げます。

### 3. 仮想環境を有効にする

```bash
source .venv/bin/activate
```

有効になると、ターミナルの先頭に `(.venv)` と表示されます。

仮想環境を終了するときは、次のコマンドを実行します。

```bash
deactivate
```

### 4. Flaskをインストールする

```bash
pip install Flask
```

### 5. 必要に応じてVS Codeを開く

```bash
code .
```

### 6. 開発用サーバーを起動する

プロジェクトの一番上のディレクトリで、次のコマンドを実行します。

```bash
flask --app flaskr run --debug
```

このコマンドの意味は次のとおりです。

- `flask`: Flaskのコマンドを実行する
- `--app flaskr`: `flaskr` パッケージにあるFlaskアプリを使う
- `run`: 開発用Webサーバーを起動する
- `--debug`: コードを変更したときに自動で再読み込みし、エラーの詳細を表示する

起動後、ブラウザで次のURLを開きます。

```text
http://127.0.0.1:5000/
```

`--debug` は学習や開発には便利ですが、一般公開する本番環境では使用しないでください。

## アプリ全体の処理の流れ

### トップページを表示するとき

1. ブラウザが `/` にアクセスする
2. `main.py` の `index()` が実行される
3. SQLiteから本の情報をすべて取得する
4. 取得した情報を `books` にまとめる
5. `books` を `index.html` に渡す
6. Jinja2が本の情報をHTMLに埋め込む
7. 完成したページがブラウザに表示される

### 本を登録するとき

1. ブラウザが `/form` にアクセスする
2. `form.html` の入力フォームが表示される
3. 入荷日・タイトル・金額を入力して「登録」を押す
4. 入力内容がPOST形式で `/register` に送信される
5. `main.py` の `register()` が入力内容を受け取る
6. SQLiteの `books` テーブルに保存する
7. トップページ `/` に移動する
8. 登録した本が一覧に表示される

## コードの説明

### `flaskr/__init__.py` ― Flaskアプリを作る

`__init__.py` があることで、`flaskr` フォルダをPythonのパッケージとして読み込めます。

```python
from flask import Flask
```

Flaskアプリを作るための `Flask` クラスを読み込みます。

```python
from flaskr import db
```

データベースを扱う `db.py` を読み込みます。

```python
app = Flask(__name__)
```

Flaskアプリ本体を作成し、`app` という変数に入れています。この `app` がWebアプリの中心になるオブジェクトです。

`__name__` を渡すことで、Flaskはテンプレートや静的ファイルの場所を判断できます。

```python
import flaskr.main
```

URLと処理の組み合わせが書かれている `main.py` を読み込みます。

```python
db.create_books_table()
```

アプリの起動時に、登録した本を保存する `books` テーブルを用意します。テーブルがすでにある場合は、そのまま利用します。

### `flaskr/db.py` ― テーブルを作る

```python
import sqlite3
```

PythonからSQLiteを操作するための標準ライブラリを読み込みます。SQLiteは別途インストールしなくてもPythonから利用できます。

```python
DATABASE = 'database.db'
```

使用するデータベースファイルの名前を指定しています。

```python
con = sqlite3.connect(DATABASE)
```

`database.db` に接続します。ファイルが存在しない場合は、新しく作成されます。

```python
con.execute(
    "CREATE TABLE IF NOT EXISTS books (title, price, arrival_day)"
)
```

`books` テーブルが存在しない場合だけ作成します。このテーブルには次の3項目を保存します。

| 列名 | 保存する内容 |
| --- | --- |
| `title` | 本のタイトル |
| `price` | 金額 |
| `arrival_day` | 入荷日 |

```python
con.close()
```

データベースとの接続を終了します。

### `flaskr/main.py` ― URLごとの処理を書く

#### 必要な機能を読み込む

```python
from flaskr import app
from flask import render_template, redirect, request, url_for
```

それぞれの役割は次のとおりです。

| 名前 | 役割 |
| --- | --- |
| `app` | `__init__.py` で作成したFlaskアプリ |
| `render_template` | HTMLテンプレートを読み込んで返す |
| `redirect` | 別のURLへ移動させる |
| `request` | フォームから送られた値を受け取る |
| `url_for` | 関数名からURLを作る |

#### トップページの処理

```python
@app.route('/')
def index():
```

`@app.route('/')` は、ブラウザが `/` にアクセスしたときに、直後の `index()` を実行するという意味です。

```python
con = sqlite3.connect(DATABASE)
db_books = con.execute('SELECT * FROM books').fetchall()
con.close()
```

データベースに接続し、`books` テーブルの全データを取得してから接続を終了します。

`fetchall()` の結果は、次のような行の集まりです。

```python
[
    ('Flask入門', '2200', '2026-07-23'),
    ('Python入門', '1800', '2026-07-24')
]
```

```python
books = []
for row in db_books:
    books.append({
        'title': row[0],
        'price': row[1],
        'arrival_day': row[2]
    })
```

データベースから取得した各行を、HTMLで扱いやすい辞書に変換しています。

- `row[0]` はタイトル
- `row[1]` は金額
- `row[2]` は入荷日

```python
return render_template('index.html', books=books)
```

`index.html` を読み込み、Pythonで作った `books` をテンプレートへ渡します。HTML側では `books` という名前で利用できます。

#### 入力ページの処理

```python
@app.route('/form')
def form():
    return render_template('form.html')
```

ブラウザが `/form` にアクセスしたときに、`form.html` を表示します。

#### 登録処理

```python
@app.route('/register', methods=['POST'])
def register():
```

`/register` にPOST形式で送られたデータを処理します。

`methods=['POST']` を指定しているため、通常のブラウザアクセスではなく、フォームから送信されたときに使われるURLです。

```python
titel = request.form['title']
price = request.form['price']
arrival_day = request.form['arrival_day']
```

フォームに入力された値を受け取ります。`request.form` のキーは、`form.html` にある各 `input` タグの `name` と一致させる必要があります。

現在のコードにある変数名 `titel` は、`title` のスペルミスです。同じ `titel` という変数名を登録処理でも使っているため動作はしますが、読みやすくするため、次の2か所をまとめて `title` に直すことをおすすめします。

```python
title = request.form['title']
```

```python
[title, price, arrival_day]
```

```python
con.execute(
    'INSERT INTO books VALUES(?,?,?)',
    [titel, price, arrival_day]
)
```

受け取ったタイトル・金額・入荷日を `books` テーブルに追加します。

SQL文の `?` には、リストの値が順番に入ります。文字列を直接SQL文につなげないため、安全に値を渡せます。

```python
con.commit()
```

データベースへの変更を確定します。`commit()` を忘れると、登録内容が保存されません。

```python
return redirect(url_for('index'))
```

登録が終わったらトップページへ移動します。

`url_for('index')` は `index()` に対応するURL `/` を作り、`redirect()` はそのURLへブラウザを移動させます。

### `flaskr/templates/form.html` ― 入力フォームを作る

```html
<form action="{{ url_for('register') }}" method="post">
```

- `action` は送信先です
- `url_for('register')` は `register()` に対応する `/register` を作ります
- `method="post"` は、入力内容をPOST形式で送信する指定です

```html
<input type="text" name="arrival_day">
<input type="text" name="title">
<input type="text" name="price">
```

本の情報を入力する欄です。`name` は、Python側で値を受け取るときの名前になります。

たとえば、次のHTMLとPythonは同じ `title` という名前で対応しています。

```html
<input type="text" name="title">
```

```python
request.form['title']
```

```html
<input type="submit" value="登録">
```

フォームの内容を送信するボタンです。

### `flaskr/templates/index.html` ― 本の一覧を表示する

HTML内の `{{ ... }}` や `{% ... %}` は、Jinja2の構文です。

#### Pythonから受け取った値を表示する

```html
{{ book.title }}
{{ book.price }}
{{ book.arrival_day }}
```

`{{ ... }}` は値を画面に表示するときに使います。

#### データの有無で表示を変える

```html
{% if books == [] %}
    <p>今月の新刊情報はまだありません</p>
{% else %}
    <!-- 一覧を表示 -->
{% endif %}
```

`books` が空ならメッセージを表示し、データがあれば一覧を表示します。

`{% ... %}` は、条件分岐や繰り返しなどの処理を書くときに使います。

#### 本の数だけ繰り返す

```html
{% for book in books %}
<tr>
    <td>{{ book.title }}</td>
    <td>{{ book.price }}</td>
    <td>{{ book.arrival_day }}</td>
</tr>
{% endfor %}
```

`books` に入っている本を1冊ずつ `book` に取り出し、表の1行として表示します。

#### 関数名からURLを作る

```html
<a href="{{ url_for('form') }}">編集</a>
```

`url_for('form')` は、`main.py` の `form()` に対応するURL `/form` を作ります。

URLを直接書かずに `url_for()` を使うと、あとでURLを変更した場合に修正しやすくなります。

#### CSSファイルを読み込む

```html
<link rel="stylesheet"
      href="{{ url_for('static', filename='style.css') }}">
```

Flaskでは、CSSや画像などの静的ファイルを `static` フォルダに置きます。

このコードでは `flaskr/static/style.css` のURLを作り、HTMLから読み込んでいます。

### `flaskr/static/style.css` ― 見た目を整える

```css
h1 a {
    color: gray;
    text-decoration: none;
}
```

`h1` の中にある `a` タグ、つまり「あかどら書店」のリンクを灰色にし、下線を消します。

文字は `a` タグの中にあるため、リンク自体を選ぶ `h1 a` と指定しています。

```css
.highlight {
    color: rgb(194, 194, 0);
}
```

`class="highlight"` が付いた要素を黄緑色にします。CSSでクラスを指定するときは、名前の前に `.` を付けます。

```css
#link-title {
    color: aquamarine;
}
```

`id="link-title"` が付いた要素をアクアマリン色にします。CSSでIDを指定するときは、名前の前に `#` を付けます。

## Flaskで重要な対応関係

このアプリでは、HTMLとPythonの名前を正しく対応させることが重要です。

| HTMLまたはデータベース | Python側 |
| --- | --- |
| `name="title"` | `request.form['title']` |
| `name="price"` | `request.form['price']` |
| `name="arrival_day"` | `request.form['arrival_day']` |
| `url_for('index')` | `def index():` |
| `url_for('form')` | `def form():` |
| `url_for('register')` | `def register():` |
| DBの1列目 `title` | `row[0]` |
| DBの2列目 `price` | `row[1]` |
| DBの3列目 `arrival_day` | `row[2]` |

名前や順番がずれると、別の値が表示されたり、エラーになったりします。

## よくあるエラーと確認する場所

### `AttributeError: 'str' object has no attribute ...`

値を区切るカンマ `,` を、属性を表すドット `.` と間違えていないか確認します。

```python
# 誤り
[title, price.arrival_day]

# 正しい
[title, price, arrival_day]
```

### `TemplateSyntaxError` で `=` が表示される

テンプレート内の `url_for()` が抜けていないか確認します。

```html
<!-- 誤り -->
{{ 'static', filename='style.css' }}

<!-- 正しい -->
{{ url_for('static', filename='style.css') }}
```

### 金額や入荷日が正しく表示されない

辞書のキーが重複していないか確認します。

```python
# 誤り：priceが2回ある
{'title': row[0], 'price': row[1], 'price': row[2]}

# 正しい
{
    'title': row[0],
    'price': row[1],
    'arrival_day': row[2]
}
```

### CSSを変更しても見た目が変わらない

次の点を確認します。

1. HTMLで `style.css` を正しく読み込んでいるか
2. 変更したい要素に合ったセレクターを使っているか
3. ブラウザに古いCSSが残っていないか

古いCSSが残っている場合は、ブラウザで強制再読み込みを行います。多くの環境では `Ctrl + Shift + R` で実行できます。

## 学習を進めるための改造例

基本の動きを理解できたら、次の機能を追加するとFlaskの学習を深められます。

1. 入力欄をすべて必須にする
2. 金額に「円」を付けて表示する
3. 登録した本を削除できるようにする
4. 登録内容を修正できるようにする
5. 本をタイトルで検索できるようにする
6. CSSで表やフォームのデザインを整える

機能を1つずつ追加し、「どのURLで」「どの関数が動き」「どのHTMLを表示するか」を意識すると理解しやすくなります。
