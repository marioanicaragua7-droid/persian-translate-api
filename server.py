from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

TRANSLATE_URL = "https://api.mymemory.translated.net/get"

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    word = data.get("word", "").strip()

    if not word:
        return jsonify({"error": "No word provided"}), 400

    try:
        r = requests.get(
            TRANSLATE_URL,
            params={"q": word, "langpair": "fa|en"},
            timeout=10
        )
        r.raise_for_status()
        result = r.json()
        eng = result.get("responseData", {}).get("translatedText", "?")
    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return jsonify({"word": word, "english": eng})
