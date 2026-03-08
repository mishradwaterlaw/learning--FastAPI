from fastapi import FastAPI, Path, HTTPException, Query
import json

app= FastAPI()

def load_data():
    with open('patients.json', 'r') as f:
        data=json.load(f)
    return data

@app.get("/")
def hello():
    return {'message': 'Patient Management system API'}

@app.get('/about')
def about():
    return{'message': 'A fully functional API to manage your patient records'}

@app.get('/view')
def view():
    data=load_data()
    return data


#Path and Query Params

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str =Path(..., description='ID of patient in DB')):
    data=load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail='patient not found')


@app.get('/sort')
def sort_patients(sort_by:str=Query(...,description='Sort on basis of height, weight' ), order: str=Query('asc', description='sort in ascending or desecnding')):
    valid_fields=['height', 'weight']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f"Invalid field, select from {valid_fields}")
    
    if order not in['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order selected')

    sorted_order= True if order=='desc' else False

    data=load_data()
    sorted_data=sorted(data.values(), key=lambda x: x.get(sort_by,0), reverse=False)
    return sorted_data

    
