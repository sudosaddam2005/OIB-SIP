async function getWeather() {
  const city = document.getElementById("city").value;
  const result = document.getElementById("result");

  result.textContent = "Fetching weather data... 🌍";

  try {
    const response = await fetch(`http://127.0.0.1:5000/weather?city=${city}`);
    const data = await response.json();

    if (data.error) {
      result.textContent = "❌ " + data.error;
    } else {
      result.textContent = `
🌍 ${data.city}, ${data.country}
🌡️ Temp: ${data.temp_c}°C
💧 Humidity: ${data.humidity}%
💨 Wind: ${data.wind_kph} kph
☁️ Cloud: ${data.cloud}%
🕒 Local Time: ${data.local_time}
      `;
    }
  } catch (err) {
    result.textContent = "⚠️ Error fetching data: " + err;
  }
}
