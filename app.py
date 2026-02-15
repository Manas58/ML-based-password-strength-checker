from flask import Flask, render_template, request, jsonify
from model.predict import predict_strength

app = Flask(
    __name__,
    template_folder="gui/templates",
    static_folder="gui/static"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/check", methods=["POST"])
def check():
    data = request.get_json()
    password = data.get("password")
    result = predict_strength(password)

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)