from dataclasses import dataclass, field
from enum import Enum
import json

class Role(Enum):
    USER="user"
    ASSISTANT="assistant"
    TOOL="tool"

@dataclass
class Message:
    role:Role
    content:str

@dataclass
class Conversation:
     messages: list[Message] = field(default_factory=list)

     def add(self, role, content):
           message = Message(role, content)
           self.messages.append(message)

     def last(self, n):
           return  self.messages[-n:]
     
     def to_list(self):
            return [
            {
                "role": m.role.value,
                "content": m.content
            }
            for m in self.messages
            ] 
     def save_json(self,path):

            with open(path, "w") as f:
                json.dump(self.to_list(), f, indent=2)     
          



if __name__ == "__main__":
    chat=Conversation()
    chat.add(Role.USER, "Hi")
    chat.add(Role.ASSISTANT, "Hello! How can I help?")
    chat.save_json("days/day07/chat.json")