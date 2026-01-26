from pydantic import BaseModel, Field, EmailStr, AnyUrl, field_validator, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

# field_validator is used to validate the custom fields validation
# Annotated is used to add metadata to the fields
# Field is used to add validation to the fields
# EmailStr is used to validate the email address
# AnyUrl is used to validate the social media url
# List is used to validate the list of strings
# Dict is used to validate the dictionary of strings
# Optional is used to validate the optional fields
# computed_field is used to compute the field value from the other fields

class Human(BaseModel):
    name: Annotated[str, Field(min_length=3, max_length=50)]
    gender: Annotated[str, Field(default="male", min_length=3, max_length=50)]
    email: EmailStr
    social_media_url: AnyUrl
    age: Annotated[int, Field(gt=0, lt=120)]
    height: Annotated[float, Field(gt=0, lt=3)]
    weight: Annotated[float, Field(gt=0, strict=True)]
    is_alive: Annotated[bool, Field(default=True)]
    children: Annotated[List[str], Field(default=[])]
    pets: Annotated[Optional[Dict[str, str]], Field(default=None)]
    body_count: Annotated[int, Field(gt=0, lt=1000)]
    
    # age_validator is used to validate the age of the user
    @field_validator('age', mode='before') # mode='before' is used to validate the age before the validation of the model
    @classmethod
    def age_validator(cls, age):
        if age < 18:
            raise ValueError('Not a valid User Age')
        return age
    
    # name_transformer is used to transform the name to uppercase
    @field_validator('name')
    @classmethod
    def name_transformer(cls, name):
        return name.upper()
    # email_validator is used to validate the business logic of email address
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['mezan.com', 'comsats.edu.pk']
        # value = nouman@mezan.com \\ kamran@comsats.edu.pk
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError(f'Not a valid User Email Address from {valid_domains}')
        return value
    
    # model_validator is used to validate the model after the validation of the fields
    # let there is validion logic if the person age is less then 30 then person must have a body count value > 3.
    @model_validator(mode='after')
    def body_count_validator(model):
        if model.age > 30 and model.body_count < 4:
            raise ValueError('You have no life')
        else:
            return model
    
    """ Computed Field Example. It is a property of the model.
    calculate_bmi is used to compute the bmi value from the weight and height "It is a property of the model """
    @computed_field
    @property
    def calculate_bmi(self) -> float:
        bmi = round(self.weight / (self.height ** 2), 2)
        return bmi
    
def add_human(human_data: Human):
    print(human_data.name)
    print(human_data.gender)
    print(human_data.email)
    print(human_data.social_media_url)
    print(human_data.age)
    print(human_data.height)
    print(human_data.weight)
    print(human_data.is_alive)
    print(human_data.children)
    print(human_data.pets)
    print("BMI: ", human_data.calculate_bmi)
human_data = {"name": "Nouman", "gender": "male", 'email': 'nouman@mezan.com', "social_media_url": 'https://www.linkedin.com/in/nouman', "age": 30, "height": 1.75, "weight": 70.0, 'is_alive': True, 'children': ['Ali', 'Ahmed'], 'body_count': 1}
validated_human_data = Human(**human_data)
add_human(validated_human_data)


def update_patient(human_data: Human):
    print(human_data.name)
    print(human_data.gender)
    print(human_data.email)
    print(human_data.social_media_url)
    print(human_data.age)
    print(human_data.height)
    print(human_data.weight)
    print(human_data.is_alive)
    print(human_data.children)
    print(human_data.pets) 
updated_soldier = {"name": "Ali", "gender": "male", 'email': 'ali@gmail.com', "social_media_url": 'https://www.linkedin.com/in/ali', "age": 19, "height": 1.75, "weight": 70.0, 'is_alive': True, 'children': ['Ali', 'Ahmed'], 'pets': {'dog': 'Tomy', 'cat': 'Whiskers'}}
validate_soldier = Human(**updated_soldier)
update_patient(validate_soldier)

