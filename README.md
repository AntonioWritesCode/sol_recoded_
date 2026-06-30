Sol v0.1.1 — "Sometimes Offers Logic"
Release date: TBD
✨ New Features

Sass Meter — Sol now has adjustable sass levels, giving her a warm, bubbly personality with just the right amount of attitude. Tune her tone in real time with sol sass <level> to dial it up or down depending on your mood.
War Mode — Toggle a battle-ready personality shift with sol activate war mode / sol deactivate war mode, switching Sol into a more tactical, focused persona.
Persistent Memory — Sol remembers your name and saved facts across sessions via memory.json. Use remember <fact> to teach her something new.
Canned Greetings — Lightweight keyword matching for common greetings (hi, hello, hey, etc.) so Sol responds instantly without needing a full model round-trip.
ASCII Boot Banner — A retro typewriter-style intro animation on startup, because first impressions matter.

🛠 Under the Hood

Built on top of ollama using the llama3.1 model.
Modular personality system separating default and war-mode prompts (SYSTEM_PERSONALITY, War_Tactics).
Sass levels externalized to solsass.py for easy tuning and expansion.

⚠️ Known Issues

get_sass_personality() only returns a value when current_mode == "war" — in default mode it currently returns None, which will break the chat call. Worth a fix before tagging a stable release.
get_canned_response() calls random.choice(), but random is imported lower in the file, after it's defined — works fine at runtime since the import happens before first use, but worth moving the import to the top for clarity.
No error handling around the ollama.chat() call if the model isn't running or available.

📋 Notes
This is an early build — Sol's personality and feature set are expected to evolve quickly across the v0.1.x series.
