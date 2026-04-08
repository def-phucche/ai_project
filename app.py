import streamlit as st
import pandas as pd


st.title("Streamlit Project")

st.write("News Classification")
news = st.text_area("Enter your news:")
if st.button('Sumbit'):
    df= pd.DataFrame({'news':[news]})
    st.write(df)

