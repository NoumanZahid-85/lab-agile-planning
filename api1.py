from fastapi import FastAPI, Path, HTTPException, Query
import uvicorn
import json


app = FastAPI()

def load_patients():
    with open("patients.json", "r") as f:
        data = json.load(f)
    return data

@app.get("/")
def read_root():
    return {"message": "Welcome to the API"}

@app.get("/about")
def about():
    return {"message": "A fully functional API to mange your patients data"}

@app.get("/patients")
def get_patients():
    patients = load_patients()
    return {"patients": patients}


# Learn path parameters(they are necessary here they are used to get a specific patient by their ID)
@app.get("/patients/{patient_id}")
def get_patient(patient_id: str = Path(..., description="The ID of the patient", example="P001")):
    data = load_patients()
    if patient_id in data:
        return {"patient": data[patient_id]}
    else:
        raise HTTPException(status_code=404, detail="Patient not found")


# Learn query parameter(they are optional and used to filter, sort, or paginate data)
@app.get("/sort-patients")
def sort_patients(sort_by: str = Query(..., description="The field to sort by wight, height, bmi.", example="weight"), order: str = Query("asc", description="The order to sort by ascending or descending")):
    valid_fields = ["weight", "height", "bmi"]
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid field select from {valid_fields}")
    if order not in ["asc", "desc"]:
        raise HTTPException(status_code=400, detail="Invalid order select from asc or desc")
    
    data = load_patients()
    sorted_data = sorted(data.values(), key=lambda x: x[sort_by], reverse=order == "desc")
    
    sort_order = True if order == "desc" else False
    sorted_ordered = sorted(data.values(), key=lambda x: x[sort_by], reverse=sort_order)
    return {"sorted_patients": sorted_ordered} 






if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)