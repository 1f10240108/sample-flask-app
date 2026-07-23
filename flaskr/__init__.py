#__init__.pyは「このフォルダをPythonのパッケージとして扱う」ためのファイル

# Flaskアプリを作るための Flask クラスを読み込む
from flask import Flask
from flaskr import db
# Flaskアプリ本体を作成
# app がWebサーバーの中心になるオブジェクト
app = Flask(__name__)
# main.py を読み込む
import flaskr.main

db.create_books_table()