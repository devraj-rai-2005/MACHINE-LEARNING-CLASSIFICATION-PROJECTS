import joblib
import numpy as np
import pandas as pd
import streamlit as st

#  importing model

model = joblib.load('model.pkl')


#  User Interface

st.title('MACHINE LEARNING MODEL')
st.header('Diabetes Dataset')

st.divider()

st.header('Fill you Report for check the Diabetes')


# Making inputs for value

st.header('Pregnancies')
Pregnancies = st.number_input('Input your Value' , min_value=0.0  , max_value= 18.0 , step= 0.1 , value= 9.0 )



st.header('Glucose')
Glucose = st.number_input('Input your Value' , min_value=0.0  , max_value=200.0  , step=0.1  , value= 100.0 )



st.header('BloodPressure')
BloodPressure = st.number_input('Input your Value' , min_value=0.0 , max_value= 123.0 , step=0.1  , value=65.0  )



st.header('SkinThickness')
SkinThickness = st.number_input('Input your Value' , min_value=0.0  , max_value=100.0  , step=0.1  , value=40.0  )



st.header('Insulin')
Insulin = st.number_input('Input your Value' , min_value= 0.0 , max_value= 847.0 , step=0.1  , value= 500.0 )



st.header('BMI')
BMI= st.number_input('Input your Value' , min_value=0.0  , max_value=69.0 , step=0.1  , value=40.0  )




st.header('DiabetesPedigreeFunction')
DiabetesPedigreeFunction	 = st.number_input('Input your Value' , min_value=0.0  , max_value= 3.0 , step=0.1  , value=1.5  )



st.header('Age')
Age = st.number_input('Input your Value' , min_value=20.0  , max_value=82.0  , step=0.1  , value= 40.0 )


# Making a Dataframe

input_data = pd.DataFrame([{
    'Pregnancies' :Pregnancies , 
    'Glucose' : Glucose,
    'BloodPressure'  :BloodPressure,
    'SkinThickness'  :SkinThickness,
    "Insulin"  : Insulin ,
    'BMI' :BMI ,
    'DiabetesPedigreeFunction' :DiabetesPedigreeFunction ,
    'Age'  :Age
}])


# Now making a Predict button

if st.button('Predict'):
    predcit = model.predict(input_data)[0]
    result  = {0 : 'Yahh! you don\'t have a Diabetes'  , 1 : 'OMG you have a Diabetes..Take Care' }.get(predcit)
    st.success(f'**{result}** ')