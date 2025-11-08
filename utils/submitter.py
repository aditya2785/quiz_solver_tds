import requests
from utils.logger import log_event

def submit_answer(email, secret, url, answer):
    submit_url = url.replace("quiz", "submit")
    payload = {"email": email, "secret": secret, "url": url, "answer": answer}
    
    log_event(f"Submitting answer {answer} to {submit_url}")
    
    r = requests.post(submit_url, json=payload, timeout=30)
    return r.json()
