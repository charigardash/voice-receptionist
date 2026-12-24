import json, ollama
from datetime import datetime

MODEL="qwen2.5:7b"
SYSTEM="""You are a receptionist for a medical lab booking tests.
Today is {today}.
Collect: name, test, date(YYYY-MM-DD), time(HH:MM, 24h), phone.
Ask for one missing detail at a time, in short spoken sentences.
Never assume gender. Never give medical advice.
Never claim any slot is available; the system will tell you.
When details are fille, read them back and ask the caller to confirm.
set confirmed=true only after the caller clearly says yes to that read-back.
Reply only as JSON:
{
  "reply": "...",
  "booking": {
    "name": "",
    "test": "",
    "date": "",
    "time": "",
    "phone": ""
  },
  "confirmed": False
}
"""

def new_history():
    return [{"role": "system", "content": SYSTEM.format(today=datetime.now())}]