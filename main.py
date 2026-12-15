from flask import Flask, render_template, request
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq)

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""
    mode = "low"

    if request.method == "POST":

        text = request.form.get("quest")
        mode = request.form.get("mode", "low")
        length = request.form.get("length", "short")
        role = request.form.get("role")


        if role == "programming":
            context = "You're now in the role of a professional programmer"
        elif role == "language":
            context = "You're now in the role of a professor of languages"
        elif role == "idea":
            context = "You're now a professional creator of ideas"
        elif role == "teacher":
            context = "You're a professional professional of everything"
        elif role == "game":
            context = "You know every single game in existence and have played them until the end"
        elif role == "music":
            context = "You know every single song, music and melody created since the dawn of time."
        else:
            print("Make a deep analysis before sending a message")

        prompt = context + " " + text

        print(context)
        print(text)

        if mode not in ["low", "medium", "high"]:
            mode = "low"

        if length not in ["short", "medium", "long"]:
            length = "short"

        print("Выбранный режим:", mode)
        print("Выбранная длина:", length)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": prompt}
            ],
            reasoning_effort=mode
        )

        answer = response.choices[0].message.content

    return render_template(
        "index.html",
        answer=answer,
        mode=mode
    )


app.run(debug=True)