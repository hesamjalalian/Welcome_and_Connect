
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Welcome & Connect", layout="wide")

# ---------------------------
# Colors and styling
# ---------------------------
st.markdown("""
<style>
    .left-bar {
        position: fixed;
        left: 1.2cm;
        top: 0;
        width: 1.5cm;
        height: 100%;
        background: linear-gradient(
            135deg,
            #102A43 49.5%,
            #F5F7F2 50%,
            #174D3C 50.5%
        );
        z-index: 1000;
    }

    .right-bar {
        position: fixed;
        right: 1.2cm;
        top: 0;
        width: 1.5cm;
        height: 100%;
        background: linear-gradient(
            135deg,
            #102A43 49.5%,
            #F5F7F2 50%,
            #174D3C 50.5%
        );
        z-index: 1000;
    }

    .block-container {
        padding-left: 2cm;
        padding-right: 2cm;
        padding-top: 1cm;
        max-width: 850px;
    }

    input, select, textarea {
        max-width: 400px !important;
        font-size: 14px !important;
    }

    html, body, [class*="css"] {
        font-size: 14px !important;
    }

    h1 {
        font-size: 26px !important;
        text-align: center;
        color: #102A43 !important;
    }

    h2, h3 {
        font-size: 18px !important;
        color: #174D3C !important;
    }

    button {
        font-size: 14px !important;
        padding: 4px 10px !important;
    }

</style>

<div class="left-bar"></div>
<div class="right-bar"></div>
""", unsafe_allow_html=True)


# ---------------------------
# App title
# ---------------------------
st.markdown("<h1>Welcome & Connect</h1>", unsafe_allow_html=True)

st.write("### Welcome to RIVERS Church Montreal")
st.write("We are happy that you are here for the first time.")
st.write("Please complete this form so we can get to know you and stay in touch.")


# ---------------------------
# Visitor Information
# ---------------------------
st.subheader("Visitor Information")

name = st.text_input("Full Name")

phone = st.text_input("Phone Number")

email = st.text_input("Email Address (Optional)")


# ---------------------------
# Contact Preferences
# ---------------------------
st.subheader("Contact Preferences")

preferred_contact = st.selectbox(
    "How would you prefer us to contact you?",
    ["Text Message", "Phone Call", "Email", "No Contact"]
)


# ---------------------------
# Availability
# ---------------------------
st.subheader("Your Availability")

available_days = st.multiselect(
    "Which days are you usually available?",
    [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]
)

available_times = st.multiselect(
    "What time are you usually available?",
    [
        "Morning (9 AM - 12 PM)",
        "Afternoon (12 PM - 5 PM)",
        "Evening (5 PM - 9 PM)"
    ]
)


# ---------------------------
# Church Activities
# ---------------------------
st.subheader("Church Activities")

interests = st.multiselect(
    "Which activities would you like to know more about?",
    [
        "Bible Study",
        "Prayer Meeting",
        "Youth Group",
        "Small Groups",
        "Sunday Service",
        "Volunteering",
        "Other"
    ]
)


# ---------------------------
# Additional Information
# ---------------------------
notes = st.text_area("Anything else you would like to share? (Optional)")


# ---------------------------
# Consent
# ---------------------------
consent = st.checkbox(
    "I agree that the church may contact me regarding my visit and church activities."
)


# ---------------------------
# Save visitor information
# ---------------------------
if "visitors" not in st.session_state:
    st.session_state.visitors = []


if st.button("Submit Registration"):

    if name.strip() == "" or phone.strip() == "":
        st.error("Please enter your name and phone number.")

    elif not consent:
        st.error("Please provide consent before submitting.")

    else:

        visitor = {
            "Registration Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Name": name,
            "Phone": phone,
            "Email": email,
            "Contact Preference": preferred_contact,
            "Available Days": ", ".join(available_days),
            "Available Times": ", ".join(available_times),
            "Church Activities": ", ".join(interests),
            "Notes": notes
        }

        st.session_state.visitors.append(visitor)

        st.success("Thank you! We are happy to welcome you to our church.")


# ---------------------------
# Church Team Dashboard
# ---------------------------
st.divider()

st.subheader("Church Team Dashboard")

if len(st.session_state.visitors) > 0:

    visitors_df = pd.DataFrame(st.session_state.visitors)

    st.dataframe(visitors_df, use_container_width=True)

    csv_file = visitors_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Visitor List",
        data=csv_file,
        file_name="church_visitors.csv",
        mime="text/csv"
    )

else:

    st.info("No visitors registered yet.")


# import streamlit as st
# import pandas as pd
# from datetime import datetime

# st.set_page_config(page_title="Welcome & Connect", layout="wide")

# # ---------------------------
# # Colors and styling
# # ---------------------------
# st.markdown("""
# <style>
#     .left-bar {
#         position: fixed;
#         left: 1.2cm;
#         top: 0;
#         width: 1.5cm;
#         height: 100%;
#         background: linear-gradient(135deg, #3f4142 49.5%, #fffaed 50%, #c8ad8b 50.5%);
#         z-index: 1000;
#     }

#     .right-bar {
#         position: fixed;
#         right: 1.2cm;
#         top: 0;
#         width: 1.5cm;
#         height: 100%;
#         background: linear-gradient(135deg, #3f4142 49.5%, #fffaed 50%, #c8ad8b 50.5%);
#         z-index: 1000;
#     }

#     .block-container {
#         padding-left: 2cm;
#         padding-right: 2cm;
#         padding-top: 1cm;
#         max-width: 850px;
#     }

#     input, select, textarea {
#         max-width: 400px !important;
#         font-size: 14px !important;
#     }

#     html, body, [class*="css"] {
#         font-size: 14px !important;
#     }

#     h1 {
#         font-size: 26px !important;
#         text-align: center;
#     }

#     h2, h3 {
#         font-size: 18px !important;
#     }

#     button {
#         font-size: 14px !important;
#         padding: 4px 10px !important;
#     }
# </style>

# <div class="left-bar"></div>
# <div class="right-bar"></div>
# """, unsafe_allow_html=True)


# # ---------------------------
# # App title
# # ---------------------------
# st.markdown("<h1>Welcome & Connect</h1>", unsafe_allow_html=True)

# st.write("### Welcome to Our Church!")
# st.write("We are happy that you are here for the first time.")
# st.write("Please complete this form so we can get to know you and stay in touch.")


# # ---------------------------
# # Visitor Information
# # ---------------------------
# st.subheader("Visitor Information")

# name = st.text_input("Full Name")

# phone = st.text_input("Phone Number")

# email = st.text_input("Email Address (Optional)")


# # ---------------------------
# # Contact Preferences
# # ---------------------------
# st.subheader("Contact Preferences")

# preferred_contact = st.selectbox(
#     "How would you prefer us to contact you?",
#     ["Text Message", "Phone Call", "Email", "No Contact"]
# )


# # ---------------------------
# # Availability
# # ---------------------------
# st.subheader("Your Availability")

# available_days = st.multiselect(
#     "Which days are you usually available?",
#     [
#         "Monday",
#         "Tuesday",
#         "Wednesday",
#         "Thursday",
#         "Friday",
#         "Saturday",
#         "Sunday"
#     ]
# )

# available_times = st.multiselect(
#     "What time are you usually available?",
#     [
#         "Morning (9 AM - 12 PM)",
#         "Afternoon (12 PM - 5 PM)",
#         "Evening (5 PM - 9 PM)"
#     ]
# )


# # ---------------------------
# # Church Activities
# # ---------------------------
# st.subheader("Church Activities")

# interests = st.multiselect(
#     "Which activities would you like to know more about?",
#     [
#         "Bible Study",
#         "Prayer Meeting",
#         "Youth Group",
#         "Small Groups",
#         "Sunday Service",
#         "Volunteering",
#         "Other"
#     ]
# )


# # ---------------------------
# # Additional Information
# # ---------------------------
# notes = st.text_area("Anything else you would like to share? (Optional)")


# # ---------------------------
# # Consent
# # ---------------------------
# consent = st.checkbox(
#     "I agree that the church may contact me regarding my visit and church activities."
# )


# # ---------------------------
# # Save visitor information
# # ---------------------------
# if "visitors" not in st.session_state:
#     st.session_state.visitors = []


# if st.button("Submit Registration"):

#     if name.strip() == "" or phone.strip() == "":
#         st.error("Please enter your name and phone number.")

#     elif not consent:
#         st.error("Please provide consent before submitting.")

#     else:

#         visitor = {
#             "Registration Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
#             "Name": name,
#             "Phone": phone,
#             "Email": email,
#             "Contact Preference": preferred_contact,
#             "Available Days": ", ".join(available_days),
#             "Available Times": ", ".join(available_times),
#             "Church Activities": ", ".join(interests),
#             "Notes": notes
#         }

#         st.session_state.visitors.append(visitor)

#         st.success("Thank you! We are happy to welcome you to our church.")


# # ---------------------------
# # Church Team Dashboard
# # ---------------------------
# st.divider()

# st.subheader("Church Team Dashboard")

# if len(st.session_state.visitors) > 0:

#     visitors_df = pd.DataFrame(st.session_state.visitors)

#     st.dataframe(visitors_df, use_container_width=True)

#     csv_file = visitors_df.to_csv(index=False).encode("utf-8")

#     st.download_button(
#         label="Download Visitor List",
#         data=csv_file,
#         file_name="church_visitors.csv",
#         mime="text/csv"
#     )

# else:

#     st.info("No visitors registered yet.")
