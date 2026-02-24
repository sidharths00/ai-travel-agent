from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import date
from app.services.travel_service import TravelService

router = APIRouter()
travel_service = TravelService()

class FlightSearch(BaseModel):
    origin: str
    destination: str
    departure_date: date
    return_date: Optional[date] = None
    adults: int = 1
    max_price: Optional[float] = None

class HotelSearch(BaseModel):
    city: str
    check_in: date
    check_out: date
    adults: int = 1
    max_price: Optional[float] = None

@router.post("/flights/search")
async def search_flights(search: FlightSearch):
    try:
        flights = await travel_service.search_flights(
            origin=search.origin,
            destination=search.destination,
            departure_date=search.departure_date,
            return_date=search.return_date,
            adults=search.adults,
            max_price=search.max_price
        )
        return {"flights": flights}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/hotels/search")
async def search_hotels(search: HotelSearch):
    try:
        hotels = await travel_service.search_hotels(
            city=search.city,
            check_in=search.check_in,
            check_out=search.check_out,
            adults=search.adults,
            max_price=search.max_price
        )
        return {"hotels": hotels}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
