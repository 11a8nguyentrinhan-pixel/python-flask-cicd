from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Xin chào! App Flask đã deploy tự động bằng GitHub Actions CI/CD (v2)</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)