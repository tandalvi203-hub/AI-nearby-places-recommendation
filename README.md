🧠 AI-Smart Nearby Places Recommendation System

An AI-driven, location-based web application that recommends nearby cafes, hospitals, and restaurants based on user proximity, ratings, and distance.
This project is developed as a demo system for Mumbai city using a fixed user location (Mumbai center) and deployed using Streamlit Cloud.
<br><br>
<br>

📌 Project Overview

Finding the most suitable nearby places can be challenging due to the availability of multiple options with varying distances and ratings. This project addresses the problem by providing top-5 nearby recommendations using location data, user ratings, and distance calculations, presented through an interactive web interface and map visualization.
<br><br>
<br>

🎯 Objectives

Recommend top-5 nearby places based on category selection

Calculate distance using geographic coordinates

Display results in both tabular and map view

Provide an intuitive and interactive user interface

Deploy the application for real-time access
<br><br>
<br>

🧩 Features

📍 Location-based recommendations

☕ Category selection: Cafe, Hospital, Restaurant

⭐ Rating-based ranking

📏 Distance calculation from user location

🗺️ Interactive map with:

Always-visible place names

Hover tooltips showing rating and distance

🌐 Live deployed web application
<br><br>
<br>

🏗️ System Development Approach

Data Collection

Pre-collected dataset containing place name, category, latitude, longitude, and ratings for Mumbai.

Data Processing

Filter places based on selected category

Compute distance from user location using geodesic formula

Recommendation Logic

Sort places by:

Higher rating (descending)

Shorter distance (ascending)

Select top-5 recommendations

Visualization

Display results in table format

Plot locations on an interactive map using PyDeck

Deployment

Version control using GitHub

Deployed using Streamlit Cloud
<br><br>
<br>

🧠 Algorithm Used

Geodesic Distance Calculation

Calculates real-world distance between two geographic points (latitude & longitude)

Sorting Algorithm

Primary key: Rating (descending)

Secondary key: Distance (ascending)
<br><br>
<br>

🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
Pandas	Data manipulation and analysis
Geopy	Distance calculation between coordinates
Streamlit	Interactive web application
PyDeck	Map visualization with labels and hover details
GitHub	Version control and project hosting
Streamlit Cloud	Application deployment
<br><br>
<br>

📍 User Location Assumption

User location is fixed at Mumbai city center

This assumption is used only for demo and academic purposes

Latitude: 19.0760  
Longitude: 72.8777
<br><br>
<br>

🚀 Live Deployment

🔗 Live Application:
https://ai-nearby-places-recommendation-mgo5ebgbbansfv83pn6sbx.streamlit.app/
<br><br>
<br>

📂 Project Structure
AI-nearby-places-recommendation/
│
├── app.py                 # Main Streamlit application
├── Dataset_Mumbai.csv     # Dataset file
├── requirements.txt       # Python dependencies
├── README.md    
├── AI_Smart_Nearby_Places_Recommende.ipynb
├── AI_Project_Internship_EdunetFoundation.pptx
<br><br>
<br>

📊 Results

Successfully recommends top-5 nearby places

Accurate distance calculation from user location

Clean and interactive UI

Map visualization enhances user understanding
<br><br>
<br>

🔮 Future Scope

Use real-time GPS location instead of fixed location

Add more categories (ATMs, pharmacies, malls, etc.)

Integrate Google Maps API for navigation

Include user login and preference learning

Add review sentiment analysis
<br><br>
<br>

📚 References

Streamlit Documentation – https://docs.streamlit.io

Pandas Documentation – https://pandas.pydata.org/docs

Geopy Documentation – https://geopy.readthedocs.io

PyDeck Documentation – https://deckgl.readthedocs.io

GitHub – https://github.com
<br><br>
<br>

👩‍💻 Author

Tanvi H. S. Dalvi
Second Year – Data Science
B. K. Birla College of Arts, Science & Commerce, Kalyan
