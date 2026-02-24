from amadeus import Client
from app.config import get_settings
from typing import List, Dict, Optional
from datetime import date

settings = get_settings()

class TravelService:
    def __init__(self):
        self.amadeus = Client(
            client_id=settings.AMADEUS_API_KEY,
            client_secret=settings.AMADEUS_API_SECRET,
            hostname='test'  # Use test environment for development
        )

    async def search_flights(
        self,
        origin: str,
        destination: str,
        departure_date: date,
        return_date: Optional[date] = None,
        adults: int = 1,
        max_price: Optional[float] = None
    ) -> List[Dict]:
        try:
            # Search for one-way or round-trip flights
            if return_date:
                response = self.amadeus.shopping.flight_offers_search.get(
                    originLocationCode=origin,
                    destinationLocationCode=destination,
                    departureDate=departure_date.isoformat(),
                    returnDate=return_date.isoformat(),
                    adults=adults,
                    max=20  # Limit results
                )
            else:
                response = self.amadeus.shopping.flight_offers_search.get(
                    originLocationCode=origin,
                    destinationLocationCode=destination,
                    departureDate=departure_date.isoformat(),
                    adults=adults,
                    max=20
                )

            flights = []
            for offer in response.data:
                price = float(offer['price']['total'])
                if max_price and price > max_price:
                    continue
                
                flight = {
                    'id': offer['id'],
                    'price': price,
                    'currency': offer['price']['currency'],
                    'itineraries': []
                }

                for itinerary in offer['itineraries']:
                    segments = []
                    for segment in itinerary['segments']:
                        segments.append({
                            'departure': {
                                'airport': segment['departure']['iataCode'],
                                'time': segment['departure']['at']
                            },
                            'arrival': {
                                'airport': segment['arrival']['iataCode'],
                                'time': segment['arrival']['at']
                            },
                            'carrier': segment['carrierCode'],
                            'flight_number': segment['number']
                        })
                    flight['itineraries'].append(segments)
                
                flights.append(flight)

            return flights

        except Exception as e:
            print(f"Error searching flights: {e}")
            return []

    async def search_hotels(
        self,
        city: str,
        check_in: date,
        check_out: date,
        adults: int = 1,
        max_price: Optional[float] = None
    ) -> List[Dict]:
        try:
            # First, get city coordinates
            location_response = self.amadeus.reference_data.locations.get(
                keyword=city,
                subType=["CITY"]
            )

            if not location_response.data:
                raise ValueError(f"Could not find coordinates for city: {city}")

            city_data = location_response.data[0]
            latitude = city_data['geoCode']['latitude']
            longitude = city_data['geoCode']['longitude']

            # Search for hotels
            hotel_response = self.amadeus.shopping.hotel_offers.get(
                latitude=latitude,
                longitude=longitude,
                checkInDate=check_in.isoformat(),
                checkOutDate=check_out.isoformat(),
                adults=adults,
                radius=20,  # 20km radius
                radiusUnit='KM',
                paymentPolicy='NONE',
                includeClosed=False,
                bestRateOnly=True,
                view='FULL'
            )

            hotels = []
            for offer in hotel_response.data:
                price = float(offer['offers'][0]['price']['total'])
                if max_price and price > max_price:
                    continue

                hotel = {
                    'id': offer['hotel']['hotelId'],
                    'name': offer['hotel']['name'],
                    'rating': offer['hotel'].get('rating', 'N/A'),
                    'address': {
                        'street': offer['hotel']['address'].get('lines', [''])[0],
                        'city': offer['hotel']['address'].get('cityName', ''),
                        'country': offer['hotel']['address'].get('countryCode', '')
                    },
                    'price': price,
                    'currency': offer['offers'][0]['price']['currency'],
                    'room_type': offer['offers'][0].get('room', {}).get('type', 'Standard Room'),
                    'board_type': offer['offers'][0].get('boardType', 'Room Only'),
                    'amenities': offer['hotel'].get('amenities', []),
                    'available': True
                }
                
                hotels.append(hotel)

            return hotels

        except Exception as e:
            print(f"Error searching hotels: {e}")
            return []

    async def get_suggestions(self, travel_context: Dict) -> Dict:
        """Get travel suggestions based on the conversation context."""
        suggestions = {
            'flights': [],
            'hotels': []
        }

        try:
            if travel_context.get('destination') and travel_context.get('dates', {}).get('departure'):
                # Search flights if we have destination and dates
                departure_date = date.fromisoformat(travel_context['dates']['departure'])
                return_date = None
                if travel_context['dates'].get('return'):
                    return_date = date.fromisoformat(travel_context['dates']['return'])

                flights = await self.search_flights(
                    origin=travel_context.get('origin', 'NYC'),  # Default to NYC if not specified
                    destination=travel_context['destination'],
                    departure_date=departure_date,
                    return_date=return_date,
                    adults=travel_context.get('travelers', 1),
                    max_price=travel_context.get('budget')
                )
                suggestions['flights'] = flights[:5]  # Limit to top 5 suggestions

                # Search hotels for the same dates
                hotels = await self.search_hotels(
                    city=travel_context['destination'],
                    check_in=departure_date,
                    check_out=return_date or departure_date,
                    adults=travel_context.get('travelers', 1),
                    max_price=travel_context.get('budget')
                )
                suggestions['hotels'] = hotels[:5]  # Limit to top 5 suggestions

        except Exception as e:
            print(f"Error getting suggestions: {str(e)}")
            # Return empty suggestions if there's an error
            pass

        return suggestions
