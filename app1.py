# -*- coding: utf-8 -*-
"""
Created on Thu Jan 29 22:13:27 2026

@author: matsh
"""
import streamlit as st
from PIL import Image


st.sidebar.title("ABOUT SELF")
menu = st.sidebar.radio(
    "View:",["PROFILE","ACADEMIC JOURNEY","ARCHIEVEMENTS", "CONTACT"]
    )

if menu == "PROFILE":
    st.title("PROFILE")
    name = "Magidi"
    surname = "Matshivha"
    location = "University Of Limpopo"
    
    #profile display
    st.write(f"**Name:** {name}")
    st.write(f"**Surname:** {surname}")
    st.write(f"**Location:** {location}")
    st.image(
    "https://www.womeninscience.africa/wp-content/uploads/2021/03/university-of-limpopo.jpg",
    caption="University of Limpopo")
 
    
elif menu == "ACADEMIC JOURNEY":
    st.title("JOURNEY")
    st.write("### Begin at")
    st.write("Journey began at a primary school named Mudikhomu Primary School for a period of 8 years from R - Grade 7")
    st.image(
        "https://scontent.fpry1-1.fna.fbcdn.net/v/t39.30808-6/295874465_570446797954179_2370252023949522119_n.jpg?stp=dst-jpg_s960x960_tt6&_nc_cat=102&ccb=1-7&_nc_sid=cc71e4&_nc_ohc=xIMnDJbgQ6gQ7kNvwF2syD-&_nc_oc=Adm72d-i7i7omA95Gi88f5liJJgKXjmRSZLbpPH_iMS2a41YkxIpNiQlyqQI_fFfLK4&_nc_zt=23&_nc_ht=scontent.fpry1-1.fna&_nc_gid=4uEJr1W-rvOsLfNG13LNog&oh=00_AftMp5GQFQ0E2W_bRfx59uArWuee34kdMJPvTanKUxRIGA&oe=6985B69B"
        )
    st.write("### Continued to")
    st.write("Mulima Secondary School for the duration of 2 years, from grade 8 - grade 9")
    st.image(
        "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTJTDvpC2cpFNjJzmJ1GzbDQN0knBEkBsyzYA&s"
        )
    st.write("### Changed to")
    st.write("Tshinange Secondary School where i completed my metric. Continued from Grade 10 to Metric")
    st.image(
        "https://idt.org.za/wp-content/uploads/2023/01/Thinange-Secondary-School-03.jpg"
        )
    
    st.write("### Tertiary")
    st.write("I began my tertiary studies at University of limpopo")
    st.image(
        "https://www.ul.ac.za/wp-content/uploads/2023/10/Campus.png"
        )
    st.write("where i completed my undergraduate degree in BSs(Mathematical Science)")
    st.write()
    st.write()
    st.write("### Currently")
    st.write("I am aiming to obtain an honours degree in Computer Science")
    st.write()
    st.write()
    st.write("### The End for NOW")
elif menu == "ARCHIEVEMENTS":
    st.title("ARCHIEVEMENTS")
    st.write("### Completed Metric with avarage of 70")
    st.write("### BSC(Mathematical Science), 3yrs undergraduate degree")
    st.write("### Built a wall with rocks")
    image1 = Image.open("Rock wall1.jpeg")
    image2 = Image.open("Rock wall2.jpeg")
    
    st.image(image1)
    st.image(image2, caption = "That's the family dog, JJ")
else:
    st.title("Contact")
    st.write("**Email:** 202251295@myturf.ul.ac.za")