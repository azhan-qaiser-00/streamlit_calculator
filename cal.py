import streamlit as st
st.set_page_config(page_title = "Calculator")
st.title("Simple Calculator")
st.markdown("Enter number and select operation to perform action")

def cal():
    with st.form(key="cal"):
        a = st.number_input("Enter 1st number : ")
        b = st.number_input("Enter 2nd number : ")
        op = st.selectbox("Select operaton",["Addition(+)","Subtraction(-)","Multiplication(*)","Division(/)"])
        submit = st.form_submit_button("Calculate")
        if submit:
            if op == "Addition(+)":
                st.write(a+b)
            elif op == "Subtraction(-)":
                st.write(a-b)
            elif op == "Multiplication(*)":
                st.write(a*b)
            elif op == "Division(/)":
                if b!=0:
                    st.write(a/b)
                else:
                    st.error("Cannot divide by zero because it will become infinity")

cal()

