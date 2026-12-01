from google import genai
import conf

client = genai.Client(api_key="GEMINI_API_KEY")

MODEL = "gemini-3.5-flash"  # Or your preferred model supporting interactions

# history = []  # list of {"role": ..., "content": ...}, grows with every turn


# def ask(question: str, system: str = "You are a concise assistant.") -> str:
#   history.append({"role": "user", "content": question})

#   interaction = client.interactions.create(
#       model=MODEL,
#       input=history,  # send EVERYTHING so far
#       system_instruction=system,
#       store=False,  # do not keep this conversation on Google's servers
#   )

#   answer = interaction.output_text
#   history.append({"role": "model", "content": answer})
#   return answer


# print(ask("My name is Prudvi and I teach Agentic AI."))
# print(ask("What is my name and what do I teach?"))
# print("Messages in history:", len(history))


# A small helper that remembers the last id for you (this replaces client.chats.create)
class InteractionChat:
    def __init__(self, model, system_instruction=None, generation_config=None):
        self.model = model
        self.system = system_instruction
        self.config = generation_config
        self.last_id = None

    def send(self, text):
        result = client.interactions.create(
            model=self.model,
            input=text,
            system_instruction=self.system,
            # generation_config=self.config,
            previous_interaction_id=self.last_id,
        )
        self.last_id = result.id
        return result.output_text

chat = InteractionChat(MODEL, system_instruction="You are a concise assistant.")
print(chat.send("My name is Prudvi and I teach Agentic AI."))
print(chat.send("What is my name and what do I teach?"))  # works because the server kept the history