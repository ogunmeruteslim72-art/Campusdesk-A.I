import gradio as gr
from App.generation.answer import draft_grounded_answer

def answer_question(question, reply_language):
    # Wire classifier + retrieval + generator here.
    return draft_grounded_answer(question, [], reply_language)

def build_app():
    with gr.Blocks(title="CampusDesk AI") as demo:
        gr.Markdown("# CampusDesk AI\nBursary helpdesk — English and Nigerian Pidgin")
        question = gr.Textbox(label="Ask a question", lines=3)
        language = gr.Radio(["English", "Nigerian Pidgin"], value="English", label="Reply language")
        submit = gr.Button("Submit")
        answer = gr.Markdown()
        submit.click(answer_question, [question, language], answer)
        gr.Markdown("Voice transcript editing and evidence passage display must be connected before final submission.")
    return demo
