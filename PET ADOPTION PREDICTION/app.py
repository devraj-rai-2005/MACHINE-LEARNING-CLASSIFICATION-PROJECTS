#  Importing Libraries

import numpy as np
import pandas as pd
import streamlit as st
import joblib


# Importing Model

model = joblib.load('model.pkl')



# GUI

st.title('MACHINE LEARNING MODEL')
st.header('PET ADOPTION PREDICTION')


# Making a Inputs

st.header('PetType')
PetType= st.selectbox('Note' , ['Dog' , 'Cat' , 'Rabbit' , 'Bird'    ])




st.header('Breed')
Breed= st.selectbox('Note' , ['Rabbit' , 'Parakeet' , 'Siamese' , 'Persian'  , 'Labrador' ,  'Poodle' , 'Golden_Retriever'   ])





st.header('AgeMonths')
AgeMonths = st.number_input('Note' , min_value=1.0 , max_value=200.0 , step=10.0)





st.header('Color')
Color= st.selectbox('Note' , ['White' , 'Orange' , 'Gray' , 'Black'  , 'Brown' ])





st.header('Size')
Size= st.selectbox('Note' , ['Medium' , 'Small' , 'Large' ])




st.header('WeightKg')
WeightKg = st.number_input('Note' , min_value=0.0 , max_value=50.0 , step=1.0)




st.header('Vaccinated')
Vaccinated= st.selectbox('Note ;-  0 is yes and no is 1' , [0 , 1 ])





st.header('HealthCondition')
HealthCondition= st.selectbox('Note ;-  0 is Not , and Ok is 1' , [0 , 1 ])



st.header('TimeInShelterDays')
TimeInShelterDays = st.number_input('Note' , min_value=0.0 , max_value=100.0 , step=5.0)




st.header('AdoptionFee')
AdoptionFee = st.number_input('Note' , min_value=0.0 , max_value=1000.0 , step=50.0)




st.header('PreviousOwner')
PreviousOwner= st.selectbox('Note ;-  0 is No Owner  and Owner  is 1' , [0 , 1 ])



input_data = pd.DataFrame([{
    'PetType' :PetType,
    'Breed' :Breed , 
    'AgeMonths'  :AgeMonths , 
    'Color' :Color , 
    'Size' :Size , 
    'WeightKg' :WeightKg,
    'Vaccinated' :Vaccinated , 
    'HealthCondition' :HealthCondition ,
    'TimeInShelterDays' :TimeInShelterDays ,  
    'AdoptionFee' : AdoptionFee , 
    'PreviousOwner' : PreviousOwner
}])


if st.button('Predict the Addoption Status'):

    predict = model.predict(input_data)[0]

    result = {0 : 'Sorry! it is Not Adopted', 1 : 'Yahh! It is Adopted'}.get(predict)


    st.success(f'As seeing the Data my prediction is **{result}**')