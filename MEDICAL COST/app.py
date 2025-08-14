#  Importing Libraries 

import numpy as np
import pandas as pd
import joblib
import streamlit as st


#  making GUI

st.title('MEDICAL COST MODEL PREDCITION')

st.header('MACHINE LEARNING MODEL')

# Importing Model

model = joblib.load('model.pkl')


# making Inputs

st.header('age')
age = st.number_input('Note :- ' , min_value=18 , max_value=64 , step=1 , value=30)


st.header('sex')
sex = st.selectbox('note: ' , ['female' , 'male'])



st.header('bmi')
bmi = st.number_input('Note :- ' , min_value= 15.96 , max_value= 53.13 , step=1.0 , value= 30.66)



st.header('children')
children = st.selectbox('Note' , [0, 1, 2,3,4,5])



st.header('smoker')
smoker = st.selectbox('Note' , ['yes' , 'no'])



st.header('region')
region =  st.selectbox('Note' , ['southeast' , 'southwest' , 'northwest' ,'northeast'])



#  Making a Dataframe for a Regression

input_data = pd.DataFrame([{
    'age' :age ,
    'sex' :sex,
    'bmi' :bmi ,
    'children' :children ,
    'smoker' : smoker ,
    'region' :region
}])


#  Making a Input Data

if st.button('Predict The Medical Charge'):
    predict = model.predict(input_data)[0]

    prediction = np.round(predict , 2)

    st.success(f'The Approximate Medical Charge is **{prediction}**')