import logging
import os
import requests

# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configure logging to save into logs/agent.log
logging.basicConfig(
    filename="logs/agent.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)

# Weather API endpoint with latitude and longitude coordinates
URL = "https://api.open-meteo.com/v1/forecast?latitude=12.87&longitude=74.88&current=temperature_2m"


def get_weather():
    # Send a GET request to fetch weather data from API
    response = requests.get(URL)
    data = response.json()
    # Extract and return the current temperature
    return data["current"]["temperature_2m"]


def main():
    logging.info("Weather Agent started.")

    # Step 1: Get the current temperature
    temperature = get_weather()
    logging.info("Temperature received: %s °C", temperature)

    # Step 2: Agent makes a decision based on the temperature
    if temperature > 30:
        decision = "It's hot. Stay hydrated."
    else:
        decision = "The weather is pleasant."

    logging.info("Decision: %s", decision)

    # Step 3: Display clean output on console
    print(f"Temperature: {temperature} °C")
    print(f"Decision: {decision}")

    logging.info("Weather Agent finished.")


if __name__ == "__main__":
    main()

