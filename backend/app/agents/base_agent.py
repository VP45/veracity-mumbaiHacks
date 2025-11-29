from google.generativeai import GenerativeModel

class BaseADKAgent:
    def __init__(self, name, model="gemini-1.5-flash", tools=[], instruction=""):
        self.name = name
        self.model = GenerativeModel(
            model_name=model,
            tools=tools,
            system_instruction=f"You are the {name}. {instruction}"
        )
        self.chat = self.model.start_chat(enable_automatic_function_calling=True)

    async def run(self, prompt):
        print(f"🤖 [{self.name}] Processing...")
        try:
            response = self.chat.send_message(prompt)
            return response.text
        except Exception as e:
            return f"Agent Error: {str(e)}"