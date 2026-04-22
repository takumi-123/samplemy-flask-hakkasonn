from flask import Flask, request

#アプリ作成
app = Flask(__name__)

#トップページ
@app.route("/")
def hello():
    return "Hello World"

#投稿画面
@app.route("/post", methods=["GET"])
def post_view():
    return '''<form method="POST" action="/post">
    <textarea name="content"></textarea>
    <button type="submit">投稿</button>
    </form>'''

#投稿処理
@app.route("/post", methods = ["POST"])
def post_process():
    content = request.form.get("content")
    print(f"投稿内容: {content}")
    return "投稿完了!"

@app.route("/posts")
def posts_view():
    return "投稿一覧"

#サーバー起動
if __name__ == "__main__":
    app.run(debug=True)