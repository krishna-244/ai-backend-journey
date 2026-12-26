# ==============================================================================
# 🛠️ WEEK 2, DAY 1 CAPSTONE (ZERO AI HELP!): Live Multi-Turn AI Chat CLI
# ==============================================================================
# Target Time: ~45–50 mins
#
# GOAL: Upgrade your Week 1 Day 3 `ConversationManager` class into a REAL live
# Dubai Real Estate AI Assistant running in your terminal — powered by Gemini
# via the `openai` SDK!
#
# PLAIN-ENGLISH SPECIFICATION:
#
# 1. SETUP:
#    - Load `GEMINI_API_KEY` and `DEFAULT_MODEL` from `.env` (fail fast if missing!).
#    - Create `OUTPUT_DIR = Path(__file__).parent / "output"` (`mkdir(exist_ok=True)`).
#    - Create `client = OpenAI(api_key=..., base_url="https://generativelanguage.googleapis.com/v1beta/openai/")`.
#

# 2. CLASS `LiveChatSession` (inspired by your Week 1 Day 3 `WindowedConversationManager`!):
#    - `__init__(self, client: OpenAI, system_prompt: str, model: str = "gemini-2.5-flash", max_messages: int = 8, temperature: float = 0.3)`:
#        - Stores all settings on `self.`
#        - `self.messages: list[dict] = []`
#        - `self.prompt_tokens = 0`, `self.completion_tokens = 0`, `self.total_tokens = 0`
#    - `_trim(self) -> None`:
#        - Drops oldest message with `self.messages.pop(0)` while `len(self.messages) > self.max_messages`.

#    - `send(self, user_text: str) -> str`:
#        - Cleans `user_text.strip()`; if empty, returns `""`.
#        - Builds full request list: `[{"role": "system", "content": self.system_prompt}] + self.messages + [{"role": "user", "content": clean_text}]`.
#        - Calls `self.client.chat.completions.create(...)` inside `try / except OpenAIError as err:`.
#        - On error: returns `f"[API ERROR] {err}"` and does NOT corrupt `self.messages`!
#        - On success:
#            - Appends user dict and assistant dict to `self.messages`, then calls `self._trim()`.
#            - Updates `self.prompt_tokens`, `self.completion_tokens`, and `self.total_tokens` from `response.usage`.
#            - Returns the assistant's reply text!

#    - `usage_summary(self) -> str`:
#        - Returns a neat f-string showing `prompt_tokens`, `completion_tokens`, `total_tokens` (with `:,`), and message count.

#    - `clear(self) -> None`:
#        - Resets `self.messages = []` (keeps token totals or resets them — your choice; print a confirmation!).
#    - `save_json(self, path: Path) -> None`:
#        - Saves `{"model": self.model, "total_tokens": self.total_tokens, "messages": self.messages}` with `indent=2, ensure_ascii=False`.
#
# 3. INTERACTIVE TERMINAL LOOP (`while True:` inside `main()`):
#    - Print a welcome banner showing available commands:
#      `/usage` (show token counts), `/clear` (wipe chat memory), `/save` (save to `output/chat_session.json`), `/quit` (exit).
#    - Read `user_input = input("\nYou: ").strip()`.
#    - Handle each slash command cleanly with `if / elif`.
#    - Otherwise call `reply = session.send(user_input)` and print `f"\nAI: {reply}"`!
#








# 4. TEST REAL MULTI-TURN MEMORY:
#    - Turn 1: "Hi, I'm Sara looking for a 2-bed apartment in Dubai Marina, budget AED 2.2M."
#    - Turn 2: "What area and budget did I mention?" (Verify it remembers!)
#    - Run `/usage`, `/save`, inspect `output/chat_session.json`, then `/quit`!
# ==============================================================================

import json
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

# 👇 WRITE YOUR LIVE AI CHAT CLI BELOW FROM SCRATCH 👇
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

load_dotenv(BASE_DIR/ ".env", override = True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
    raise RuntimeError(f"Please set a real GEMINI_API_KEY in {BASE_DIR / '.env'}!")


MODEL = os.getenv("DEFAULT_MODEL")
if not MODEL:
    raise RuntimeError(f"Please set DEFAULT_MODEL in {BASE_DIR / '.env'}!")

GEMINI_OPENAI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

client = OpenAI(api_key = GEMINI_API_KEY, base_url = GEMINI_OPENAI_BASE_URL)

class LiveChatSession :
    def __init__(self, client: OpenAI, system_prompt: str, model: str = "gemini-2.5-flash", max_messages: int = 8, temperature: float = 0.3):
        self.client = client
        self.system_prompt = system_prompt
        self.model = model
        self.max_messages = max_messages
        self.temperature = temperature
        self.messages:list[dict] = []
        self.prompt_tokens = 0
        self.completion_tokens = 0
        self.total_tokens = 0
    def _trim(self) -> None:
        while len(self.messages) > self.max_messages:
            self.messages.pop(0)

    def send(self, user_text: str) -> str:
        clean_text = user_text.strip()
        if not clean_text:
            return ""
        request_messages = [{"role": "system", "content": self.system_prompt}] + self.messages + [{"role": "user", "content": clean_text}]
        try:
            response = self.client.chat.completions.create(
            model = self.model,
            temperature = self.temperature,
            messages = request_messages,
        )

        except OpenAIError as err:
            return f"[API ERROR] {err}"

        reply = response.choices[0].message.content or ""
        self.messages.append({"role":"user", "content":clean_text})
        self.messages.append({"role":"assistant","content":reply})
        self._trim()

        if response.usage:
            self.prompt_tokens += response.usage.prompt_tokens
            self.completion_tokens += response.usage.completion_tokens
            self.total_tokens += response.usage.total_tokens

        return reply

    def usage_summary(self) ->str:
        return (
        f"Messages: {len(self.messages):,} | "
        f"Prompt tokens: {self.prompt_tokens:,} | "
        f"Completion Tokens: {self.completion_tokens:,} | "
        f"Total Tokens: {self.total_tokens:,} | "
    )

    def clear(self)-> None:
        self.messages = []
        self.total_tokens = 0
        print(f"All messages cleared and token counters reset to: {self.total_tokens}")

    def save_json(self, path:Path) ->None:
        data = {"model": self.model, 
            "total_tokens": self.total_tokens, 
            "messages": self.messages}
        with open(path,"w", encoding="utf-8") as f:
            json.dump(data,f, indent = 2, ensure_ascii = False)

def main():
    session = LiveChatSession(
        client = client,
        system_prompt="You are a Helpful assistant",
        model = MODEL,
    )
    print("="*60)
    print("Welcome to LiveChatSession!")
    print("Commands: /usage | /clear | /save | /quit")
    print("="*60)
    while True:
        try:
            user_input = input("\nYou: ").strip()
        except(KeyboardInterrupt):
            print("/n Exiting chat. Goodbuy!")
            break
        if not  user_input :
            continue

        if user_input == "/quit":
            print("Goodbye!")
            break
        elif user_input == "/usage":
            print(session.usage_summary())

        elif user_input =="/clear":
            session.clear()

        elif user_input == "/save":
            save_path = OUTPUT_DIR / "chat_session.json"
            session.save_json(save_path)
            print(f"Session saved to {save_path}")

        else:
            reply = session.send(user_input)
            print(f"\nAI: {reply}")

if __name__ == "__main__":
    main()