from flask import Flask, render_template, jsonify
from questions import QUESTIONS

# 建立 Flask 網站
app = Flask(__name__)

# 網站首頁
@app.route("/")
def home():
    return render_template("index.html")

# 提供英文題庫
@app.route("/api/questions")
def get_questions():
    return jsonify(QUESTIONS)

# 啟動網站
if __name__ == "__main__":
    app.run(debug=True, port=5001)
