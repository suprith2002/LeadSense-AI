from dataclasses import dataclass

@dataclass
class LeadInput:
    name: str
    email: str
    message: str

@dataclass
class LeadOutput:
    lead_type: str
    action: str
    response: str