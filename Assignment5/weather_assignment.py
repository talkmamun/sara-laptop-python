"""
Weather Assignment
Retrieves and displays current weather information for Dhaka
using the wttr.in API.
"""

import requests
import json
import os 


class cities():
   city_list = {
        "1": "dhaka", "2": "chittagong", "3": "khulna", "4": "rajshahi",
        "5": "sylhet", "6": "rangpur", "7": "barisal", "8": "mymensingh",
        
        "11": "new york", "12": "los angeles", "13": "chicago", "14": "houston",
        "15":"Alaska",  "18": "san diego",   "19": "dallas", 
        
        "31": "moscow", "32": "saint petersburg", 
        "36": "kazan",  "38": "omsk", "39": "samara", "41": "vladivostok", "42": "oymyakon",
        
        "43":"beijing", "44":"tokoyo", "45":"london", "46":"paris", "47":"berlin", "48":"madrid", "49":"rome", "50":"sydney",
        
        "51":"melbourne", "52":"brisbane", "53":"perth", "54":"adelaide", "55":"auckland", "56":"wellington", "57":"cape town", 
        "58":"durban", "59":"johannesburg", "60":"lagos", "61":"cairo", "62":"nairobi", "63":"macca" , "64":"Lhasa", }



def get_weather(city="Dhaka"):
    
    """Fetch weather data for a given city from the wttr.in API."""
    
    url = f"https://wttr.in/{city}?format=j1"

    try:
        # Send GET request to the API
        response = requests.get(url, timeout=10)

        # Raise an exception for HTTP errors (e.g., 404, 500)
        response.raise_for_status()

        # Parse the JSON response into a Python dictionary
        weather_data = json.loads(response.text)
        
        # print(f"Successfully fetched weather data for {city}. {weather_data}\n")
        # print(f"weatherdata[current_condition] = ", weather_data["current_condition"], "\n")
        # print(f"weatherdata[nearest_area] = ", weather_data["nearest_area"], "\n")
        # print(f"weatherdata[weather] = ", weather_data["weather"], "\n")
        # print(f"weatherdata[request] = ", weather_data["request"], "\n")
        # #print(f"weatherdata[ClimateAverages] = ", weather_data["ClimateAverages"], "\n")
        # #print(f"weatherdata[time_zone] = ", weather_data["time_zone"], "\n")
        # print(f"weatherdata[weather][0][astronomy] = ", weather_data["weather"][0]["astronomy"], "\n")
        
        return weather_data

    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None
    
    except json.JSONDecodeError:
        print("Error: Could not decode the API response as JSON.")
        return None


#------------------------------------------------------------------------
def display_weather(data, city="Dhaka"):
    
    """Extract and display relevant weather information."""
    if data is None:
        print("No weather data available to display.")
        return

    try:
        # Extract current condition data
        current = data["current_condition"][0]

        # Extract needed fields
        temperature = current["temp_C"]
        weather_desc = current["weatherDesc"][0]["value"]
        humidity = current["humidity"]
        wind_speed = current["windspeedKmph"]
        
        try:
            nearest_area = data["nearest_area"][0]["areaName"][0]["value"]
            country_name = data["nearest_area"][0]["country" ][0]["value"]
            
        except (KeyError, IndexError):
            nearest_area = city
            country_name = "Unknown"
    

        # Extract city name from nearest_area (falls back to passed city)
        try:
            nearest_area    = data["nearest_area"][0]["areaName"][0]["value"]
        except (KeyError, IndexError):
            nearest_area    = city

     

        # description = weather_desc
        
        # Step 5: Display the information
        print("==" * 20)
        print("          Weather Information   ")
        print("==" * 20)
        
        print(f"City Name           : {city}")
                
        print(f"Temperature         : {temperature} °C")
        print(f"Weather Description : {weather_desc}")
        print(f"Humidity            : {humidity} %")
        print(f"Wind Speed          : {wind_speed} km/h")
        
        print(f"Country             : {country_name}")
        print(f"City nearest_area   : {nearest_area}")
        print("==" * 20)
        
    except (KeyError, IndexError) as e:
        print(f"Error parsing weather data: Missing key {e}")


#------------------------------------------------------------------------
def get_city_choice(city_list):
   
    QUIT_KEYS = {"q", "0"}
    
    print("\nSelect a city from the menu or enter a custom city name :")
    
    # for key, value in CITY_MENU.items():
    #     print(f"{key}: {value.title()}") 
    
    # print("\nAvailable Cities:" , city_list.values())  # working 
    
    items = list(city_list.items())
    for i in range(0, len(items), 5):
       row = items[i:i+5]
       line = "".join(f"{k}:{v.title()}".ljust(24) for k, v in row)
       print(line.rstrip())
    
    print("\nEnter 'Q', 'q'  or '0' to quit.\n")
    
    choice = input("Enter your choice or custom city name: ")
    
    if choice in QUIT_KEYS:
        return choice 
    elif choice in city_list:
        return city_list[choice]  
    else:
       return choice




def main():
    
    print("Fetching weather information...\n")
    
    city="dhaka" 
    weather_data = get_weather(city.lower())
    display_weather(weather_data, city)
        
             
    while True:
        
        city = get_city_choice(cities.city_list)
                  
        if city.lower() in ['q', 'quit', '0']:
            print("Exiting the program.")
            break
    
        print(f"\nYou selected: {city}\n")     
        
        if not city.strip():
            print("\nInvalid input. Please enter a valid city name or menu number.")
            continue
        
        weather_data = get_weather(city.lower())
        display_weather(weather_data, city)
   

if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    main()
    print()