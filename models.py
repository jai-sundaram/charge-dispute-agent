from pydantic import BaseModel
from enum import Enum 

class DisputeType(str, Enum):
    UNAUTHORIZED = "Unauthorized Charge"
    DUPLICATE = "Duplicate Charge"
    INCORRECT_AMOUNT = "Incorrect Amount"
    UNRECOGNIZED = "Unrecognized Charge"
    
class Dispute(BaseModel):
    merchant: str
    amount: float 
    date: str 
    dispute_type: DisputeType
