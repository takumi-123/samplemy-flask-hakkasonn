from flask import Flask

#アプリ作成
app = Flask(__name__)

#トップページ
@app.route("/")
def hello():
    return "Hello World"


@app.route("/post")
def post_view():
    return "投稿画面"

@app.route("/posts")
def posts_view():
    return "投稿一覧"

#サーバー起動
if __name__ == "__main__":
    app.run(debug=True)