from pydantic import BaseModel, ValidationError, EmailStr, HttpUrl, AnyUrl, Field
from typing import List, Optional, Dict, Annotated



    # Pydantic is a data validation and settings management library for Python.
    #  It allows you to define data models using Python classes and provides automatic
    #  validation and parsing of input data.
    #  Pydantic is often used in web development, data processing, and any
    #  situation where you need to ensure that the data 
    # being handled conforms to a specific structure.
    # Pydantic models are defined as subclasses of the BaseModel class.
    #  You can specify the fields of the model using type annotations, and Pydantic
    #  will automatically validate the data when you
    # create an instance of the model. If the data does not conform to the specified types,
    #  Pydantic will raise a ValidationError.
    # pydantic also supports features like default values, optional fields, and complex data structures 
    # such as lists and dictionaries.
    # Pydantic provide you built in data types like EmailStr, 
    # HttpUrl, etc. which can be used to validate specific types of data.
    # Fiels Function is used to provide additional validation and metadata for fields in a Pydantic model.




class Patient(BaseModel):
    name: Annotated[str, Field(..., min_length=2, max_length=50, title='Patient Name', 
                               description='The name of the patient', example=['John Doe','Zahir'])]                          # name field is defined with a default value of an empty string and validation constraints that ensure the length of the name is between 2 and 50 characters
    email: EmailStr                                                                       # email field is defined using the EmailStr type, which ensures that the value provided is a valid email address
    linkdin_url: AnyUrl                                                                    # linkdin_url is an optional field that can be a valid URL or None
    age: Annotated[float, Field(gt=0, lt=120, strict=True)]                                                # age field is defined with a default value of 0 and a validation constraint that ensures the value is greater than 0 and less than 120
    weight: float = Field(..., gt=0)                                                 # weight field is defined with a default value of 0 and a validation constraint that ensures the value is greater than 0
    married: Annotated[bool, Field(default=None, description="Whether the patient is married or not")]                                                      # Default value for married is set to False
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]                         # allergies is an optional field that can be a list of strings or None
    contact_details: Dict[str, str]                                                    # contact_details is a dictionary that maps string keys to string values

def insert_patient_data(patient: Patient):

    print(patient.name)
    print(patient.email)
    print(patient.age)
    print(patient.weight)
    print(patient.married)
    print(patient.allergies)
    print(patient.contact_details)


patent_info = {'name': 'zaheer', 'email': 'abc@gmail.com', 'linkdin_url': 'https://www.linkedin.com/in/zaheer', 'age': 23, 'weight': 70.5, 'married': False, 'allergies': ['pollen', 'dust'], 
               'contact_details': {'phone': '1234567890'}}

patient1 = Patient(**patent_info)
   


insert_patient_data(patient1)