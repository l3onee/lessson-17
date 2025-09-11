import streamlit as st

col1,col2,col3,col4,col5 = st.columns(5 , gap="small", vertical_alignment="center") 

with col1:
st.header:("Kolumni")
st.write("Ky eshte kolumni1")

with col2:
st.header:("Kolumni2")
st.write("Ky eshte kolumni2")

with col3:
st.header:("Kolumni3")
st.write("Ky eshte kolumni3")

with col4:
st.header:("Kolumni4")
st.write("Ky eshte kolumni4")

with col5:
st.header:("Kolumni5")
st.write("Ky eshte kolumni5")




st.sidebar.header("This is the header")
st.sidebar.write("This is sidebar")
st.sidebar.radio("sidebar radio")
st.sidebar.selectbox("select box")

with st.form("my_form", clear_on_submit =True):
    name = st.text_input('name')
    surname = st.text_input('surname')
    age = st.slider('Age',min_value=0, max_value = 100)
    email = st.text_input('Email')
    terms = st.checkbox('I agree to the terms and conditions')
    submit_button = st.form+submit+button(label='Submit')

if submit_button:
    st.write(f'Name:{name}')
    st.write(f'Age:{age}')
    st.write(f'Surname:{surname}')
    st.write(f'Email:{email}')

    if terms:
        st.write('You agreed to the terms and conditions')
    else:
        st.write('You didnt agree to the terms and conditions')

tab1 ,tab2 ,tab3 = st.tabs

with tab1:
    with st.form("your form", clear_on_submit = True):
        name = st.text_input('name')
        surname = st.text_input('surname')
        age = st.slider('Age',min_value=0, max_value = 100)
        email = st.text_input('email')
        terms = st.checkbox('I agree to the terms and conditions')
    
if submit_button:
    st.write(f'Name':name'}
with tab1:
    st,write=("faqja e dyte")

with tab3:
    st,write=("faqja e trete")

