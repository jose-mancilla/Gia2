
from pydantic import BaseModel
class PatientData (BaseModel):
    N: int
    P:int
    K: int 
    temperature: int 
    humiditi: int 
    ph: int 
    rainfall: float 
    