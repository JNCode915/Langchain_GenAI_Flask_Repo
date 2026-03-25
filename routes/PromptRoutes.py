from flask import Blueprint, render_template, request, redirect, url_for, send_file, abort
from service.PromptToAnswerService import PromptToAnswerService

prompt_bp = Blueprint('prompt', __name__)



@prompt_bp.route("/", methods=["GET", "POST"])
def home():
    prompt = ""
    answer = ""

    if request.method == "POST":
        prompt = request.form.get("prompt", "").strip()
        if prompt:
            answer = PromptToAnswerService.prompt_to_answer_gpt(prompt)
        else:
            answer = "Please enter a prompt."

    return render_template("index.html", prompt=prompt, answer=answer)