# Importing Libraries

import joblib
import numpy as np
import pandas as pd
import streamlit as st

# Importing a Model

model = joblib.load('f_model.pkl')

# Now Making a User Interface

st.title('Supervised Classification Machine Learning Model')
st.header('Car Evaluation Model')

# Making a Inputs for a streamit showing and also we have make a number input for a non encoding column and using a selectbox for a str (encoding).

st.header('vhigh')
vhigh = st.selectbox('Select value of a vhigh' , ['high' , 'low' , 'med' ,'vhigh'])


st.header('small')
small = st.selectbox('Select the value of a small' , ['big' ,'med' ,'small'])


st.header('low')
low = st.selectbox('Select the Value of a low' , ['high' ,'low' , 'med'])


st.header('vhigh_1')
vhigh_1 = st.selectbox('Select the value of a vhigh_1', ['high' , 'low' ,'med' ,'vhigh'])


st.header('two')
two = st.number_input('Select a value for two' ,min_value=2.0 ,  max_value=5.0 , step=0.1 , value=3.0 )


st.header('two_1')
two_1 = st.number_input('Select a value for two_1' , min_value=2.0 , value=2.5 , max_value=4.0 , step=0.1)


# Now Making a Dataframe for a Inputs for a Prediction input Data

input_data = pd.DataFrame([{
    'vhigh' : vhigh,
    'small' : small,
    'low' : low,
    'vhigh_1' : vhigh_1,
    'two' : two,
    'two_1' : two_1
}])

# Making a Prediction Button

if st.button('Predict'):
    predict = model.predict(input_data)[0]
    result = {0 :'Accurate' , 1 :'Good' , 2 :'Unaccurate', 3 :'Verry_Good'}.get(predict)

    st.success(f'The Condition of a Car Evaluation is **{result}**')