import numpy as np
import pandas as pd
import streamlit as st
import joblib


#  Import Model

model = joblib.load('model.pkl')


# making a GUI


st.title('MACHINE LEARNING MODEL')
st.header('WEATHER PREDICTION')

st.divider()


# Making Inputs

st.header('Summary')
Summary = st.selectbox('note' , ['Partly_Cloudy' ,'Mostly_Cloudy' ,'Overcast' ,'Clear' ,'Foggy' , 'Breezy_and_Overcast' , 'Breezy_and_Mostly_Cloudy' ,  'Breezy_and_Partly_Cloudy' , 'Dry_and_Partly_Cloudy' , 'Windy_and_Partly_Cloudy' , 'Light_Rain' ,'Breezy' ,'Windy_and_Overcast' ,  'Humid_and_Mostly_Cloudy' , 'Drizzle' ,  'Breezy_and_Foggy' ,  'Windy_and_Mostly_Cloudy' , 'Dry' , 'Humid_and_Partly_Cloudy' , 'Dry_and_Mostly_Cloudy' ,  'Rain' , 'Windy' , 'Humid_and_Overcast' , 'Windy_and_Foggy' , 'Dangerously_Windy_and_Partly_Cloudy' , 'Windy_and_Dry' , 'Breezy_and_Dry' ])



st.header('Humidity')
Humidity = st.number_input('Note' , min_value=0.0 , max_value= 2.0 , step=0.1 , value=0.73)



st.header('Year')
Year = st.selectbox('note' , [2005, 2006,2007,2008,2009,2010,2011,2012,2013,2014,2015 ,2016])



st.header('Month')
Month = st.selectbox('note' , [1, 2,3,4,5,6,7,8,9,10,11 ,12])



st.header('Day')
Day = st.selectbox('note' , [1, 2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31])



st.header('Day_name_of_week')
Day_name_of_week =  st.selectbox('note' , ['Sunday' , 'Monday' , 'Tuesday' , 'Wednesday' , 'Thursday' , 'Friday' , 'Saturday'  ] )


st.header('Hour')
Hour = st.selectbox('note' , [1, 2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23])




st.header('Temperature')
Temperature = st.number_input('Note' , min_value=-21.80 , max_value= 45.0 , step=0.1 , value=5.0)




st.header('Apparent_Temperature')
Apparent_Temperature =  st.number_input('Note' , min_value= -29.80 , max_value= 45.0 , step=0.1 , value=5.0)




st.header('Wind_Speed')
Wind_Speed =  st.number_input('Note' , min_value=0.0 , max_value= 70.0 , step=0.1 , value=40.0)





st.header('Wind_Bearing')
Wind_Bearing =  st.number_input('Note' , min_value= 0.80 , max_value= 400.0 , step=0.1 , value=210.0)





st.header('Visibility')
Visibility =  st.number_input('Note' , min_value=0.0 , max_value= 16.0 , step=0.1 , value=5.0)




st.header('Pressure')
Pressure =  st.number_input('Note' , min_value=0.80 , max_value= 1450.0 , step=0.1 , value=5.0)



# Making an Input DataFrame


input_data = pd.DataFrame([{
    'Summary' : Summary,
    "Humidity" :Humidity , 
    'Year' :Year , 
    'Month' :Month , 
    'Day' :Day ,
    'Day_name_of_week' :Day_name_of_week , 
    'Hour' :Hour ,
    'Temperature' :Temperature ,
    'Apparent_Temperature' :Apparent_Temperature , 
    'Wind_Speed'  :Wind_Speed , 
    'Wind_Bearing' : Wind_Bearing, 
    'Visibility'  :Visibility , 
    'Pressure' :Pressure
}])



# Making a Prediction Button


if st.button('Predict'):

    predict = model.predict(input_data)[0]

    result = {0 : 'No Rain' , 1 :'Rain'}.get(predict)

    st.success(f'There will be **{result}** as per the data')