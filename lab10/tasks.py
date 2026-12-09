from .worker import send_welcome_email
def enqueue_welcome(email:str): return send_welcome_email.delay(email)
