import pickle

import numpy as np
from esquemas.cultivo_esquemas import PatientData

with open('RFCultivov132.pkl','rb') as file:
    RF_model2 = pickle.load(file)
    
labels= ["Cactus","Arroz"]

def cultivo_predicioon(data: PatientData):

    xin = np.array([
        data.N, 
        data.P,
        data.K, 
        data.temperature, 
        data.humiditi, 
        data.ph, 
        data.rainfall,
        
    ]).reshape(1,7)

    prediction = RF_model2.predict(xin)

    print("prediccion: ", prediction)    

    return prediction[0]