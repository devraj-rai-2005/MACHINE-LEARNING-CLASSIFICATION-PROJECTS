import joblib
import pandas as pd
import streamlit as st

# Load the pipeline model
model = joblib.load('f_model.pkl')

# UI
st.title('ML Model')
st.header('Car Evaluation Model')

# Inputs
st.header('two')
two = st.number_input('two', value=3.5, min_value=2.0, max_value=5.0, step=0.1)


st.header('Two_1')
two_1 = st.number_input('two_1', value=3.0, min_value=2.0, max_value=4.0, step=0.1)


st.header('vhigh')
vhigh = st.selectbox('vhigh', ['high', 'low', 'med', 'vhigh'])


st.header('vhigh_1')
vhigh_1 = st.selectbox('small', ['high', 'low', 'med', 'vhigh'])


st.header('small')
small = st.selectbox('small', ['small', 'med', 'big'])


st.header('low')
low = st.selectbox('vhigh_1', ['low', 'med', 'high'])

# DataFrame for prediction
input_data = pd.DataFrame([{
    'two': two,
    'two_1': two_1,
    'vhigh': vhigh,
    'small': small,
    'low': low,
    'vhigh_1': vhigh_1
}])

# Prediction
if st.button('Predict'):
    pred = model.predict(input_data)[0]
    result = {0: 'accurate', 1: 'good', 2: 'unaccurate', 3: 'very good'}.get(pred, 'Unknown')
    st.success(f'Car condition after evaluation is **{result}**.')