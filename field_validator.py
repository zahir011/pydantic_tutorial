# Field validator is a function that can be used to provide additional validation 
# and metadata for fields in a Pydantic model. 
# It allows you to specify constraints such as minimum and maximum length, 
# default values, and descriptions for the fields in your model. 
# This can help ensure that the data being handled conforms to a specific structure and meets certain requirements.

# transformation is used to modify the input data before it is validated.

# Field Vlaidator operates in two modes: 1 is before validation and 2 is after validation.


from pydantic import BaseModel, ValidationError, EmailStr, HttpUrl, AnyUrl, Field, field_validator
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


    # Field validator for email field to ensure that the email address belongs to a specific domain:

    @field_validator('email')
    @classmethod
    def validate_email(cls, value):

        valid_domains = ['hdfc.com', 'icici.com', 'sbi.com']
        # abc#gmail.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError(f"Not a valid domain")
        
        return value
    

    # Transformation for name field to capitalize the first letter of each word in the name:

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    

    # Field validator for age field to ensure that the age is a positive number:
     
    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 120:
            return value
        else:
            raise ValueError("Age must be in between 0 and 120")

    

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


patent_info = {'name': 'zaheer', 'email': 'abc@hdfc.com', 'linkdin_url': 'https://www.linkedin.com/in/zaheer', 'age': 23, 'weight': 70.5, 'married': False, 'allergies': ['pollen', 'dust'], 
               'contact_details': {'phone': '1234567890'}}

patient1 = Patient(**patent_info)
   

insert_patient_data(patient1)