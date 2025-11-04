# 🌦️ Weather App — OIB-SIP Internship Project

This is a simple **Weather Dashboard Application** built as part of the **Oasis Infobyte Internship (OIB-SIP)** program.  
The app allows users to get real-time weather information by entering the name of any city.

---

## 📂 Project Structure


---

## 🚀 Features

- 🌍 Search weather by city name  
- 🌡️ Displays temperature, humidity, condition, and wind speed  
- 🕒 Shows the local time of the location  
- ⚠️ Error handling for invalid cities or API issues  
- 💻 Clean and responsive UI

---

## 🛠️ Tech Stack

- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python (Flask)  
- **API Used:** [WeatherAPI](https://www.weatherapi.com/)  

---

## 🧭 How It Works

1. User enters a city name in the input field.  
2. Frontend sends a request to the backend endpoint `/weather?city=<city>`.  
3. Backend fetches data from WeatherAPI and returns JSON response.  
4. Frontend displays formatted weather information dynamically.
