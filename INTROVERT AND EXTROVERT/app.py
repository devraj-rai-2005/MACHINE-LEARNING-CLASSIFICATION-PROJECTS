#  importing a libraries

import joblib 
import streamlit as st
import pandas as pd
import numpy as np

# Importing a model
model = joblib.load('model.pkl')


# Making a Graphics User's Interface

st.title('MACHINE LEARNING MODEL')
st.header('Extrovert And Introvert Analysing')

st.divider()

st.header('Select the Inputs and Check the your type')

st.divider()

# Making a inputs

# all are number input 

st.header('Time spent Alone')
Time_spent_Alone = st.number_input('Select a Value' , min_value=0.0, max_value=12.0 ,step=1.0 , value=5.0)


st.header('Friends circle size')
Friends_circle_size = st.number_input('Select a Value' , min_value=0.0, max_value=15.0 ,step=1.0 , value=6.0)


st.header('Post frequency')
Post_frequency = st.number_input('Select a Value' , min_value=0.0, max_value=10.0 ,step=1.0 , value=4.0)


# Now making a Input data from the inputs

input_data = pd.DataFrame([{
    'Time_spent_Alone' :Time_spent_Alone,
    'Friends_circle_size' : Friends_circle_size ,
    'Post_frequency' :Post_frequency
}])

# now we have to a  button which predict a value

if st.button('Predict'):
    predict = model.predict(input_data)[0]

    result = {0: 'Extrovert' , 1 : 'Introvert'}.get(predict)

    st.success(f'As Per Data you are **{result}**') 