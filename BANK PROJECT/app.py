import numpy as np
import joblib 
import pandas as pd
import streamlit as st

# Importing Model

model = joblib.load('model.pkl')


#  Making a GUI

st.title('MACHINE LEARNING')
st.header('BANKING PROJECT')


#  Making a Inputs

st.header('age')
age = st.number_input('Note :- ' , min_value=0.0  , max_value=100.0 , value=30.0 , step=1.0)



st.header('marital')
marital = st.selectbox('Note :- ' , ['married' , 'single' , 'divorced' , 'unknown'])



st.header('education')
education = st.selectbox('Note :- ' , ['university_degree' , 'high_school' , 'basic_9y' , 'professional_course' , 'basic_4y' , 'basic_6y' , 'unknown' ,   'illiterate'  ])



st.header('default')
default = st.selectbox('Note : - ' , ['no' , 'unknown'  , 'yes'    ])



st.header('contact')
contact = st.selectbox('Note : - ' , ['cellular' , 'telephone'  ])



st.header('duration')
duration = st.number_input('Note :- ' , min_value=0.0  , max_value=10000.0 , value=124.0 , step=10.0)




st.header('campaign')
campaign = st.number_input('Note :- ' , min_value=0.0  , max_value=100.0 , value=25.0 , step=10.0)



st.header('pdays')
pdays = st.number_input('Note :- ' , min_value=0.0  , max_value=101.0 , value=25.0 , step=40.0)




st.header('previous')
previous = st.number_input('Note :- ' , min_value=0.0  , max_value=10.0 , value=2.0 , step=4.0)




st.header('poutcome')
poutcome = st.selectbox('Note : - ' , ['nonexistent' , 'failure' ,'success'  ])



st.header('employment_change_rate')
employment_change_rate = st.selectbox('Note : - ' , [ 1.4 , -1.8 , 1.1 , -0.1 , -2.9 , -3.4 , -1.7 , -1.1 , -3.0 , -0.2   ])



st.header('consumer_price_index')
consumer_price_index = st.selectbox('Note : - ' , [ 93.994 , 93.918 , 92.893 ,  93.444 , 94.465  , 93.200 ,  93.075 , 92.201  , 92.963 , 92.431 ,  92.649  , 94.215 ,94.199 ,92.843 ,  92.379 , 93.369 , 94.027 , 94.055 , 93.876 , 94.601 , 92.469 , 93.749 , 92.713 , 94.767 , 93.798 , 92.756   ]   )



st.header('consumer_confidence_index')
consumer_confidence_index= st.selectbox('Note : - ' , [ -36.4 , -42.7 , -46.2 , -36.1 , -41.8 , -42.0 , -47.1 , -31.4 , -40.8 , -26.9 , -30.1 , -40.3 , -37.5 , -50.0 , -29.8 , -34.8, -38.3 , -39.8 ,  -40.0 , -49.5 , -33.6 , -34.6 ,  -33.0 , -50.8 , -40.4 , -45.9     ] )



st.header('euribor_3_month')
euribor_3_month = st.number_input('Note :- ' , min_value=0.0  , max_value= 10.0 , value=0.634 , step=0.1)





st.header('number_employed')
number_employed = st.selectbox('Note : - ', [5228.1 , 5099.1 , 5191.0 , 5195.8 , 5076.2 , 5017.5  ,4991.6 , 5008.7 ,  4963.6 ,5023.5 ,5176.3  ])



# Making Inputs

input_data = pd.DataFrame([{
    'age' :age ,
    'marital' :marital,
    'education' :education , 
    'default' :default ,
    'contact' :contact,
    'duration' :duration ,
    'campaign' :campaign ,
    'pdays' :pdays ,
    'previous' :previous ,
    'poutcome' :poutcome ,
    'employment_change_rate' :employment_change_rate ,
    'consumer_price_index' :consumer_price_index , 
    'consumer_confidence_index' :consumer_confidence_index , 
    'euribor_3_month' :euribor_3_month,
    'number_employed' :number_employed
}])

# Making a Customer Add on to a Project

Customer = st.text_input('Enter Your Name')


# Making a Prediction Button

if st.button('Prediction for a Bank'):

    predict = model.predict(input_data)[0]

    result = {0 : 'Not Approved' ,1 :'Approved'}.get(predict)

    st.success(f'As per Details get fill in the form by **{Customer}** will **{result}** for a loan.')