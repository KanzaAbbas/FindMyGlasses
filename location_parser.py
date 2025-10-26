import geopy
from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="gps-tracker")
location = geolocator.reverse("24.8607,67.0011")
print(location.address)