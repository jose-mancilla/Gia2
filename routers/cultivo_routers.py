from fastapi import APIRouter 
from esquemas.cultivo_esquemas import PatientData
from servicios.cultivo_servicio import cultivo_predicioon

router = APIRouter()

@router.post ("/predict")
async def patient_predict(data: PatientData):
    print("patient data ", data.ph)

    prediction = cultivo_predicioon(data)


    return {"prediction":prediction}