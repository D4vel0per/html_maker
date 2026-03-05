from openai import OpenAI
from data import Data
import os

class MicroAgent:
    client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )
    model = "model" # I need to ask for the model in question
    instructions: str
    context: list[dict[str, str]]

    def __init__(self, model: str, api_key: str, instructions_file: str | None = None):
        self.client = OpenAI(
            api_key=api_key
        )
        self.context = []
        self.model = model

        if instructions_file is not None:
            with open(instructions_file, "rb") as instructions:
                self.instructions = instructions.read().decode("utf-8")
        else:
            self.instructions = None

    def append_text(self, text: str):
        self.context += [
            {
                "role": "user",
                "content": text
            }
        ]

        print(self.context)

    def append_data(self, data: Data):
        files = data.upload_files(self.client)
        data_input = data.response_input(files=files)

        self.context += [data_input]

        print(self.context)

    def ask_agent(self, prompt: str|Data):
        if isinstance(prompt, str):
            self.append_text(prompt)
        elif isinstance(prompt, Data):
            self.append_data(prompt)
        else:
            raise ValueError("Prompt must be of type str or Data")

        response = self.client.responses.create(
            model=self.model,
            input=self.context,
            instructions=self.instructions,
        )

        self.context += response.output

        return response.output_text
    
    def create_html(self, prompt: str|Data):
        output_text = self.ask_agent(prompt)
        with open("output.html", "w") as output_file:
            output_file.write(output_text)

    def reset_context(self):
        self.context = []
        self.instructions = None
        self.model = "model"
        self.client = OpenAI(
        api_key=os.getenv("OPENAI_API_KEY")
    )