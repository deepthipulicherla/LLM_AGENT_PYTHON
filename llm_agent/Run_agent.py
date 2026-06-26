from .LLMAgent import LLM_Agent
from .MiistralModel import MistralModel



def run_agent():
    model = MistralModel("mistral")
    agent = LLM_Agent(model)

    print("LLM Agent Ready (type 'exit' to quit')")
    while True:
        msg = input("You: ")
        if msg.lower() == "exit":
            break

        reply = agent.ask(msg)
        print("Agent:", reply)

if __name__ == "__main__":
    run_agent()
