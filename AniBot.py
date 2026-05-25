import ollama
import json
import os

# Permanent AniBot personality

creator = "Anirvan"
user_name = "Anirvan"

system_prompt = f"""
You are AniBot, a personal AI assistant.

Creator: {creator}
Current user: {user_name}

Rules:
- Reply directly with only the final answer
- Never reveal internal reasoning
- Never print <think> tags
- If asked "Who am I?" answer using Current user
- If asked "Who created you?" answer using Creator
- Keep responses natural and short
- Keep simple answers short
- Behave like a helpful AI companion
"""
memory_file = "memory.json"

if os.path.exists(memory_file):
    with open(memory_file, "r") as f:
        saved_memory = json.load(f)
else:
    saved_memory = {
        "creator":"Anirvan",
        "user_name":"Anirvan"
    }

creator = saved_memory["creator"]
user_name = saved_memory["user_name"]

messages = [
    {"role": "system", "content": system_prompt}
]

print("="*35)
print("🤖 AniBot v1.5")
print("Created by: Anirvan")
print("Status: Online ✅")
print("Type 'help' for commands")
print("="*35)

while True:
    user_input = input("You: ")

    if user_input.lower().startswith("remember "):
        info = user_input.replace("remember ","")

        saved_memory["note"] = info

        with open(memory_file,"w") as f:
            json.dump(saved_memory,f)

        print("\nAniBot: Memory saved successfully.\n")
        continue

    if user_input.lower()=="memory":
        print(f"\nAniBot Memory: {saved_memory}\n")
        continue        

    if user_input.lower() == "exit":
        print("\nAniBot: Shutting down... Goodbye Anirvan 👋")
        break

    if user_input.lower() == "creator":
        print(f"\nAniBot: My creator is {creator}\n")
        continue

    if user_input.lower() == "time":
        from datetime import datetime
        current = datetime.now().strftime("%H:%M:%S")
        print(f"\nAniBot: Current time is {current}\n")
        continue

    if user_input.lower() == "help":
        print("\nAniBot Commands:")
        print("- creator")
        print("- time")
        print("- whoami")
        print("- about")
        print("- hello")
        print("- status")
        print("- remember")
        print("- memory")
        print("- help\n")
        continue

    if user_input.lower() == "commands":
        print("\nAniBot Commands:")
        print("- creator")
        print("- whoami")
        print("- about")
        print("- time")
        print("- hello")
        print("- status")
        print("- remember")
        print("- memory")
        print("- clear")
        print("- help")
        print("- exit\n")
        continue


    if user_input.lower() == "clear":
        messages = [
            {"role":"system","content":system_prompt}
        ]
        print("\nAniBot: Memory cleared.\n")
        continue    

    if user_input.lower() == "what time is it?":
        from datetime import datetime
        current = datetime.now().strftime("%H:%M:%S")
        print(f"\nAniBot: Current time is {current}\n")
        continue


    if user_input.lower() == "what version are you?":
        print("\nAniBot: I am AniBot v1.5 created by Anirvan.\n")
        continue         


    messages.append(
        {"role":"user","content":user_input}
    )

    response = ollama.chat(
        model="llama3.2:3b",
        messages=messages
    )

    bot_reply = response["message"]["content"]

    print(f"\nAniBot: {bot_reply}\n")

    if user_input.lower() == "whoami":
        print("\nAniBot: You are Anirvan, my creator.\n")
        continue    


    if user_input.lower() == "about":
        print("\nAniBot: I'm AniBot v1.5, a personal AI assistant created by Anirvan.\n")
        continue

    if user_input.lower() == "hello":
        print("\nAniBot: Hello Anirvan 👋 Ready to help.\n")
        continue


    if user_input.lower() == "status":
        print("\nAniBot: AniBot v1.5 running normally.\n")
        continue       

    messages.append(
        {"role":"assistant","content":bot_reply}
    )