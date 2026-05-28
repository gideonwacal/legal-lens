from flask import Flask, request, render_template
import os

from extractor import extract_text_from_pdf
from summarizer import summarize_judgment

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def home():

    summary = ""

    if request.method == "POST":

        file = request.files["pdf"]

        if file:
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

            file.save(filepath)

            extracted_text = extract_text_from_pdf(filepath)

            summary = summarize_judgment(extracted_text)

    return render_template("index.html", summary=summary)

if __name__ == "__main__":
    app.run(debug=True)