# importing a libraries 

import numpy as np
import pandas as pd
import streamlit as st
import joblib


# Importing Model

model = joblib.load('model.pkl')

# Making GUI (Graphics User Interface)

st.title('MACHINE LEARNING MODEL')
st.header('TITANIC DATASET')

st.divider()

st.header('FILL THE FORM AND CHECK THE PASSENGER IS ALIVE OR NOT')

st.divider()

# Making Inputs 


st.header('PassengerId')
PassengerId = st.number_input('Note :- Select the Option' , min_value=0.0 , max_value=900.0 , step=1.0 , value=450.0)



st.header('Pclass')
Pclass = st.number_input('Note :- Select the Option' , min_value=0.0 , max_value=5.0 , step=0.1 , value=2.0)



st.header('Sex')
Sex = st.selectbox('Note :- Select the Option' , ['Male' , 'female'])




st.header('Age')
Age = st.number_input('Note :- Select the Option' , min_value=0.0 , max_value=90.0 , step=1.0 , value=50.0)




st.header('Embarked')
Embarked = st.selectbox('Note :- Select the Option' , ['S' , 'C' , 'Q'])



# Input data from Inputs

input_data = pd.DataFrame([{
    'PassengerId' : PassengerId,
    'Pclass' :Pclass,
    'Sex' :Sex,
    'Age' :Age,
    'Embarked'  :Embarked
}])



# Making a Prediction Through input data and also making

if st.button('Predict'):

    predict = model.predict(input_data)[0]

    result = {0 : 'Sorry! It is no more' , 1 : 'Yep! It Survived'}.get(predict)

    st.success(f'After Seeing the Details of a Passenger, The Prediction is **{result}**')