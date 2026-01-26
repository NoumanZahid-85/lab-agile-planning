from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

app = FastAPI()

# Details of Patient Pydentic Model
class Patient(BaseModel):
    id: Annotated[str, Field(..., description="The ID of the patient", example='P001')]
    name: Annotated[str, Field(..., min_length=3, max_length=50, description="The name of the patient", example='John Doe')]
    city: Annotated[str, Field(..., min_length=3, max_length=50, description="The city of the patient", example='New York')]
    age: Annotated[int, Field(..., gt=0, lt=100, description="The age of the patient", example=30)]
    gender: Annotated[Literal['male', 'female', 'other'], Field(..., description="The gender of the patient", example='male')]
    height: Annotated[float, Field(..., gt=0, lt=3, description="The height of the patient in meters", example=1.75)]
    weight: Annotated[float, Field(..., gt=0, strict=True, description="The weight of the patient in kilograms", example=70.0)]
    # Computed Field for BMI
    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)
    # Computed Field for Verdict
    @computed_field
    @property
    def verdict(self) -> Literal['Underweight', 'Normal', 'Overweight', 'Obeso']:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi >= 18.5 and self.bmi <= 24.9:
            return 'Normal'
        elif self.bmi >= 25 and self.bmi <= 29.9:
            return 'Overweight'
        else:
            return 'Obeso'

# Validate updated patient data before saving to file
class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female', 'other']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]
    
# Load Patient Data from patients.json file
def load_patients():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data

# Add new patient into patients.json file
def add_patient(patients: dict):
    with open('patients.json', 'w') as f:
        json.dump(patients, f, indent=4)

# Root Route
@app.get("/")
def root():
    return {"message": "Welcome to the Patient API"}

# About Route
@app.get("/about")
def about():
    return {"message": "This is a Patient API built with FastAPI and Pydantic"}

# Get All Patients Route
@app.get("/patients")
def get_patients():
    patients = load_patients()
    return {"patients": patients}

# Get Patient by ID Route (Path Parameter)
@app.get("/patients/{patient_id}")
def get_patient(patient_id: str):
    patients = load_patients()
    if patient_id in patients:
        return {"patient": patients[patient_id]}
    else:
        raise HTTPException(status_code=404, detail="Patient not found")

# Get Patients in a specific order Route (Query Parameter)
@app.get("/sort")
def sort_patients(sort_by: str = Query(..., alias="sort-by", description="The field to sort by weight, height, bmi.", example="weight"), order: str = Query("asc", description="The order to sort by ascending or descending")):
    patients = load_patients()
    patients_list = list(patients.values())    
    # Validate sort_by field
    valid_fields = ["weight", "height", "bmi"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid sort field. Must be one of: {', '.join(valid_fields)}")
    # Validate order
    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order. Must be 'asc' or 'desc'")
    
    if order == "desc":
        sorted_list = sorted(patients_list, key=lambda x: x[sort_by], reverse=True)
    else:
        sorted_list = sorted(patients_list, key=lambda x: x[sort_by])
    return {"sorted_patients": sorted_list}

# Create Patient Route
@app.post("/create")
def create_patient(patient: Patient): # Here patient is coming from pydantic model Patient and it is automatically validated by the pydantic model.
    # load all patients data
    patients = load_patients()
    # Check if patient id is already exists
    if patient.id in patients:
        raise HTTPException(status_code=400, detail="Patient ID already exists")
    # Add patient to the patients data, we use model_dump to convert pydentic model into python dictionary.
    patients[patient.id] = patient.model_dump(exclude='id')
    # Add/Save new patient in .json file 
    add_patient(patients)
    return JSONResponse(content={"message": "Patient created successfully"}, status_code=201) # 201 is the status code for new resource created.


# Update Patient Route
@app.put("/update/{patient_id}")
def update_patient(patient_id: str, patient_update: PatientUpdate):
    patients = load_patients()
    # Check if patient id is exists
    if patient_id not in patients:
        raise HTTPException(status_code=404, detail="Patient not found")
    # Get existing patient information
    existing_patient_info = patients[patient_id]
    # Update patient information with new data with only the fields that client provided
    updated_patient_info = patient_update.model_dump(exclude_unset=True)
    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value
    # Here comes the tricky part if we change the weight it only change it what abt bmi and verdict.
    existing_patient_info['id'] = patient_id
    patient_pydantic_object = Patient(**existing_patient_info)
    # Now convert pydantic object into dictionary
    existing_patient_info = patient_pydantic_object.model_dump(exclude='id')
    # Finally update in database 
    patients[patient_id] = existing_patient_info
    # Add/Save updated patient in .json file 
    add_patient(patients)
    return JSONResponse(content={"message": "Patient updated successfully"}, status_code=200) # 200 is the status code for successful operation.

# Delete Patient Route
@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: str):
    patients = load_patients()
    # Check if patient id is exists
    if patient_id not in patients:
        raise HTTPException(status_code=404, detail="Patient not found")
    # Delete patient from the patients data
    del patients[patient_id]
    # Add/Save deleted patient in .json file 
    add_patient(patients)
    return JSONResponse(content={"message": "Patient deleted successfully"}, status_code=200) # 200 is the status code for successful operation.