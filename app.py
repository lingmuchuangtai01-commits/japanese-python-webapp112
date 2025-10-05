from flask import Flask, render_template_string

app = Flask(__name__)

# トップページ
@app.route("/")
def home():
    html = """
    <!DOCTYPE html>
    <html lang="ja">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Flask Webアプリ</title>
        <style>
            body {
                font-family: "Yu Gothic", sans-serif;
                text-align: center;
                margin-top: 100px;
                background-color: #f0f8ff;
            }
            h1 {
                color: #0078D7;
            }
            p {
                font-size: 18px;
            }
            .button {
                background-color: #0078D7;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 6px;
                cursor: pointer;
                font-size: 16px;
            }
            .button:hover {
                background-color: #005fa3;
            }
        </style>
    </head>
    <body>
        <h1>RenderでFlaskアプリが動いています！🎉</h1>
        <p>こんにちは！これはFlaskで作ったシンプルな日本語ページです。</p>
        <a href="/about"><button class="button">次のページへ</button></a>
    </body>
    </html>
    """
    return render_template_string(html)

# サブページ
@app.route("/about")
def about():
    html = """
    <!DOCTYPE html>
    <html lang="ja">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>自己紹介ページ</title>
    </head>
    <body style="font-family: 'Yu Gothic', sans-serif; text-align: center; margin-top: 100px;">
        <h2>自己紹介ページです！</h2>
        <p>ここはFlaskのルーティング機能を使って表示しています。</p>
        <a href="/"><button>トップへ戻る</button></a>
    </body>
    </html>
    """
    return render_template_string(html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
