from data import Data
from agent import MicroAgent
import os

micro_agent = MicroAgent(
    model="model", # I need to ask for the model in question
    api_key=os.getenv("OPENAI_API_KEY"),
    instructions_file="prompt.txt"
)

def load_data(path: str, description: str):
    data = Data(description=description)
    paths: list[str] = []

    if not os.path.exists(path):
        raise FileNotFoundError(f"File or folder not found: {path}")
    
    if os.path.isdir(path):
        paths = os.listdir(path=path)
    else:
        paths = [path]

    for filename in paths:
        file_path = os.path.join(path, filename)
        if os.path.isfile(file_path):
            with open(file_path, "rb") as file:
                file_bytes = file.read()
                data.append_file(file_bytes=file_bytes)
        
    return data
    
if __name__ == "__main__":

    description = ""
    with open("user_input.txt", "r") as user_input:
        description = user_input.read()

    data = load_data("files", description)

    micro_agent.ask_agent(data)