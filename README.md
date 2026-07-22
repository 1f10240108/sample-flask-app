# Flask入門

アプリ概要
あかどら書店


ディレクトリ構成


セットアップ方法(WSL2 Ubuntu)

git clone <コピーしたやつはりつける>

仮想環境作成
python3 -m venv .venv

仮想環境起動
source .venv/bin/activate

Flask, jinja2 インストール
pip install flask
pip install jinja2

VScodeを開く
code .

サーバー起動
flask --app flaskr run --debug
flaskr にあるFlaskアプリを、開発用デバッグモードで起動という意味