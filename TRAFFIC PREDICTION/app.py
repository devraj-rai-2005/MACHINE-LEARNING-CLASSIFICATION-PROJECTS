# Importing Libarires

import numpy as np
import pandas as pd
import streamlit as st
import joblib


# Importing Model

model = joblib.load('model.pkl')


# Making A GUI

st.title('MACHINE LEARNING MODEL')

st.divider()

st.header('Traffic Siutation Detection')

st.divider()


# Making a inputs 


st.header('CarCount')
CarCount = st.number_input('Note :- Input a Value of a Car on the Road' , min_value=5.0 , max_value=200.0 , step=1.0 )




st.header('BikeCount')
BikeCount = st.number_input('Note :- Input a Value of a Bike on the Road' , min_value=0.0 , max_value=100.0 , step=1.0 )




st.header('BusCount')
BusCount = st.number_input('Note :- Input a Value of a Bus on the Road' , min_value=0.0 , max_value=50.0 , step=1.0 )





st.header('TruckCount')
TruckCount = st.number_input('Note :- Input a Value of a Truck on the Road' , min_value=0.0 , max_value=50.0 , step=1.0 )




st.header('Total')
Total = st.number_input('Note :- Input a Value of a Total vehicles on the Road' , min_value=0.0 , max_value=300.0 , step=1.0 )



st.header('Type of a Day')
Type_of_Day = st.selectbox('Note :- Select the Day type' , ['AM' ,'PM'] )



st.header('Hour')
Hour = st.number_input('Note :- Input a Value of of a time you want to it is a 24 hours clock' , min_value=0.0 , max_value=24.0 , step=1.0 )


st.header('Day of a Week')
Day_of_the_week = st.selectbox('Note :- Select Today day' , ['Tuesday' ,'Wednesday' , 'Thursday' , 'Friday' , 'Saturday' , 'Sunday'  , 'Monday' ])


# Now making a DataFrame

input_data = pd.DataFrame([{
    'CarCount' :CarCount,
    'BikeCount' :BikeCount,
    'BusCount' :BusCount ,
    'TruckCount' :TruckCount,
    'Total' :Total,
    'Type_of_Day' :Type_of_Day,
    'Hour' :Hour ,
    'Day_of_the_week' :Day_of_the_week
}])



if st.button('Predict'):

    predict = model.predict(input_data)[0]

    result = {0 : 'heavy' , 1 : 'high' , 2 : 'low' , 3 : 'normal'}.get(predict)

    st.success(f'The Traffic Siutation on the Road is {result}')


