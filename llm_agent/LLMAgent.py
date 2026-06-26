class LLM_Agent:
    def __init__(self, model):
        self.model = model

    def ask(self, user_message):
        return self.model.send(user_message)
