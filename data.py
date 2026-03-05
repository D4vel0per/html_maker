from io import BytesIO
from openai import OpenAI
from openai.types import FileObject

class Data:
    files: list[BytesIO]
    description: str
    def __init__(self, description: str):
        self.files = []
        self.description = description

    def append_file(self, file_bytes: bytes):
        self.files.append(BytesIO(file_bytes))
    
    def response_input(self, files: list[FileObject]):
        content = []

        for file in files:
            content.append({
                "type": "input_file",
                "file_id": file.id
            })

        content.append({ 
            "type": "input_text", 
            "text": self.description
        })

        input = {
                "role": "user",
                "content": content
        }
        return input
    
    def upload_files(self, client: OpenAI):
        files: list[FileObject] = []
        for file in self.files:
            f = client.files.create(
                file=file.read(),
                purpose="user_data"
            )
            files.append(f)
        return files