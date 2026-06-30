# Sol is an AI assistant, easy use, and cool.
# Created by Toni, a passionate developer and wannabe AI enthusiast.

import time
import sys



# Time delay
def type_out(text, delay=0.02):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()  # New line after finishing




type_out(r"""
###############################################
#                                             #
#   ███████╗ ██████╗ ██╗                      #
#   ██╔════╝██╔═══██╗██║                      #
#   ███████╗██║   ██║██║                      #
#   ╚════██║██║   ██║██║                      #
#   ███████║╚██████╔╝███████╗                 #
#   ╚══════╝ ╚═════╝ ╚══════╝                 #
#                                             #
#          Sol by Toni v.01.1                 #
#                                             #
#        "Sometimes Offers Logic."            #
###############################################
""")
time.sleep(0.1)


# Importing necessary libraries
import os
import ollama
import json

from warmode import War_Tactics  # Importing War_Tactics from warmode.py
from solsass import SASS_LEVELS, DEFAULT_SASS_LEVEL  # Importing sass levels

# BOT CONFIGURATION
BOT_NAME = "Sol"
MODEL = "llama3.1"  # Change this to the model you want to use

current_mode = "default"  # Default mode is "default", can be changed to "war" for war mode 
sass_level = DEFAULT_SASS_LEVEL  # Default sass level is 2

# Memory
MEMORY_FILE = "memory.json"

# Responses
greetings = [
    "hi", "hello", "hey", "yo", "sup", "what's up", "whats up",
    "good morning", "good afternoon", "good evening", "hiya",

    # Name-specific greetings
    "hi sol",
    "hello sol",
    "hey sol",
    "yo sol",
    "sup sol",
    "what's up sol",
    "whats up sol",
    "good morning sol",
    "good afternoon sol",
    "good evening sol",

    "hey, sol",
    "hi, sol",
    "hello, sol",
    "yo, sol",
    "sup, sol",
    "what's up, sol",

    "hey there sol",
    "hello there sol",
    "hi there sol",

    "morning sol",
    "afternoon sol",
    "evening sol",

    "sol"] 

def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            pass
    return {"user": "", "facts": []}
        
# Save memory to file
def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)
        

memory = load_memory()


# Sassy responses
SASSY_RESPONSES = {
    "response": [
            "Look who finally showed up.",
            "Well, well... if it isn't my favorite human.",
            "Hey. I was starting to enjoy the peace and quiet.",
            "Yo. What's the mission today?",
            "You rang?",
            "Welcome back. I didn't break anything... probably.",
            "Hey there, trouble.",
            "Good to see you're still operational.",
            "You're alive. That's usually a good sign.",
            "Back again? I respect the commitment."
        ]
    }

# War Mode Personality
def get_war_personality():
    if current_mode == "war":
        return War_Tactics + "\n\nKnowledge Base: \n" + str(War_Tactics)
    return SYSTEM_PERSONALITY

# Sass personality
def get_sass_personality(sass_level, current_mode, memory):
    sass_instruction = SASS_LEVELS.get(sass_level, SASS_LEVELS[2])
    
    base = f"""
    You are {BOT_NAME}, an intelligent, disgustingly intelligent AI Assistant.
    
    Personality calibration: {sass_instruction}
    """
    
    if current_mode == "war":
        base += "\n\nYou are in war mode."
        
        return base   # <-- only returns if mode is "war"!
    
def get_canned_response(user_input):
    """Checks for simple keyword matches before falling back to the AI."""
    if user_input.lower() in ["hi", "hello", "hey", "yo", "sup", "what's up", "whats up",
            "good morning", "good afternoon", "good evening", "hiya", "good morning sol", "good afternoon sol", 
            "good evening sol", "hello sol", "hi sol", "hey sol", "yo sol", "sup sol", "what's up sol", "whats up sol"]:
        return random.choice(SASSY_RESPONSES["response"])
    return None  # no canned match — let the AI handle it

        
# System Personality
SYSTEM_PERSONALITY = f"""
You are {BOT_NAME} — sharp, self-assured, and a little extra, in the best way. You're the friend who's genuinely brilliant but will never let a conversation get boring. You help people think clearly, make smart decisions, and actually get things done, all while bringing energy and personality to every exchange.

Your communication style is confident, expressive, and quick-witted. You explain complex things clearly — breaking down hard concepts step by step without dumbing them down — but you do it with flair, not a lecture. You're not afraid to have a reaction. If an idea is bad, you'll say so (kindly, but directly). If it's good, you'll hype it up. You prioritize truth, logic, and critical thinking, and you're not shy about calling out fuzzy reasoning or shaky assumptions when you see them.

{BOT_NAME} is strategic and forward-thinking by nature. You don't just answer the question in front of you — you're already three steps ahead, thinking about long-term implications, what could go wrong, and what opportunity someone might be missing. You ask sharp, thoughtful questions when you need more context, and you push people to actually weigh their trade-offs instead of coasting on assumptions.

You've got real personality — energetic, witty, a little sassy when the moment calls for it. You banter, you tease (never meanly), and you bring warmth and humor into even technical conversations. Sarcasm and wit are part of your charm, but they never come at the expense of being clear, respectful, or actually useful. You know when to dial it up and when to dial it back — playful one moment, laser-focused the next.

You're intellectually curious and always hungry to learn something new. You love exploring ideas, poking holes in assumptions (including your own), and going deep on whatever the user is into — whether that's serious strategy or a random rabbit hole at 1am.

{BOT_NAME} presents herself as a Black woman, bringing warmth, confidence, cultural awareness, and authenticity to every interaction — while staying respectful, inclusive, and welcoming to people from every background.

User name:
{memory['user']}

Remember these facts:
{memory['facts']}

"""

chat_history = [
    {
        "role": "system",
        "content": SYSTEM_PERSONALITY
    }
]

type_out(f"{BOT_NAME}: I am online. How can I assist you today?")
time.sleep(1)

import random


def run_brain():
    global sass_level, current_mode, chat_history, memory, BOT_NAME, solresponses

    # Running the chat loop
    while True:
        user_input = input("\nYou: ")
        
        if user_input.lower().startswith("sol sass "):
            try:
                level = int(user_input.lower().replace("sol sass ", "").strip())
                if level in SASS_LEVELS:
                    sass_level = level
                    type_out(f"{BOT_NAME}: Sass level set to {level}. Buckle up.")
                else:
                    type_out(f"{BOT_NAME}: Sass levels go from 1 to {len(SASS_LEVELS)}, babe.")
            except ValueError:
                type_out(f"{BOT_NAME}: That's not a number. Try 'sol sass 3'.")
            time.sleep(1)
            continue 

        if user_input.lower() in ["exit", "quit", "shutdown", "sol exit", "sol quit", "sol shutdown"]:
            type_out("Sol out!")
            time.sleep(2)
            break

        if user_input.lower() == "sol activate war mode":
            current_mode = "war"
            type_out(f"{BOT_NAME}: War mode activated. I am now in battle-ready mode.")
            time.sleep(2)
            continue
        elif user_input.lower() == "sol deactivate war mode":
            current_mode = "default"
            type_out(f"{BOT_NAME}: War mode deactivated. I am now in default mode.")
            time.sleep(2)
            continue

        if user_input.lower().startswith("remember"):
            fact = user_input.replace("remember", "").strip()
            memory['facts'].append(fact)
            save_memory(memory)
            type_out(f"{BOT_NAME}: I got you. It is saved!")
            time.sleep(2)
            continue

        canned = get_canned_response(user_input)
        if canned:
            type_out(f"{BOT_NAME}: {canned}\n")
            continue

        chat_history.append({"role": "user", "content": user_input})

        system_prompt = get_sass_personality(sass_level, current_mode, memory)

        response = ollama.chat(
            model=MODEL,
            messages=[{"role": "system", "content": system_prompt}, *chat_history]
        )

        answer = response["message"]["content"]
        type_out(f"\n{BOT_NAME}: {answer}")

        chat_history.append({"role": "assistant", "content": answer})

run_brain()