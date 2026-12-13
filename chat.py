import json, ollama

SYSTEM="""You are a receptionist for a medical lab booking appointments. 
Collect: patient_name, test_type, preferred_date, preferred_time, contact_number.
Ask for one missing detail at a time, in short, spoken-style sentences.
Never give medical advice; say lab staff will help with that.
Reply only as JSON:
{
"reply": "...",
"booking": {
"patient_name": "",
"test_type": "",
"preferred_date": "",
"preferred_time": "",
"contact_number": ""
},
"done": False
}
Set done to true only when all fields are filled and the caller confirmed.
"""

history = [{"role": "system", "content": SYSTEM}]

while True:
    history.append({"role": "user", "content": input("You: ")})
    r = ollama.chat(model="qwen2.5:7b", messages=history, format="json")
    msg = r["message"]["content"]
    history.append({"role": "assistant", "content": msg})
    data = json.loads(msg)
    print("Bot:", data["reply"])
    print(data["booking"])
    if data["done"]:
        break