import os
from dotenv import load_dotenv
import google.generativeai as genai

# 1. Load the API key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 2. Configure the API
genai.configure(api_key=api_key)

# 3. Initialize the model (Flash-Lite is best for free-tier speed)
model = genai.GenerativeModel('gemini-2.5-flash-lite')

def monitor_health_data(sensor_json):
    prompt = f"""
    You are a smart disease monitoring assistant. 
    Analyze this sensor data and provide a brief health insight:
    {sensor_json}
    """
    response = model.generate_content(prompt)
    return response.text

# Example test
data = '{"heart_rate": 105, "temp": 38.5, "spo2": 94}'
print(monitor_health_data(data))