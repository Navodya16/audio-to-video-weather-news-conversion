import spacy
import re
import requests
import json
import geopandas as gpd
import matplotlib.pyplot as plt
from PIL import Image
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import nltk.data
from nltk.tokenize import sent_tokenize
import random
import os

nlp = spacy.load("en_core_web_sm")

#list of locations, weather conditions, times
provinces = ["Central", "Eastern", "East", "North-Central", "North", "Northern","North-Western","Sabaragamuwa","Southern","Uva","Western"]
districts = ["Ampara","Anuradhapura","Badulla","Batticaloa","Colombo","Galle","Gampaha","Hambantota","Jaffna","Kalutara","Kandy","Kegalle","Kilinochchi","Kurunegala","Mannar","Matale","Matara","Moneragala","Mullaitivu","Nuwara Eliya","Nuwara","Nuwara-Eliya","Polonnaruwa","Puttalam","Ratnapura","Trincomalee","Vavuniya"]
weather_conditions = ["shower", "flood", "cyclone", "misty", "mist", "cloudy", "cloud", "sunny", "thunder", "thunderstorm", "wind", "windy", "rainy", "rain", "rainfall", "foggy", "fog", "thundershower", "rough"]
times = ["morning", "afternoon", "evening", "night"]
# is_weather_transition = False

related_conditions = {
        ("foggy", "misty", "fog", "mist"): "misty",
        ("rain", "rainfall", "rainy", "shower"): "rain",
        ("cloudy", "cloud", "windy", "wind"): "wind",
        ("thundershower", "thunder", "thunderstorm"): "thundershower",
        ("flood"): "flood",
        ("sunny"): "sunny",
        ("cyclone"): "cyclone",
        ("rough"): "rough",
        # Add other related conditions as needed
}
# Define icon paths for each weather condition
icon_paths = {
    'shower': 'weatherConditionsImages/rain.png',
    'rainy': 'weatherConditionsImages/rain.png',
    'rain': 'weatherConditionsImages/rain.png',
    'flood': 'weatherConditionsImages/flood.png',
    'cyclone': 'weatherConditionsImages/cyclone.webp',
    'misty': 'weatherConditionsImages/misty.png',
    'foggy': 'weatherConditionsImages/misty.png',
    'cloudy': 'weatherConditionsImages/cloudy.png',
    'wind': 'weatherConditionsImages/cloudy.png',
    'sunny': 'weatherConditionsImages/sunny.webp',
    'thunder': 'weatherConditionsImages/thunder.png',
    'thundershower': 'weatherConditionsImages/thunder.png',
    'rough': 'weatherConditionsImages/rough.png'
}

#example sentences
sentence1 = "There will be several rainy seasons in Eastern and Uva provinces and Polonnaruwa, Matale and Nuwara Eliya districts."
sentence2 = "Rain or thundershowers may occur in Western and Sabaragamuwa provinces and Galle and Matara districts after around 2.00 pm."
sentence3 = "Foggy conditions can be expected at some places in the Central, Sabaragamuwa and Western provinces, and rain will occur in the morning in Galle and Matara districts."
sentence4 = """There will be several rainy seasons in Eastern and Uva provinces and Polonnaruwa, Matale and Nuwara Eliya districts. 
                Light rain may occur in Northern Province and Anuradhapura district. 
                Rain or thundershowers may occur at a few places in Western and Sabaragamuwa provinces and Galle and Matara districts after around 2.00 pm. 
                Moderate gusty winds of around 30-40 kmph can be expected at times in Central, Uva and Eastern Provinces. 
                Foggy conditions can be expected in Western and Sabaragamuwa provinces and Galle and Matara districts in the morning."""

def extract_all_entities(sentence, districts, provinces):
    sentence = sentence.replace(',', ' ') # Remove commas from the sentence
    sentence = sentence.replace('(', '').replace(')', '')
    words = sentence.split() # Split the sentence into words
    entities = []
    i = 0
    while i < len(words):
        word = words[i]
        lowercase_word = word.lower()
        #print(lowercase_word)
        doc = nlp(lowercase_word)
        lemmatized_word = doc[0].lemma_
        #print(lemmatized_word)
        # Check if the word is a district or province
        if lowercase_word in [district.lower() for district in districts] or lowercase_word in [province.lower() for province in provinces]:
            # Check if the next word (if exists) combines with the current word to form a compound location name
            if i < len(words) - 1:
                combined_word = f"{lowercase_word}-{words[i+1].lower()}"
                combined_word2 = f"{lowercase_word} {words[i+1].lower()}"
                if combined_word in [district.lower() for district in districts] or combined_word in [province.lower() for province in provinces] or combined_word2 in [district.lower() for district in districts] or combined_word2 in [province.lower() for province in provinces]:
                    #entities.append(combined_word.title())
                    entities.append(combined_word.title() if "-" in combined_word else combined_word2.title())
                    i += 1
                    continue  # Skip to the next iteration
            entities.append(word.title())  # Append the original word
        if lemmatized_word in [weather_condition.lower() for weather_condition in weather_conditions]:
          entities.append(lemmatized_word)
        if lemmatized_word in [time.lower() for time in times]:
          entities.append(lemmatized_word)
        if re.match(r'\b\d+(\.\d+)?\b', word, re.IGNORECASE):
          entities.append(word + ' ' +words[i + 1])  # Append the time-like pattern

        i += 1

    return entities

'''def create_dictionary(entities):
    city_weather_mapping = {weather: {'cities': [], 'wind_speed': [], 'rainfall': [], 'time':[] } for weather in weather_conditions}
    current_weather = None  # Variable to keep track of the current weather condition
    for entity in entities:
        if entity in weather_conditions:  # If entity is a weather condition
            current_weather = entity  # Update current weather condition
            if current_weather not in city_weather_mapping:  # Ensure weather condition is not already in the mapping
                city_weather_mapping[current_weather] = []  # Initialize list for cities under current weather condition
        elif current_weather is not None:  # If entity is a city and a weather condition has been encountered
            if entity in districts or entity in provinces:
                city_weather_mapping[current_weather]['cities'].append(entity)
            elif entity in times:
                city_weather_mapping[current_weather]['time'].append(entity)
            elif 'kmph' in entity:
                city_weather_mapping[current_weather]['wind_speed'].append(entity)
            elif 'a.m' in entity or 'am' in entity or 'p.m' in entity or 'pm' in entity:
                city_weather_mapping[current_weather]['time'].append(entity)
            else:
                city_weather_mapping[current_weather]['rainfall'].append(entity)
    return city_weather_mapping'''

def create_dictionary(entities):
    # global is_weather_transition
    city_weather_mapping = {weather: {'cities': [], 'wind_speed': [], 'rainfall': [], 'time':[] } for weather in weather_conditions}
    # city_weather_mapping = {"": {'cities': [], 'wind_speed': [], 'rainfall': [], 'time':[] }}
    # city_weather_mapping = {}
    weather_events = []  # Variable to keep track of the current weather condition
    locations = [] #variable to keep track of locations
    time_list = []
    wind_speeds = []
    rainfalls = []
    for entity in entities:
        matching_conditions = [condition for condition in related_conditions.keys() if entity in condition]
        if matching_conditions:
            primary_condition = related_conditions[matching_conditions[0]]
            weather_events.append(primary_condition)
        #if entity in weather_conditions:  
            #weather_events.append(entity)
        elif entity in districts or entity in provinces:
            locations.append(entity)
        elif entity in times:
            time_list.append(entity)
        elif 'kmph' in entity or 'km/h' in entity:
            wind_speeds.append(entity)
        elif 'a.m' in entity or 'am' in entity or 'p.m' in entity or 'pm' in entity:
            time_list.append(entity)
        elif 'mm' in entity:
            rainfalls.append(entity)

    '''iterator = 0
    if len(weather_events) >1:
        is_weather_transition = True
        for weather in weather_events:
            city_weather_mapping[weather]['cities'] = locations
            city_weather_mapping[weather]['time'] = time_list[iterator]
            # city_weather_mapping[weather]['wind_speed'] = wind_speeds[iterator]
            # city_weather_mapping[weather]['rainfall'] = rainfalls[iterator]
            iterator += 1
    else:
        for weather in weather_events:
            city_weather_mapping[weather]['cities'] = locations
            city_weather_mapping[weather]['time'] = time_list
            city_weather_mapping[weather]['wind_speed'] = wind_speeds
            city_weather_mapping[weather]['rainfall'] = rainfalls'''

    for weather in weather_events:
        city_weather_mapping[weather]['cities'] = locations
        city_weather_mapping[weather]['time'] = time_list
        city_weather_mapping[weather]['wind_speed'] = wind_speeds
        city_weather_mapping[weather]['rainfall'] = rainfalls

    #remove empty lists
    city_weather_mapping = {k: v for k, v in city_weather_mapping.items() if any(v[key] for key in ['cities', 'wind_speed', 'rainfall', 'time'])}
    # return city_weather_mapping, is_weather_transition
    return city_weather_mapping

def print_weather_mapping_dictionary(city_weather_mapping):
    for weather, info in city_weather_mapping.items():
        if any(info[key] for key in ['cities', 'wind_speed', 'rainfall', 'time']):  # Check if any list contains data
            print(weather + ":")
            if info['cities']:
                print("  Cities:", info['cities'])
            if info['wind_speed']:
                print("  Wind Speed:", info['wind_speed'])
            if info['rainfall']:
                print("  Rainfall:", info['rainfall'])
            if info['time']:
                print("  Time:", info['time'])

# Function to fetch coordinates for a given city using OpenStreetMap Nominatim
def get_city_coordinates(city):
    url = f"https://nominatim.openstreetmap.org/search?q={city}, Sri Lanka&format=json"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data:
            lat = float(data[0]['lat'])
            lon = float(data[0]['lon'])
            return [lat, lon]
    return None

'''def display_map(dictionary):
    #geojson_file = 'D:/sem 7/engineering_project/Sawan 0.0.1v Deaf assistant Solutions/map_creation/srilanka.geojson'

    script_dir = os.path.dirname(os.path.abspath(__file__))
    geojson_file = os.path.join(script_dir, "srilanka.geojson")


    if not os.path.exists(geojson_file):
        print(f"Error: GeoJSON file '{geojson_file}' not found.")
        return None

    sri_lanka_data = gpd.read_file(geojson_file)  # Load Sri Lanka shapefile or GeoJSON data
    fig, ax = plt.subplots(figsize=(10, 10))
    sri_lanka_data.plot(ax=ax, color='white', edgecolor='black')
    #ax.set_title("Sri Lanka Map")
    plotted_cities = set() # Track cities that have already been plotted
    # Iterate over city_weather_mapping dictionary
    for weather_condition, weather_info in dictionary.items():
        cities = weather_info['cities']
        for idx, city in enumerate(cities):
            # Check if the city has already been plotted
            if city in plotted_cities:
                continue
            coordinates = get_city_coordinates(city)
            if coordinates:
                # Load and resize custom marker image based on weather condition
                imgpath = icon_paths.get(weather_condition)
                image_path = os.path.join(script_dir, imgpath)
                print("Absolute filepath to images:", image_path)
                # image_path = icon_paths.get(weather_condition)
                if image_path:
                    custom_marker = Image.open(image_path)
                    custom_marker = custom_marker.resize((20, 20))  # Adjust the size as needed

                    # Adjust x-coordinate based on index to prevent overlapping
                    x_offset = (idx - len(cities) // 2) * 0.01 # Center the markers around the city
                    adjusted_lon = coordinates[1] + x_offset

                    # Add custom marker image at the adjusted coordinate
                    imagebox = OffsetImage(custom_marker)
                    ab = AnnotationBbox(imagebox, (adjusted_lon, coordinates[0]), frameon=False)
                    ax.add_artist(ab)

                    # Add text label at the specified coordinate
                    #ax.text(adjusted_lon, coordinates[0], city, fontsize=6, color='black', ha='center', va='top')
                    ax.text(adjusted_lon, coordinates[0], f"\n{city}", fontsize=8, color='black', ha='center', va='top', weight='bold')
                    
                    # Add the city to the set of plotted cities
                    plotted_cities.add(city)
    plt.axis('off')  # Turn off axis
    #plt.show() # Show the plot
    return fig'''

'''def display_map(dictionary):
    geo_df = gpd.read_file('district_coordinates/LKA_adm1.shp')
    geo_df.set_index(geo_df["ID_1"].astype(int), inplace=True)
    geo_df.loc[geo_df['NAME_1'] == 'Nuwara Eliya', 'NAME_1'] = 'Nuwara-Eliya'

    geo_df['color'] = 'white'
    geo_df['edgecolor'] = 'gray'
    fig, ax = plt.subplots(figsize=(10, 10))
    
    plotted_cities = set() 
    
    for weather_condition, weather_info in dictionary.items():
        cities = weather_info['cities']
        for entity in cities:
            random_color = "#{:06x}".format(random.randint( 0xFFCCCC ,0xFFE5E5 ))  # Generate a random hex color
            geo_df.loc[geo_df['NAME_1'] == entity, 'color'] = random_color
        for idx, row in geo_df.iterrows():
            geo_df.loc[idx:idx].plot(ax=ax, color=row['color'], edgecolor=row['edgecolor'])

        def add_custom_marker(image_path, xy, annotation_text, zoom):
            img = Image.open(image_path)
            img.thumbnail((50, 50))  # Resize the image if needed
            imagebox = OffsetImage(img, zoom=zoom)
            ab = AnnotationBbox(imagebox, xy, frameon=False)
            ax.add_artist(ab)
            # Annotate text along with the image
            ax.annotate(annotation_text, xy=xy, xytext=(3, 3), textcoords='offset points', 
                        horizontalalignment='center', fontsize=9, color='black',fontweight='bold')
            
        geo_df['coords'] = geo_df['geometry'].apply(lambda x: x.representative_point().coords[:])
        geo_df['coords'] = geo_df['coords'].apply(lambda x: x[0])  # Extracting the coordinates tuple

        image_path = icon_paths.get(weather_condition)
        if image_path:
            for city in cities:
                for idx, row in geo_df.iterrows():
                    if row['NAME_1'] == city:
                        add_custom_marker(image_path, row['coords'], city, zoom=0.5)  # Adjust zoom here
                        plotted_cities.add(city)

    minx, miny, maxx, maxy = geo_df.total_bounds
    ax.set_aspect('equal')
    ax.set_xlim(minx - 0.1, maxx + 0.1)
    ax.set_ylim(miny - 0.1, maxy + 0.1)
                        
    plt.axis('off')
    #plt.show() # Show the plot
    return fig '''

def display_map(dictionary):
    script_dir = r"E:\Projects\FYP\Sawan 0.0.1v Deaf assistant Solutions\map_creation"
    geo_df_path = os.path.join(script_dir, "district_coordinates/LKA_adm1.shp")
    geo_df = gpd.read_file(geo_df_path)
    #geo_df = gpd.read_file("district_coordinates/LKA_adm1.shp")
    geo_df.set_index(geo_df["ID_1"].astype(int), inplace=True)
    geo_df.loc[geo_df['NAME_1'] == 'Nuwara Eliya', 'NAME_1'] = 'Nuwara-Eliya'

    geo_df['color'] = 'white'
    geo_df['edgecolor'] = 'gray'
    fig, ax = plt.subplots(figsize=(2, 3))

    plotted_cities = set()

    for weather_condition, weather_info in dictionary.items():
        cities = weather_info['cities']
        for entity in cities:
            random_color = "#{:06x}".format(random.randint(0xFFCCCC, 0xFFE5E5))  # Generate a random hex color
            geo_df.loc[geo_df['NAME_1'] == entity, 'color'] = random_color
        for idx, row in geo_df.iterrows():
            geo_df.loc[idx:idx].plot(ax=ax, color=row['color'], edgecolor=row['edgecolor'])

        def add_custom_marker(image_path, xy, annotation_text, zoom):
            img = Image.open(image_path)
            img.thumbnail((20, 20))  # Resize the image if needed
            imagebox = OffsetImage(img, zoom=zoom)
            ab = AnnotationBbox(imagebox, xy, frameon=False)
            ax.add_artist(ab)
            # Annotate text along with the image
            ax.annotate(annotation_text, xy=xy, xytext=(3, 3), textcoords='offset points',
                        horizontalalignment='center', fontsize=5, color='black', fontweight='bold')

        geo_df['coords'] = geo_df['geometry'].apply(lambda x: x.representative_point().coords[:])
        geo_df['coords'] = geo_df['coords'].apply(lambda x: x[0])  # Extracting the coordinates tuple

        imgpath = icon_paths.get(weather_condition)
        image_path = os.path.join(script_dir, imgpath)
        if image_path:
            for city in cities:
                for idx, row in geo_df.iterrows():
                    if row['NAME_1'] == city:
                        add_custom_marker(image_path, row['coords'], city, zoom=0.5)  # Adjust zoom here
                        plotted_cities.add(city)

    minx, miny, maxx, maxy = geo_df.total_bounds
    ax.set_aspect('equal')
    ax.set_xlim(minx, maxx )
    ax.set_ylim(miny, maxy )


    plt.axis('off')
    #plt.show() # Show the plot
    return fig

def sentence_split_from_paragraph(paragraph):
    #sentences = paragraph.splitlines()
    #tokenizer = nltk.data.load('tokenizers/punkt/PY3/english.pickle')
    
    #sentences = sent_tokenize(paragraph) # this is using nltk tokenize method

    custom_abbrev_types = set([
        'a.m.', 'p.m.'
    ])

    tokenizer = nltk.tokenize.punkt.PunktSentenceTokenizer()
    tokenizer._params.abbrev_types.update(custom_abbrev_types)
    sentences = tokenizer.tokenize(paragraph)
    
    '''for sentence in sentences:
        print(sentence)'''
    
    return sentences

def dislpay_generated_maps(paragraph):
    sentences = sentence_split_from_paragraph(paragraph)
    for sentence in sentences:
        print(sentence.strip()) 
        entities = extract_all_entities(sentence, districts, provinces) # Extract locations from the sentence
        print(entities)
        dictionary = create_dictionary(entities)
        print_weather_mapping_dictionary(dictionary)
        #display_map(dictionary)
        fig = display_map(dictionary)
        plt.show()

if __name__ == "__main__":
    dislpay_generated_maps(sentence4)

