import requests
import json

class AmadeusAPI:
    def __init__(self, client_id, client_secret):
        self.client_id = client_id
        self.client_secret = client_secret
        self.access_token = self.get_access_token()

    def get_access_token(self):
        url = "https://test.api.amadeus.com/v1/security/oauth2/token"
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }
        data = {
            'grant_type': 'client_credentials',
            'client_id': self.client_id,
            'client_secret': self.client_secret
        }
        response = requests.post(url, headers=headers, data=data)
        return response.json().get('access_token')

    def get_iata_code(self, city):
        url = "https://test.api.amadeus.com/v1/reference-data/locations/cities"
        headers = {
            'Authorization': f'Bearer {self.access_token}'
        }
        params = {
            'keyword': city,
        }
        response = requests.get(url, headers=headers, params=params)
        return response.json()['data'][0]['iataCode']

    def search_flights(self, origin, destination, departure_date, adults=1, maxprice=None):
        url = "https://test.api.amadeus.com/v2/shopping/flight-offers"
        headers = {
            'Authorization': f'Bearer {self.access_token}'
        }
        params = {
            'originLocationCode': origin,
            'destinationLocationCode': destination,
            'departureDate': departure_date,
            'adults': adults
        }
        if maxprice:
            params['maxPrice']=maxprice

        response = requests.get(url, headers=headers, params=params)
        return response.json()

