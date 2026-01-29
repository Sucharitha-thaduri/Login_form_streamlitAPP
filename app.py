import streamlit as st
st.title("Anurag University")
#header
st.header("Student Records Management")

#Title of the app
st.title("Student CRUD Application")
st.subheader("Create, Read, Update, and Delete Student Records")   
st.markdown("----------------------------------------------")
st.markdown("### Features of the Application:")
st.markdown("*Italic Text*")
st.markdown("**Bold Text**")
st.markdown("<h3 style='color:red'>Red Text</h3>",unsafe_allow_html=True)
st.markdown("item 1 \n item 2")
#text method to display information
st.text("This application allows you to manage student records efficiently."   )
st.write("hello")
st.write([12,21,1])
st.caption("This is a caption for the student management system.")
st.code("""
        def add(a,b):
        return a + b
        """,language='python' )
st.latex(r"""
a^2 + b^2 = c^2
""")     

#divider method to separate sections
st.divider()


#button method to create a button
if st.button("Click Me"):
    st.write("Button Clicked!") 
    st.success("You have successfully clicked the button.") 
    st.snow()
else:
    st.write("Button not clicked yet.") 
    st.error("connection error!")
    

#text input method to get user input
name = st.text_input("Enter Student Name:")
st.write(f"Hello, {name}!")

if name=="":
    st.warning("Name cannot be empty.")
elif not name.isalpha():
    st.error("Name must contain only alphabetic characters.")
else:
    st.success(f"Hello, {name}!")    
    
feedback = st.text_area("Enter your feedback:")
st.write("Feedback received:", feedback)   

#checkbox

if st.checkbox("I agree to the terms and conditions"):
    
    st.write("Thankyou for agreeing!")
    
    
    #Radio button method to select options
    gender = st.radio("Select your gender:", ("Male", "Female", "Other"))
    st.write("You selected:{gender}")
    
    #selectbox method to create a dropdown
    country = st.selectbox("Select your country:", ("India", "Canada", "UK", "Australia"))
    st.write("You selected:",country)
    
    
    #multiselect method to select multiple options
    skills = st.multiselect("Select your skills",
                            ["Python", "Java", "C++", "JavaScript", "HTML", "CSS"]  )
    st.write("You selected:", skills) 
    
    
    #slider method to create a slider
    age = st.slider("Select your age:", 0, 100, 25)
    st.write(f"Your age is:", age)  
    
    
    #file uploader method to upload files
    uploaded_file = st.file_uploader("Upload your profile picture:")
    if uploaded_file is not None:
        st.success("File uploaded successfully!")
        
    #form method to create a form
    with st.form("my_form"):
        name = st.text_input("Name")
        age = st.number_input("Age",0,100)
        submit = st.form_submit_button("SUBMIT")
    if submit:
        st.write("Form submitted successfully!")
        st.write(f"Name: {name}, Age: {age}")   

#form_submit_button method to create a submit button within a form

with st.form("login form"):
    user = st.text_input("Username")
    password = st.text_input("Password", type="password")
    login = st.form_submit_button("LOGIN") 
    
if login:
    st.success("Login successful!")
#columns method to create columns
col1, col2, col3 = st.columns(3)
with col1:
    st.header("Column 1")
    st.write("This is column 1")    
with col2:
    st.header("Column 2")
    st.write("This is column 2")       
with col3:
    st.header("Column 3")
    st.write("This is column 3")     
    
    
#table methos to display data in tabular format
data = {
    "Name": ["Suchi", "Sneha", "Mohan"],
    "Age": [20, 20, 20],
    "Course": ["BTECH", "BBA", "MBA"]
}
st.table(data)    

#sidebar method to create a sidebar
st.sidebar.title("Menu")
option = st.sidebar.selectbox("Choose page:", ["Home", "About","Contact"])
st.sidebar.write(f"You selected: {option}")



@st.cache_data
def load_data():
    return[1,2,3,4]

data = load_data()
st.write(data)    
