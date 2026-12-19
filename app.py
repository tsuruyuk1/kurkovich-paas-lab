from flask import Flask, render_template

app = Flask(__name__, template_folder=".")


@app.get("/")
def index():
    return render_template("index.html", student="Куркович Н. О.", version="1.0")


if __name__ == "__main__":
    app.run(port=5050)
