from flask import Flask, render_template, request, session
from dotenv import load_dotenv
from groq import Groq
import os
 
load_dotenv()
 
token_groq = os.getenv("TOKEN_API")
client = Groq(api_key=token_groq)
 
app = Flask(__name__)
 
app.secret_key = os.getenv("Fl_Se", "for_stud")
 
 
@app.route("/", methods=["GET", "POST"])
def home():
 
    answer = ""
    mode = "low"
 
 
    history = session.get("history", [])
 
    name = session.get("name", "")
 
    if request.method == "POST":
 
        text = request.form.get("quest", "")
        mode = request.form.get("mode", "low")
        role = request.form.get("role")
 
        if role == 'programming':
            context = 'Ты сейчас в роли профессионального программиста '
        elif role == "language":
            context = 'Ты сейчас у нас в роли профессионального профессора языков '
        elif role == "idea":
            context = 'Ты сейчас у нас в роли профессионального креатора идей '
        elif role == "teacher":
            context = 'Ты сейчас у нас в роли профессионального профессора '
        else:
            context = 'Ты полезный универсальный помощник '
 
        
        if text.lower().startswith("меня зовут "):
            name = text[11:].strip()
            session["name"] = name
 
        
        if name:
            context += f"Пользователя зовут {name}. "
 
        prompt = context + text
 
        if mode not in ["low", "medium", "high"]:
            mode = "low"
 
        print("Выбранный режим:", mode)
 
        messages = [{"role": "user", "content": prompt}]
        messages = history + messages
 
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            reasoning_effort=mode
        )
 
        answer = response.choices[0].message.content
 
       
        history.append({"role": "user", "content": prompt})
        history.append({"role": "assistant", "content": answer})
 
        
        session["history"] = history[-20:]
 
    return render_template(
        "index.html",
        answer=answer,
        mode=mode,
        name=name
    )
 
 
app.run(debug=True)