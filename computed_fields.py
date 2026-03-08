# computed fields are used to calculate values based on other fields in the model. 
# They are defined using the @computed_field decorator and can be accessed like regular attributes.
# Computed fields can be useful for deriving values that are not explicitly 
# stored in the model but can be calculated from existing data.


from pydantic import BaseModel, ValidationError, EmailStr, HttpUrl, AnyUrl, Field, field_validator, computed_field
from typing import List, Optional, Dict, Annotated

from pydantic_tutorial import insert_patient_data

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: float
    weight: float   # kgs
    height: float     # meters
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]


    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print('BMI:', patient.calculate_bmi)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


patent_info = {'name': 'zaheer', 'email': 'abc@hdfc.com', 'linkdin_url': 'https://www.linkedin.com/in/zaheer', 'age': 23, 'weight': 70.5, 'height': 1.75, 
               'married': False, 'allergies': ['pollen', 'dust'], 
               'contact_details': {'phone': '1234567890'}}

patient1 = Patient(**patent_info)
   

insert_patient_data(patient1)