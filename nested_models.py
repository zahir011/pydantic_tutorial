from pydantic import BaseModel, ValidationError, EmailStr, HttpUrl, AnyUrl, Field, field_validator, computed_field
from typing import List, Optional, Dict, Annotated


class Address(BaseModel):
    city: str
    state: str
    pin: str

class patient(BaseModel):
    name: str
    email: EmailStr
    age: float
    gender: str
    address: Address

Address_dict = {'city': 'waziristan', 'state': 'Peshawar', 'pin': '250000'}

adress1 = Address(**Address_dict)


patient_dict = {'name': 'zaheer', 'email': 'abc@gmail.com', 'age': 23, 'gender': 'male', 'address': adress1} 

patient1 = patient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.address.city)
print(patient1.address.state)
print(patient1.address.pin)