#For Type Validationone way is typehinting (ex= def examplefunc(name: str)) but it doesnt raise error, so we use pydantic for type and data validation

#ITS JUST LIKE TYPECSCRIPTS INTERFACE OR DECLARE

from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import Optional, Dict, List, Annotated
from fastapi import FastAPI, Path, HTTPException, Query
import json

app=FastAPI()
def load_data():
    with open('patients.json', 'r') as f:
        data=json.load(f)
    return data



class Patient(BaseModel):
    name:str
    age:int
    allergies: Optional[List[str]]=None  #this is how to make optional, none should be given mandatory
    married:False
    email: EmailStr
    weight:float = Field(gt=0) #To attach meta data and data validation
    contact_details: Optional[Dict[str, str]]=None

    #Field Validator
    #class ke nadar naya method wo method decorator ke sath hi use ho
    
    @field_validator('email') #decorator se initiate
    @classmethod

    def email_validator(cls, value):
        valid_domains=['hdfc.com', 'sbi.com']
        domain_name= value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        return value
    
    #Model VAlidator
    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age>60 and 'emergency not in model.contact_details':
            raise ValueError('Patients above age 60 should have emergency contact')
        return model
    
##Nested Model = Ek model ko dusre model ke andar as a field use karne lago to
class Address(BaseModel):
    city:str
    state:str
    pin:str

class Patient2(BaseModel):
    name:str
    gender:str
    age:int
    address:Address #that model got nested here

adress_dict={'city':'gurgaon', 'state':'haryana', 'pin': 122701}
adress1 =Address(**adress_dict)
patient_dict={'name':'tezash', 'gender':'male', 'age':19, 'address': Address}
patient1=Patient(**patient_dict)



patient_info={'name': 'tezash', 'age': 30, 'married':True, 'email':'hjjgj@gmail.com', }
patient1=Patient(**patient_info)

def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)


insert_patient_data(patient1)


##PUT DATA

class PatientUpdate(BaseModel):
    name:Annotated[Optional[str], Field(default=None)]
    city:Annotated[Optional[str], Field(default=None)]
    age:Annotated[Optional[int], Field(default=None)]

#Endpoint for put

@app.put('/edit/{patient_id}')
def update_patient(patient_id:str,patient_update:PatientUpdate):

    data= load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    existing_patient_info=data[patient_id]
    updated_patient_info=patient_update.model_dump(exclude_unset=True)

    for key,value in updated_patient_info.items():
        existing_patient_info[key]=value


    data[patient_id]

##DELETE

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id:str):
    #load data
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')

    del data[patient_id]
    #save_data(data)






