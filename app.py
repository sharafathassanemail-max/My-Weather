import streamlit as st
import requests
import json
from datetime import datetime

st.set_page_config(
    page_title="My Weather App",
    page_icon="☀️",
    layout="centered",
)

st.title("My Weather App 🌤️")

with st.sidebar:
    st.header("Settings")

    api_key = st.text_input(
        "Enter API Key",
        placeholder="Enter your API Key Here"
    )

col1, col2 = st.columns((3, 1))

with col1:
    city = st.text_input(
        "Enter City Name",
        placeholder="eg: Lahore, London, etc",
        value="Karachi"
    )

with col2:
    units = st.selectbox(
        "Units",
        options=["Centigrade", "Fahrenheit"],
        index=0
    )

units_system = "metric" if units == "Centigrade" else "imperial"

search_btn = st.button(
    "Get Weather",
    type="primary",
    use_container_width=True
)

def get_weather(city_name, api_key, units_system):

    base_url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city_name,
        "appid": api_key,
        "units": units_system
    }

    try:

        response = requests.get(
            base_url,
            params=params,
            timeout=10
        )

        if response.status_code == 200:
            return response.json(), None

        elif response.status_code == 401:
            return None, "Invalid API Key"

        elif response.status_code == 404:
            return None, f"Invalid CITY Name! City '{city_name}' not found"

        else:
            return None, "Something went wrong"

    except requests.exceptions.ConnectionError:
        return None, "No Internet Connection"

    except requests.exceptions.Timeout:
        return None, "Request Timeout"

    except Exception as e:
        return None, f"An error occurred: {str(e)}"

if search_btn:

    if api_key == "":
        st.warning("Please Enter API Key in the sidebar")
    elif not city:
        st.warning("Please Enter City Name!")


    else:

        with st.spinner("Fetching Weather Data For your city..."):
            weather_data, error_msg = get_weather(city.strip(), api_key, units_system)

        if error_msg:
            st.error(error_msg)
        else:
            st.success(f"Wearher data Fetched Successfully ")

            #Stract data
            temp = weather_data['main']['temp']
            humidity = weather_data['main']['humidity']
            feels_like = weather_data['main']['feels_like']
            pressure = weather_data['main']['pressure']


            weather_description = weather_data['weather'][0]['description'].title()
            weather_icon = weather_data['weather'][0]['icon']

            wind_speed = weather_data['wind']['speed']

            city_name = weather_data['name']
            country = weather_data['sys']['country']

            #main weather info

            col1, col2, col3 = st.columns((2, 1, 1))
            with col1:
                st.markdown(f"### {temp} °{'C' if units_system == 'metric' else 'F'}")
                st.markdown(f"***feels like:*** {feels_like} °{'C' if units_system == 'metric' else 'F'}")
                st.markdown(f"***{weather_description}***")
            with col2:
                icon_url=f"http://openweathermap.org/img/wn/{weather_icon}@2x.png"
                st.image(icon_url,width=100)

            with col3:
                st.metric("Humidity",f"{humidity}%")

            # Additional Details
            col1,col2,col3,col4=st.columns(4)

            with col1:
                st.metric("Wind Speed",f"{wind_speed} m/s")
            with col2:
                clouds=weather_data.get('clouds', {}).get('all', 'N/A')
