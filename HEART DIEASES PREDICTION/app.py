# Importing Libraries

import numpy as np
import pandas as pd
import streamlit as st
import joblib

# Import Model

model = joblib.load('model.pkl')

# Making a Graphics user Interface

st.title('MACHINE LEARNING MODEL')
st.header('Heart Dieases Prediction')

st.divider()

st.header('Fill the Inputs from Your Report')

#  Making  a Inputs.

st.header('cp')
cp = st.number_input('Select the Value' , min_value=0.0 , max_value=4.0 , step=0.1  , value=2.0)


st.header('thalach')
thalach = st.number_input('Select the Value' , min_value=70.0 , max_value=203.0 , step=0.1  , value=154.0)


st.header('oldpeak')
oldpeak = st.number_input('Select the Value' , min_value=0.0 , max_value=7.0 , step=0.1  , value=3.0)


st.header('ca')
ca = st.number_input('Select the Value' , min_value=0.0 , max_value=5.0 , step=0.1  , value=2.0)



# Making a Dataframe from a inputs 

input_data  = pd.DataFrame([{
    'cp' :cp,
    'thalach' : thalach,
    'oldpeak' : oldpeak , 
    'ca' : ca
}])



# Making a Button for Predict

if st.button('Predict'):
    predict = model.predict(input_data)[0]
    result = {0 : 'Negative' , 1 : 'Positive'}.get(predict)
    st.success(f'As per the Data Your Heart Dieases Results are **{result}**')
