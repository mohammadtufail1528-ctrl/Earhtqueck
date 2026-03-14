import requests
import streamlit as at



at.write("#" *100)
at.write("Earhtqueck....show details ")
star_date=at.text_input("Enter satart_date...")
end_date=at.text_input("Enter end_dates.....")
minimum_mignitutde=at.text_input("Enter minimum_magnitutdes...")
is_clicked=at.button("search",type="primary",use_container_width=True)

res= requests.get(url=f"https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&{star_date}&{end_date}&{minimum_mignitutde}")

if is_clicked:
 if res.status_code==200:
    data= res.json()
    features=data['features']
    at.write("Blow are the earthquecks responses")
    for entry in features:
        at.write(entry['properties']['place'])
    
    

