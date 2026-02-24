export interface Message {
  role: 'user' | 'assistant';
  content: string;
}

export interface FlightSegment {
  departure: {
    airport: string;
    time: string;
  };
  arrival: {
    airport: string;
    time: string;
  };
  carrier: string;
  flight_number: string;
}

export interface Flight {
  id: string;
  price: number;
  currency: string;
  itineraries: FlightSegment[][];
}

export interface Hotel {
  id: string;
  name: string;
  rating: string;
  address: {
    street: string;
    city: string;
    country: string;
  };
  price: number;
  currency: string;
  room_type: string;
  board_type: string;
  amenities: string[];
  available: boolean;
}

export interface TravelSuggestion {
  flights: Flight[];
  hotels: Hotel[];
}
