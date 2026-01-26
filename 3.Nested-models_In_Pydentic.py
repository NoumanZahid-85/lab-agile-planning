from pydantic import BaseModel, Field
from typing import Annotated
class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str
     
class Patient(BaseModel):
    name: str
    age: int
    gender: str
    address: Address
    favourite_color: Annotated[str, Field(default= None)]
    
address_dict = {"street": "123 Main St", "city": "Anytown", "state": "CA", "zip_code": "12345"}
address_data = Address(**address_dict)

patient_dict = {"name": "John Doe", "age": 30, "gender": "male", "address": address_dict}
patient_data = Patient(**patient_dict)

# 1
# model.dump() is used to convert the model to a dictionary
patient_dict = patient_data.model_dump()
print(patient_dict)
print(type(patient_dict))

# 2
# model_dump_json() is used to convert the model to a JSON string
patient_json = patient_data.model_dump_json()
print(patient_json)
print(type(patient_json))

# Play with include and exclude
patient_dict = patient_data.model_dump(include={"name", "age"}, exclude={"gender"})
print(patient_dict)
print(type(patient_dict))

# exclude_unset is used to exclude the fields that are not set as it exclude the favourite_color field, even not pick None value.
patient_dict = patient_data.model_dump(exclude_unset=True)
print(patient_dict)
print(type(patient_dict))