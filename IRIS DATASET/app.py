# Importing Libarires 

import numpy as np
import pandas as pd
import joblib 
import streamlit as st

# importing a model

model = joblib.load('model.pkl')


# Making inputs 

st.title('MACHINE LEARNING MODEL')
st.header('Iris Flower Dataset')

st.divider()

st.header('Input a Value from a Lab Report.')

# Making a Input Data


st.header('SepalLengthCm')
SepalLengthCm = st.number_input('Note :- Please Input a Value from Lab Report' , min_value= 4.0   , max_value=9.0  , step = 0.1 , value=5.0  )



st.header('SepalWidthCm')
SepalWidthCm = st.number_input('Note :- Please Input a Value from Lab Report' , min_value=1.0    , max_value= 5.0  , step = 0.1 , value= 3.0 )



st.header('PetalLengthCm')
PetalLengthCm = st.number_input('Note :- Please Input a Value from Lab Report'  , min_value=  0.0  , max_value= 8.0 , step = 0.1 , value= 4.0 )



st.header('PetalWidthCm')
PetalWidthCm = st.number_input('Note :- Please Input a Value from Lab Report' , min_value= 0.0    , max_value= 4.0 , step = 0.1 , value=2.0  )


#  Making a Input DataFrame

input_data = pd.DataFrame([{
    'SepalLengthCm'  : SepalLengthCm ,
    'SepalWidthCm'  :SepalWidthCm , 
    'PetalLengthCm'  :PetalLengthCm ,  
    'PetalWidthCm'  :PetalWidthCm
}])


# Making a Button for Predict and also we are making a Prediction System Backend.


if st.button('Predict'):
    predict = model.predict(input_data)[0]


    result = {0 : 'Iris_Setosa' , 1 : 'Iris_Versicolor'  , 2 : 'Iris_Virginica'}.get(predict)


    st.success(f'After Seeing you Lab Report for a Iris Flower, it is a **{result}** type.')