class ConversationMemory:
    def __init__(self, system_prompt: str):
        self.system_prompt = system_prompt
        self.history = []

    def add_user_message(self, text: str):
        self.history.append({"role": "user", "content": text})
        self._trim()

    def add_assistant_message(self, text: str):
        self.history.append({"role": "assistant", "content": text})
        self._trim()

    def get_messages(self):
        return [{"role": "system", "content": self.system_prompt}] + self.history

    def _trim(self, max_turns: int = 4):
        """
        Keep only last N messages (2 user + 2 assistant turns default)
        Prevent token explosion and latency spikes.
        """
        if len(self.history) > max_turns:
            self.history = self.history[-max_turns:]