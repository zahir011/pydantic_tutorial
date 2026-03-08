# Serializaiton is the process of converting a Python object into a format that can be easily stored or transmitted, 
# such as JSON or XML. Pydantic provides built-in support for serialization and deserialization of models, 
# making it easy to convert between Python objects and various data formats.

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



temp = patient1.model_dump(include=['name', 'gender'])     #  to get the dictionary representation of the model.

temp = patient1.model_dump(exclude=['email', 'age']) 

temp = patient1.model_dump(exclude={'address': {'pin'}})

# temp = patient1.model_dump_json()  # to get the json string representation of the model.
# temo = patient.model_dump(exclude_unset=True)  # to exclude the fields that are not set in the model.
# exlude unset is used to exclude the fields that are not set in the model. 
# It is useful when you want to serialize only the fields that are set in the model.

print(temp)

print(type(temp))