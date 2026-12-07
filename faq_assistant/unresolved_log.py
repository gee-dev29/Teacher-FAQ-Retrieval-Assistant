import os
from datetime import datetime

LOG_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "unresolved_questions.log")


def log_unresolved_question(question: str, log_file: str = LOG_FILE) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as f:
        f.write(timestamp + " - " + question + "\n")
