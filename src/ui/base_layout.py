import streamlit as st



def style_background_home():

    st.markdown("""
        <style>

                .stApp {
                    background: #5865F2 !important;
                }

                .stApp div[data-testid="stColumn"]{
                    background-color:#E0E3FF !important;
                    padding:2.5rem !important;
                    border-radius: 5rem !important;
                    }
        </style>  

                """
            ,unsafe_allow_html=True)
    

def style_background_dashboard():

    st.markdown("""
        <style>

                .stApp {
                    background: #E0E3FF !important;
                }

        </style>  

                """
            ,unsafe_allow_html=True)
    

    

def style_base_layout():
# asdasd
    st.markdown("""
        <style>


              


        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

                
         /* Hide Top Bar of streamlit */
                
            #MainMenu, footer, header {
                visibility: hidden;
            }
                
            .block-container {
                padding-top:1.5rem !important;    
            }

            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height:1.1 1important;
                margin-bottom:0rem !important;
            }
                

            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                color: #000000 !important;
                line-height:0.9 !important;
                margin-bottom:0rem !important;
            }
                 
                
            h3, h4, p {
                font-family: 'Outfit', sans-serif;    
            }


            .st-key-welcome_heading h3 {
            color: #000000 !important;
                }
                

            button{
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="secondary"]{
                border-radius: 1.5rem !important;
                background-color: #EB459E !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button[kind="tertiary"]{
                border-radius: 1.5rem !important;
                background-color: black !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform 0.25s ease-in-out !important;
                }

            button:hover{
                transform :scale(1.05)}


                div[data-testid="stCameraInput"] label p {
                color: black !important;

                }


                /* AI scanning text */
                .st-key-ai_scanning .stSpinner p {
                color: black !important;
                            }

                /* Rotating spinner */
                .st-key-ai_scanning .stSpinner > div > div {
                border-top-color: black !important;
                }


                /* Enrolled subjects loading spinner */
                .stSpinner p {
                color: black !important;
                }

                .stSpinner > div > div {
                border-top-color: black !important;
                }

                .st-key-multiple_faces_warning [data-testid="stAlert"],
                .st-key-multiple_faces_warning [data-testid="stAlert"] * {
                color: black !important;
                }






                /* Teacher Login Labels */
                .st-key-teacher_login_fields label,
                .st-key-teacher_login_fields label p {
                color: black !important;
                }






                /* Teacher Register labels black */
                .st-key-teacher_register_fields label,
                .st-key-teacher_register_fields label p {
                color: black !important;
                }

                /* Select Subject label black */
                .st-key-attendance_subject_select label,
                .st-key-attendance_subject_select label p {
                color: black !important;
                    }


                    div[data-testid="stHeading"] a,
                    div[data-testid="stHeading"] a svg {
                    color: black !important;
                    fill: black !important;
                    stroke: black !important;
                    }

        </style>  

                """
            ,unsafe_allow_html=True)