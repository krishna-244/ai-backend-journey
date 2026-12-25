# ==============================================================================
# 🛠️ DAY 3 CAPSTONE BUILD (ZERO AI HELP!): ConversationManager Class
# ==============================================================================
# Target Time: ~45 mins
# Rules: Build both classes yourself using README.md + terminal errors!
#
# PLAIN-ENGLISH SPECIFICATION:
# Every AI chatbot backend needs a class that safely manages conversation history,
# estimates token usage, rejects blank inputs, and formats messages for LLM APIs.
#
import copy
# ------------------------------------------------------------------------------
# CLASS 1: `ConversationManager`
# ------------------------------------------------------------------------------
# 1. `__init__(self, system_prompt, model="gemini-2.5-flash")`:
#    - Store `self.system_prompt = system_prompt.strip()`
#    - Store `self.model = model`
#    - Create an empty list `self.messages = []` (unique per conversation!)
#    - Set `self.total_tokens = 0`
#
class ConversationManager:
    def __init__(self, system_prompt, model="gemini-2.5-flash"):
        self.system_prompt = system_prompt.strip()
        self.model = model
        self.messages = []
        self.total_tokens = 0
# 2. Helper method `_estimate_tokens(self, text)`:
#    - Estimate token count using: `max(1, len(text) // 4)` (returns at least 1).
#
    def _estimate_tokens(self, text):
    
        return max(1,len(text)//4)
# 3. `add_user_message(self, text)`:
#    - Clean `clean_text = text.strip()`.
#    - If `clean_text` is empty (`not clean_text`), return `False` (do NOT append or count tokens).
#    - Append `{"role": "user", "content": clean_text}` to `self.messages`.
#    - Add `self._estimate_tokens(clean_text)` to `self.total_tokens`.
#    - Return `True`.
#
    def add_user_message(self, text):
        clean_text = text.strip()
        if not clean_text:
            return False
        self.messages.append({"role": "user", "content": clean_text})
        self.total_tokens += self._estimate_tokens(clean_text)
        return True

# 4. `add_assistant_message(self, text)`:
#    - Exact same steps as `add_user_message`, except `"role"` is `"assistant"`.
#
    def add_assistant_message(self, text):
        clean_text = text.strip()
        if not clean_text:
            return False
        self.messages.append({"role": "assistant", "content": clean_text})
        self.total_tokens += self._estimate_tokens(clean_text)
        return True
        
# 5. `get_payload(self)`:
#    - Returns a dictionary shaped for AI API calls:
    #  {
    #      "model": self.model,
    #      "messages": [{"role": "system", "content": self.system_prompt}] + copy.deepcopy(self.messages),
    #  }
#    - (Using `copy.deepcopy` ensures outside edits to the returned payload NEVER corrupt `self.messages`!)
#
    def get_payload(self):
        return      {
            "model" : self.model,
            "messages" : [{"role":"system", "content" : self.system_prompt}] + copy.deepcopy(self.messages)
        }
# 6. `get_user_messages(self)`:
#    - Use a list comprehension to return ONLY the `"content"` strings where `msg["role"] == "user"`.
#
    def get_user_messages(self):
        return [msg["content"] for msg in self.messages if msg["role"] == "user"]
# 7. `format_transcript(self)`:
#    - Build a list of lines formatted as `f"{msg['role'].upper()}: {msg['content']}"`
#    - Join them with `"\n"` and return that string.
#    - Example: `"USER: Hi\nASSISTANT: Hello!"`
#
    def format_transcript(self):
        lines = [f"{msg["role"].upper()}: {msg["content"]}" for msg in self.messages]
        return  "\n".join(lines)
# 8. `clear(self)`:
#    - Reset `self.messages = []` and `self.total_tokens = 0` (keep `system_prompt` and `model`!).
#
    def clear(self):
        self.messages = []
        self.total_tokens = 0

# 9. `__len__(self)`: returns `len(self.messages)`.
    def __len__(self):
        return len(self.messages)
# 10. `__str__(self)`: returns `f"ConversationManager(model='{self.model}', messages={len(self.messages)},
#  tokens={self.total_tokens})"`.
#
    def __str__(self):
        return f"ConversationManager(model='{self.model}', messages={len(self.messages)}, tokens={self.total_tokens})"
# ------------------------------------------------------------------------------
# CLASS 2: `WindowedConversationManager(ConversationManager)`
# ------------------------------------------------------------------------------
# Keeps ONLY the latest `max_messages` user/assistant messages so long chats
# don't blow up token budgets! (The system prompt is ALWAYS kept in `get_payload()`!)
#
# 1. `__init__(self, system_prompt, max_messages=4, model="gemini-2.5-flash")`:
#    - Call `super().__init__(system_prompt, model)`
#    - Save `self.max_messages = max_messages`
#
class WindowedConversationManager(ConversationManager):
    def __init__(self, system_prompt, max_messages=4, model="gemini-2.5-flash"):
        super().__init__(system_prompt,model)
        self.max_messages = max_messages

# 2. Helper method `_trim(self)`:
#    - While `len(self.messages) > self.max_messages`:
#        remove the oldest message using `self.messages.pop(0)`.
#    - Note: `self.total_tokens` tracks total lifetime tokens added in this session,
#      so do NOT subtract tokens when `_trim()` removes old messages.
#
    def _trim(self):
        while len(self.messages) > self.max_messages:
            self.messages.pop(0)

# 3. Override `add_user_message(self, text)`:
#    - Call `added = super().add_user_message(text)`
#    - Call `self._trim()`
#    - Return `added`.
#
    def add_user_message(self, text):
        added = super().add_user_message(text)
        self._trim()
        return added
# 4. Override `add_assistant_message(self, text)`:
#    - Call `added = super().add_assistant_message(text)`
#    - Call `self._trim()`
#    - Return `added`.
# ==============================================================================
    def add_assistant_message(self, text):
        added = super().add_assistant_message(text)
        self._trim()
        return added


# 👇 WRITE BOTH CLASSES BELOW FROM SCRATCH 👇


# VERIFY (Uncomment when both classes are complete!):
chat = ConversationManager("  You are a Dubai real estate assistant. ")
assert chat.add_user_message("   ") is False
assert chat.add_user_message("Hi") is True
assert chat.add_assistant_message("Hello, how can I help?") is True
assert len(chat) == 2
assert chat.total_tokens == 6  # max(1, 2 // 4) + max(1, 22 // 4) == 1 + 5
assert chat.get_user_messages() == ["Hi"]
assert chat.format_transcript() == "USER: Hi\nASSISTANT: Hello, how can I help?"
payload = chat.get_payload()
assert payload["model"] == "gemini-2.5-flash"
assert payload["messages"][0]["role"] == "system"
payload["messages"][1]["content"] = "HACKED"
assert chat.messages[0]["content"] == "Hi"  # Must remain safe thanks to deepcopy!
assert str(chat) == "ConversationManager(model='gemini-2.5-flash', messages=2, tokens=6)"
chat.clear()
assert len(chat) == 0 and chat.total_tokens == 0

windowed = WindowedConversationManager("Sales coach.", max_messages=3)
assert isinstance(windowed, ConversationManager) is True
windowed.add_user_message("m1")
windowed.add_assistant_message("m2")
windowed.add_user_message("m3")
windowed.add_assistant_message("m4")
assert len(windowed) == 3
assert windowed.messages[0]["content"] == "m2"
assert windowed.get_payload()["messages"][0]["role"] == "system"
assert len(windowed.get_payload()["messages"]) == 4  # 1 system + 3 recent
print("all test assertions are passed")

