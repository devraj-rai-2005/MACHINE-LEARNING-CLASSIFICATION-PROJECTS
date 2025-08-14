#  Importing a Libraries

import numpy as np
import pandas as pd
import joblib
import streamlit as st


# import model

model = joblib.load('model.pkl')

# Making a GUI

st.set_page_config(page_title="Parkinson's Disease Detection", page_icon="🧠", layout="centered")

st.title('PARKINSON\'S DISEASE DETECTION')

st.header('SUPERVISED MACHINE LEARNING PROJECT')

st.divider()

#  Making Inputs 

st.header('Average_Vocal_Frequency')
Average_Vocal_Frequency = st.number_input('Note : ' ,min_value=88.333000 , max_value= 260.105000 ,step=1.0 ,value= 154.228641)



st.header('Minimum_Vocal_Frequency')
Minimum_Vocal_Frequency = st.number_input('Note : ' ,min_value=65.476000 , max_value=239.170000  ,step=1.0 ,value= 116.324631)



st.header('Voice_Amplitude_Variation')
Voice_Amplitude_Variation = st.number_input('Note : ' ,min_value=0.009540 , max_value=0.119080  ,step=1.0 ,value= 0.029709)



st.header('Amplitude_Variation')
Amplitude_Variation = st.number_input('Note : ' ,min_value=0.085000 , max_value=1.302000  ,step=0.1,value= 0.282251)




st.header('Amplitude_Perturbation_Quotient_APQ5')
Amplitude_Perturbation_Quotient_APQ5 = st.number_input('Note : ' ,min_value=0.005700 , max_value=0.079400 ,step=0.01 ,value= 0.017878)




st.header('Amplitude_Perturbation_Quotient')
Amplitude_Perturbation_Quotient= st.number_input('Note : ' ,min_value=0.007190, max_value=0.137780 ,step=0.01 ,value= 0.024081)





st.header('Harmonics_to_Noise_Ratio')
Harmonics_to_Noise_Ratio = st.number_input('Note : ' ,min_value=8.441000, max_value=33.047000 ,step=0.1 ,value= 21.885974)




st.header('Nonlinear_Signal_Spread_1')
Nonlinear_Signal_Spread_1 = st.number_input('Note : ' ,min_value=-7.964984, max_value=-2.434031 ,step=0.1 ,value= -5.684397)




st.header('Nonlinear_Signal_Spread_2')
Nonlinear_Signal_Spread_2= st.number_input('Note : ' ,min_value=0.006274, max_value= 0.450493,step=0.01 ,value= 0.226510)



st.header('Pitch_Period_Entropy')
Pitch_Period_Entropy = st.number_input('Note : ' ,min_value= 0.044539 , max_value= 0.527367,step=0.1 ,value= 0.206552)



#  Making DataFrame

input_data = pd.DataFrame([{
    'Average_Vocal_Frequency' :Average_Vocal_Frequency,
    'Minimum_Vocal_Frequency' : Minimum_Vocal_Frequency,
    'Voice_Amplitude_Variation' :Voice_Amplitude_Variation ,
    'Amplitude_Variation' :Amplitude_Variation,
    'Amplitude_Perturbation_Quotient_APQ5' :Amplitude_Perturbation_Quotient_APQ5 , 
    'Amplitude_Perturbation_Quotient' :Amplitude_Perturbation_Quotient , 
    'Harmonics_to_Noise_Ratio' :Harmonics_to_Noise_Ratio ,
    'Nonlinear_Signal_Spread_1' :Nonlinear_Signal_Spread_1 ,
    'Nonlinear_Signal_Spread_2' :Nonlinear_Signal_Spread_2 ,
    'Pitch_Period_Entropy' :Pitch_Period_Entropy
}])


if st.button('Predict The Dieases'):

    predict = model.predict(input_data)[0]

    result = {0 : 'Negative' , 1 : 'Positive'}.get(predict)

    st.success(f'The Person test Result is **{result}** for a Parkinson\'s Dieases')