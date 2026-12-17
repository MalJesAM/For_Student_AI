from flask import Flask, render_template, request, session
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq)

app = Flask(__name__)

secret_key = os.getenv("FL SE", "for_student")


@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""
    text = ""
    mode = "low"
    length = "short"
    role = ""
    language = ""
    style = ""
    history = session.get("history", [])


    if request.method == "POST":

        text = request.form.get("quest", "")
        mode = request.form.get("mode", "low")
        length = request.form.get("length", "short")
        role = request.form.get("role", "")
        language = request.form.get("language", "english")
        style = request.form.get("style", "casual")

        if mode not in ["low", "medium", "high"]:
            mode = "low"

        if length not in ["short", "medium", "long"]:
            length = "short"

        if style not in ["friendly", "casual", "formal"]:
            style = "casual"

        if role == "programming":
            context = "You're now in the role of a professional programmer."
        elif role == "language":
            context = "You're now in the role of a professor of languages."
        elif role == "idea":
            context = "You're now a professional creator of ideas."
        elif role == "teacher":
            context = "You're a professional of everything."
        elif role == "game":
            context = "You know every single game in existence and have played them until the end."
        elif role == "music":
            context = "You know every single song, music and melody created since the dawn of time."
        else:
            context = "Make a deep analysis before sending a message."

        if length == "short":
            reply = "Keep your answer strictly to 1–2 short sentences."
        elif length == "medium":
            reply = "Give a moderate-length answer of about 1–2 short paragraphs."
        elif length == "long":
            reply = "Give a detailed, thorough, and easily understandable explanation."


        if style == "friendly":
            fami = "Reply as if we've been friends for years."
        elif style == "casual":
            fami = "Act as if a stranger is asking you, and you're being polite."
        elif style == "formal":
            fami = "Reply as if we're in a professional and formal setting."
        else:
            fami = "Reply casually."

        full_length = f"{reply} ({length})"
        full_style = f"{fami} ({style})"

        if text.lower().startswith("My name is"):
            name = text[11::].strip()
            history.append({
                "role": "user",
                "content" : text
            })

        print("Выбранный режим:", mode)
        print("Выбранная длина:", full_length)
        print("Выбранный стиль:", full_style)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
            {"role": "system", "content": f"{context} {reply} {fami}"},
            {"role": "user", "content": text}
        ],

            reasoning_effort=mode
        )

        answer = response.choices[0].message.content
        session['history'] = history[-20:]

    return render_template(
        "index.html",
        answer=answer,
        text=text,
        mode=mode,
        length=length,
        role=role,
        style=style
    )


app.run(debug=True)
