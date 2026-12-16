from pydantic import BaseModel

class PatientData(BaseModel):
    name: str
    age: int
def add_patient_data(patient: PatientData):
    print(patient.name)
    print(patient.age)
    print("Data added successfully to the database")
    
def update_patient_data(patient: PatientData):
    print(patient.name)
    print(patient.age)
    print("Data updated successfully in the database") 

patient_data = {"name": "venkat", "age": 25}
patient = PatientData(**patient_data)

add_patient_data(patient)
update_patient_data()
