from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)

MODELS = {
    ("English", "French"): "Helsinki-NLP/opus-mt-en-fr",
    ("English", "German"): "Helsinki-NLP/opus-mt-en-de",
    ("English", "Spanish"): "Helsinki-NLP/opus-mt-en-es",
    ("English", "Hindi"): "Helsinki-NLP/opus-mt-en-hi",
    ("French", "English"): "Helsinki-NLP/opus-mt-fr-en",
    ("German", "English"): "Helsinki-NLP/opus-mt-de-en",
    ("Spanish", "English"): "Helsinki-NLP/opus-mt-es-en",
    ("Hindi", "English"): "Helsinki-NLP/opus-mt-hi-en"
}

translator_cache = {}

@app.route("/", methods=["GET", "POST"])
def home():
    translated_text = ""
    error = ""
    text = ""
    source = "English"
    target = "French"

    if request.method == "POST":
        text = request.form.get("text", "").strip()
        source = request.form.get("source", "English")
        target = request.form.get("target", "French")

        if not text:
            error = "Please enter some text."
        elif source == target:
            error = "Select two different languages."
        elif (source, target) not in MODELS:
            error = "This language combination is not supported."
        else:
            try:
                model_name = MODELS[(source, target)]

                if model_name not in translator_cache:
                    translator_cache[model_name] = pipeline(
                        "translation", model=model_name
                    )

                result = translator_cache[model_name](text)
                translated_text = result[0]["translation_text"]

            except Exception as e:
                error = f"Translation failed: {str(e)}"

    return render_template(
        "index.html",
        translated_text=translated_text,
        text=text,
        source=source,
        target=target,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
