import streamlit as st
import numpy as np
import pandas as pd
import pickle
import sys
import warnings
warnings.filterwarnings("ignore")

with open('pipe.pkl', 'rb') as f:
    pipe = pickle.load(f)

with open('df.pkl', 'rb') as f:
    df = pickle.load(f)

st.set_page_config(layout="wide")

st.title("Mobile Price Prediction")
st.write("This app predicts the price of a mobile phone based on its specifications.")

# brand
company = st.selectbox("Brand", np.sort(df['Company'].unique()))

# type
type = st.selectbox("Type", np.sort(df['TypeName'].unique()))

# ram
ram = st.selectbox("RAM", np.sort(df['Ram'].unique()))

# processor
processor = st.selectbox("Processor", np.sort(df['CPU Brand'].unique()))

# gpu
gpu = st.selectbox("GPU", np.sort(df['Gpu'].unique()))

# os
os = st.selectbox("OS", np.sort(df['OpSys'].unique()))

weight = st.number_input("Weight", min_value=0.0, max_value=4.0, value=0.5)

screensize = st.number_input("Screen Size", min_value=0.0, max_value=18.0, value=15.3)

touch = st.selectbox("Touch", ['No', 'Yes'])

ips = st.selectbox("IPS", ['No', 'Yes'])

resolution = st.selectbox("Resolution", ['1920x1080', '1366x768', '1600x900', '3840x2160', '3200x1800', '2880x1800', '2560x1440', '2560x1600', '2304x1440'])


hdd = st.selectbox("HDD", np.sort(df['HDD'].unique()))

ssd = st.selectbox("SSD", np.sort(df['SSD'].unique()))


if(st.button("Predict")):
    if touch == 'Yes':
        touch = 1
    else :
        touch = 0

    if ips == 'Yes':
        ips = 1
    else :
        ips = 0

    X_res = resolution.split('x')[0]
    Y_res = resolution.split('x')[1]

    ppi = (((float(X_res)**2) + (float(Y_res)**2))**0.5) / float(screensize)
    
    
    query = pd.DataFrame([{
        'Company': company,
        'TypeName': type,
        'Ram': ram,
        'Gpu': gpu,
        'OpSys': os,
        'Weight': weight,
        'Touchscreen': touch,
        'IPS': ips,
        'ppi': ppi,
        'CPU Brand': processor,
        'HDD': hdd,
        'SSD': ssd
    }])


    st.title("The predicted price for this configuration is: " + str(int(np.exp(pipe.predict(query)))))

