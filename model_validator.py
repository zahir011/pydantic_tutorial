# model validator is used to validate the data in a Pydantic model. 
# It allows you to define custom validation logic for the fields in your model, 
# as well as transformations that can be applied to the input data before it is validated. 
# This can help ensure that the data being handled conforms to a specific structure and meets certain requirements.

from xml.parsers.expat import model

from pydantic import BaseModel, ValidationError, EmailStr, HttpUrl, AnyUrl, Field, field_validator, model_validator
from typing import List, Optional, Dict, Annotated

from pydantic_tutorial import insert_patient_data

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: float
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]


    # model validator to ensure that the weight is a positive number and less than 500:
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency_contact' not in model.contact_details:
            raise ValueError("Emergency contact is required for patients above 60 years old")
        return model



def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)





patent_info = {'name': 'zaheer', 'email': 'abc@hdfc.com', 'linkdin_url': 'https://www.linkedin.com/in/zaheer', 'age': 65, 'weight': 70.5, 'married': False, 'allergies': ['pollen', 'dust'], 
               'contact_details': {'phone': '1234567890', 'emergency_contact': '9876543210'}}

patient1 = Patient(**patent_info)
   


insert_patient_data(patient1)