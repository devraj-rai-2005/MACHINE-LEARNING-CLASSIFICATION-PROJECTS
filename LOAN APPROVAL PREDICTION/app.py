#  Importing Libraries 

import numpy as np
import pandas as pd
import streamlit as st
import joblib


# Importing Model

model = joblib.load('model.pkl')


# Making a GUI

st.title('MACHINE LEARNING MODEL')
st.header('Prediction on LOAN APPROVAL')


st.divider()

# TAG LINE

st.header('Please Fill Information For A Loan')

st.divider()

# Making Inputs 

# 'no_of_dependents', 'education', 'self_employed', 'income_annum',
#        'loan_amount', 'loan_term', 'cibil_score', 'residential_assets_value',
#        'commercial_assets_value', 'luxury_assets_value', 'bank_asset_value'


st.header('no_of_dependents')
no_of_dependents  = st.number_input('Note :- Select your no_of_dependents' , min_value= 0.0 , max_value= 6.0  , step=0.1   , value= 0.0)



st.header('education')
education  = st.selectbox('Note :- Select your education' , ['Graduate'  ,  'NotGraduates'])



st.header('self_employed')
self_employed = st.selectbox('Note :- Select your self_employed' , ['Yes'  ,  'No'])



st.header('income_annum')
income_annum  = st.number_input('Note :- Select your income_annum' , min_value= 200000.0 , max_value= 9900000.0   , step=0.1   , value= 5059125.0)



st.header('loan_amount')
loan_amount = st.number_input('Note :- Select your loan_amount' , min_value= 300000.0 , max_value= 39500000.0   , step=0.1   , value= 9043365.0   )



st.header('loan_term')
loan_term = st.number_input('Note :- Select your loan_term' , min_value= 0.0 , max_value= 22.0   , step=0.1   , value= 11.0)



st.header('cibil_score')
cibil_score = st.number_input('Note :- Select your loan_term' , min_value= 300.0 , max_value= 900.0   , step=0.1   , value= 500.0)



st.header('residential_assets_value')
residential_assets_value  = st.number_input('Note :- Select your residential_assets_value' , min_value= 0.0 , max_value= 29100000.0  , step=0.1   , value= 7473272.4)



st.header('commercial_assets_value')
commercial_assets_value   = st.number_input('Note :- Select your commercial_assets_value' , min_value= 0.0 , max_value= 19400000.0  , step=0.1   , value= 4973155.4)




st.header('luxury_assets_value')
luxury_assets_value = st.number_input('Note :- Select your commercial_assets_value' , min_value= 300000.0 , max_value= 39200000.0  , step=0.1   , value= 15126305.9)



st.header('bank_asset_value')
bank_asset_value = st.number_input('Note :- Select your commercial_assets_value' , min_value= 0.0 , max_value= 14700000.0  , step=0.1   , value= 4976692.4)

# Making DataFrame from our Inputs

input_data = pd.DataFrame([{
    'no_of_dependents' : no_of_dependents,
    'education'  : education,
    'self_employed'  :self_employed, 
    'income_annum' :income_annum,
    'loan_amount' :loan_amount,
    'loan_term' :loan_term,
    'cibil_score'  :cibil_score,
    'residential_assets_value' :residential_assets_value , 
    'commercial_assets_value'  :commercial_assets_value,
    'luxury_assets_value'  :luxury_assets_value,
    'bank_asset_value' :bank_asset_value
}])


# Making a Button 

if st.button('Predict'):

    predict = model.predict(input_data)[0]

    result = {0  :  'Approved'  , 1 : 'Rejected'}.get(predict)

    st.success(f'The Status of a Loan is **{result}**')