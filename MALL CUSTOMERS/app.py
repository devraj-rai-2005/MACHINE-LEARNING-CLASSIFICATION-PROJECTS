# Importing a Model 

import pandas as pd
import numpy as np
import joblib
import streamlit as st


#  Importing a Model

model = joblib.load('model.pkl')


# Making a GUI
st.title('MACHINE LEARNING CLUSTER MODEL')

st.header('MALL DATASET')



# Making a inputs


st.header('CustomerID')
CustomerID = st.number_input('Note :- ' , min_value=0 , max_value=100 , value=60 , step=1)


st.header('Age')
Age = st.number_input('Note :- AGE ' , min_value=0 , max_value=100 , value=60 , step=1)



st.header('Gender')
Gender = st.selectbox('Note :- ' , ['Male' , 'Female'])



st.header('Annual_Income')
Annual_Income = st.number_input('Note :- Annual_Income ' , min_value=0 , max_value=150 , value=60 , step=1)




st.header('Spending_Score')
Spending_Score = st.number_input('Note :- Spending_Score ' , min_value=0 , max_value=200 , value=60 , step=1)



input_data = pd.DataFrame([{
    'CustomerID'  :CustomerID,
    'Age' :Age , 
    'Gender' :Gender ,
    'Annual_Income' :Annual_Income , 
    'Spending_Score' : Spending_Score
}])

st.header('Please Type your Name')
name = st.text_input('')

if st.button('Predict the Customer'):

    prediction = model.predict(input_data)[0]

    result = {0: "Premium Spenders",1: "Budget Conscious",2: "Potential Loyal Customers"}.get(prediction)

    st.success(f'The Customer ID is **{CustomerID}** , and a name of a customer is **{name}** , it is in a cluster or in catagoery of a a **{result}**.')