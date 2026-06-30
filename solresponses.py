# Sol premade responses

from random import random


def get_canned_response(user_input):
    """Checks for simple keyword matches before falling back to the AI."""
    if user_input.lower() in ["hello", "hi", "hey", "sol"]:
        return random.choice(SASSY_RESPONSES["response"])
    return None  # no canned match — let the AI handle it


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