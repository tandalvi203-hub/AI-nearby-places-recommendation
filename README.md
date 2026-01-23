<h2>🧠 AI-Smart Nearby Places Recommendation System</h2>

An AI-driven, location-based web application that recommends nearby cafes, hospitals, and restaurants based on user proximity, ratings, and distance.
This project is developed as a demo system for Mumbai city using a fixed user location (Mumbai center) and deployed using Streamlit Cloud.
<br><br>
<br>

<h2>📌 Project Overview</h2>

Finding the most suitable nearby places can be challenging due to the availability of multiple options with varying distances and ratings. This project addresses the problem by providing top-5 nearby recommendations using location data, user ratings, and distance calculations, presented through an interactive web interface and map visualization.
<br><br>
<br>

<h2>🎯 Objectives</h2>

Recommend top-5 nearby places based on category selection

Calculate distance using geographic coordinates

Display results in both tabular and map view

Provide an intuitive and interactive user interface

Deploy the application for real-time access
<br><br>
<br>

<h2>🧩 Features</h2>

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

<h2>🏗️ System Development Approach</h2>

<h3>Data Collection:</h3> Pre-collected dataset containing place name, category, latitude, longitude, and ratings for Mumbai.

<h3>Data Processing:</h3> Filter places based on selected category. Compute distance from user location using geodesic formula

<h3>Recommendation Logic:</h3>
Sort places by:
  Higher rating (descending)
  Shorter distance (ascending)
  Select top-5 recommendations

<h3>Visualization:</h3> Display results in table format
Plot locations on an interactive map using PyDeck

<h3>Deployment:</h3> Version control using GitHub
Deployed using Streamlit Cloud
<br><br>
<br>

<h2>🧠 Algorithm Used</h2>

<h3>Geodesic Distance Calculation:</h3> Calculates real-world distance between two geographic points (latitude & longitude)

<h3>Sorting Algorithm</h3>

<h3>Primary key:</h3> Rating (descending)

<h3>Secondary key:</h3> Distance (ascending)
<br><br>
<br>

<h2>🛠 Technologies Used</h2>

<table>
  <tr>
    <th>Technology</th>
    <th>Purpose</th>
  </tr>
  <tr>
    <td>Python</td>
    <td>Core programming language</td>
  </tr>
  <tr>
    <td>Pandas</td>
    <td>Data manipulation and analysis</td>
  </tr>
  <tr>
    <td>Geopy</td>
    <td>Distance calculation between coordinates</td>
  </tr>
  <tr>
    <td>Streamlit</td>
    <td>Interactive web application and deployment</td>
  </tr>
  <tr>
    <td>PyDeck</td>
    <td>Map visualization with labels and hover details</td>
  </tr>
  <tr>
    <td>GitHub</td>
    <td>Version control and project hosting</td>
  </tr>
</table>

<br><br>
<br>

<h2>📍 User Location Assumption</h2>

User location is fixed at Mumbai city center

This assumption is used only for demo and academic purposes

Latitude: 19.0760  
Longitude: 72.8777
<br><br>
<br>

<h2>🚀 Live Deployment</h2>

🔗 Live Application:
https://ai-nearby-places-recommendation-mgo5ebgbbansfv83pn6sbx.streamlit.app/
<br><br>
<br>

<h2>📂 Project Structure</h2>
AI-nearby-places-recommendation/<br>
│  <br>
├── app.py                 <br>
├── Dataset_Mumbai.csv    <br>
├── requirements.txt       <br>
├── README.md    <br>
├── AI_Smart_Nearby_Places_Recommende.ipynb<br>
├── AI_Project_Internship_EdunetFoundation.pptx<br>
├── Interface_Screenshots.zip 
<br><br>
<br>

<h2>📊 Results</h2>

Successfully recommends top-5 nearby places

Accurate distance calculation from user location

Clean and interactive UI

Map visualization enhances user understanding
<br><br>
<br>

<h2>🔮 Future Scope</h2>

Use real-time GPS location instead of fixed location

Add more categories (ATMs, pharmacies, malls, etc.)

Integrate Google Maps API for navigation

Include user login and preference learning

Add review sentiment analysis
<br><br>
<br>

<h2>📚 References</h2>

Streamlit Documentation – https://docs.streamlit.io

Pandas Documentation – https://pandas.pydata.org/docs

Geopy Documentation – https://geopy.readthedocs.io

PyDeck Documentation – https://deckgl.readthedocs.io

<br><br>
<br>

<h2>👩‍💻 Author</h2>

Tanvi H. S. Dalvi
<br>
Second Year – Data Science
<br>
B. K. Birla College of Arts, Science & Commerce, Kalyan
