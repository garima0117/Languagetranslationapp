from flask import Flask, render_template, request, jsonify
from transformers import pipeline

app = Flask(__name__)

# Translation models
models = {
    "hi": pipeline("translation_en_to_hi", model="Helsinki-NLP/opus-mt-en-hi"),
    "es": pipeline("translation_en_to_es", model="Helsinki-NLP/opus-mt-en-es")
}

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/translate", methods=["POST"])
def translate():

    data = request.json
    text = data["text"]
    lang = data["lang"]

    translator = models.get(lang)

    result = translator(text)

    translated_text = result[0]['translation_text']

    return jsonify({"translated_text": translated_text})


if __name__ == "__main__":
    app.run(debug=True)
