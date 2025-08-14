# Libraries

import numpy as np
import pandas as pd
import streamlit as st
import joblib


# Import  model

model = joblib.load('model.pkl')


# Making a GUI

st.title('MACHINE LEARNING MODEL')
st.header('MEDICAL INSURANCE CHARGE')

st.divider()

#  Making inputs

st.header('age')
age = st.number_input('note :- ' , min_value=15.0 , max_value=70.0 , step=1.0 )


st.header('sex')
sex = st.selectbox('' , ['female' , 'male'])


st.header('bmi')
bmi = st.number_input('' , min_value=14.0 , max_value=54.0 ,step=1.0 )


st.header('Childern')
children = st.number_input('' , min_value=0.0 , max_value=6.0 , step=1.0)


st.header('smoker')
smoker = st.selectbox('' , ['yes' , 'no'])


st.header('region')
region = st.selectbox('' , ['southeast' , 'southwest' , 'northwest' , 'northeast'])


#  Making a Input dataframe

input_data = pd.DataFrame([{
    'age' :age,
    'sex' :sex ,
    'bmi' :bmi, 
    'children' :children ,
    'smoker' :smoker,
    'region' :region
}])



# Making a Prediction Backend

if st.button('Predict'):

    st.balloons()

    predict = model.predict(input_data)[0]

    round_pred = np.round(predict , 2)

    st.success(f'The Charges of a Medical is **{round_pred}**')