#  importing libraires

import numpy as np
import pandas as pd
import streamlit as st
import joblib

#  Importing Model

model = joblib.load('model.pkl')


# Making a Graphical User Interface

st.title('MACHINE LEARNING MODEL')

st.header('Breast Cancer Prediction')

st.divider()


# make a header for a Input the Report of a Breast cancer after Sonography scan

st.header('Please put the Values of the Sonography Report')

st.divider()

# Now making a Inputs for our features for Predicting for a traget.

# All are a number Inputs.

st.header('Radius Mean')
radius_mean = st.number_input('Note :- All values are in mm' ,min_value= 6.00 , max_value=28.11  ,step=0.01 , value=14.12)



st.header('Perimeter Mean')
perimeter_mean = st.number_input('Note :- All values are in mm' ,min_value= 43.00 , max_value=189.00  ,step=0.01 , value=92.00)



st.header('Area Mean')
area_mean = st.number_input('Note :- All values are in mm' ,min_value= 143.00 , max_value=2502.00  ,step=0.01 , value=654.00)



st.header('Perimeter SE')
perimeter_se = st.number_input('Note :- All values are in mm' ,min_value=0.00, max_value=21.98  ,step=0.01 , value=3.00)



st.header('Area SE')
area_se = st.number_input('Note :- All values are in mm' ,min_value= 6.00 , max_value=543.00  ,step=0.01 , value=40.00)



st.header('Radius worst')
radius_worst = st.number_input('Note :- All values are in mm' ,min_value= 7.00 , max_value=37.00  ,step=0.01 , value=16.00)



st.header('Perimeter worst')
perimeter_worst = st.number_input('Note :- All values are in mm' ,min_value= 49.00 , max_value=252.00  ,step=0.01 , value=107.00)



st.header('Area worst')
area_worst = st.number_input('Note :- All values are in mm' ,min_value= 185.00 , max_value=4256.00  ,step=0.01 , value=880.00)



# Now we have make a dataframe for a input data

input_data = pd.DataFrame([{
    'radius_mean' : radius_mean,
    'perimeter_mean' :perimeter_mean,
    'area_mean' :area_mean,
    'perimeter_se' :perimeter_se,
    'area_se' : area_se,
    'radius_worst' : radius_worst,
    'perimeter_worst' : perimeter_worst,
    'area_worst': area_worst
}])

# Now we have to just Predict our value by our saved model 

if st.button('Predict'):
    predict = model.predict(input_data)[0]

    result = {0 : 'Benign' , 1 : 'Malignant'}.get(predict)

    st.success(f'After Seeing the Report the Patient has a **{result}** Tumor Type Breast Cancer ')