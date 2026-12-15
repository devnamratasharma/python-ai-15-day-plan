from pydantic import BaseModel, field_validator,Field,ValidationError

class TicketSummary(BaseModel):
    title: str= Field(min_length=3)
    priority: str
    tags: list[str]
    confidence:float=  Field(ge=0, le=1)

    @field_validator("priority")
    @classmethod
    def check_priority(cls, value):
        value = value.lower()
        if value not in ["low", "medium", "high"]:
            raise ValueError("priority must be low, medium or high")
        return value
    

replies = [
    '{"title": "Login issue", "priority": "medium", "tags": ["login", "bug"], "confidence": 0.95}',

    '{"title": "Payment failure", "priority": "HIGH", "tags": ["payment", "error"], "confidence": 0.85}',

    '{"title": "App crashing", "priority": "high", "tags": ["crash"], "confidence": 1.5}',

    '{"title": "Profile update", "priority": "low", "confidence": 0.9}'
]
if __name__ == "__main__": 
    for i, reply in enumerate(replies, start=1):
        try:
            result= TicketSummary.model_validate_json(reply)
            print(f"Reply {i} OK: {result}")

        except ValidationError as error:
            print(f"Reply {i} Bad reply: {error}")
