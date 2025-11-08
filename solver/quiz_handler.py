import re
import json
from utils.browser import get_page_html
from utils.submitter import submit_answer
from solver.data_analysis import process_data
from solver.llm_agent import ask_llm
from utils.logger import log_event

def handle_quiz(email, secret, url):
    log_event(f"Solving quiz: {url}")
    
    html = get_page_html(url)
    
    # Try extracting base64 encoded question from HTML
    match = re.search(r"atob\(`(.*?)`\)", html)
    if not match:
        raise ValueError("Quiz content not found.")
    
    decoded = match.group(1).encode("ascii")
    import base64
    question_text = base64.b64decode(decoded).decode("utf-8")
    log_event(f"Decoded Question: {question_text}")

    # Ask LLM to interpret question
    answer = ask_llm(question_text)
    
    # Run local data analysis if needed
    processed_answer = process_data(question_text, answer)
    
    # Submit the final answer
    response = submit_answer(email, secret, url, processed_answer)
    
    return {"url": url, "answer": processed_answer, "server_response": response}
