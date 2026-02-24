import {
  Box,
  Typography,
  Accordion,
  AccordionSummary,
  AccordionDetails,
  Card,
  CardContent,
  Chip,
} from '@mui/material';
import ExpandMoreIcon from '@mui/icons-material/ExpandMore';
import { TravelSuggestion } from '../types';
import { format } from 'date-fns';

interface Props {
  suggestions: TravelSuggestion;
}

const TravelSuggestions = ({ suggestions }: Props) => {
  return (
    <Box>
      <Typography variant="h6" gutterBottom>
        Travel Suggestions
      </Typography>

      {/* Flights */}
      <Accordion defaultExpanded>
        <AccordionSummary expandIcon={<ExpandMoreIcon />}>
          <Typography>Flight Options</Typography>
        </AccordionSummary>
        <AccordionDetails>
          {suggestions.flights.map((flight, index) => (
            <Card key={index} sx={{ mb: 2 }}>
              <CardContent>
                <Typography variant="subtitle1" gutterBottom>
                  ${flight.price} {flight.currency}
                </Typography>
                {flight.itineraries.map((itinerary, idx) => (
                  <Box key={idx} sx={{ mb: 1 }}>
                    <Typography variant="body2" color="text.secondary">
                      {idx === 0 ? 'Outbound' : 'Return'}
                    </Typography>
                    {itinerary.map((segment, segIdx) => (
                      <Box key={segIdx} sx={{ display: 'flex', alignItems: 'center', mb: 1 }}>
                        <Chip
                          label={segment.carrier}
                          size="small"
                          sx={{ mr: 1 }}
                        />
                        <Typography variant="body2">
                          {segment.departure.airport} →{' '}
                          {segment.arrival.airport}
                        </Typography>
                      </Box>
                    ))}
                  </Box>
                ))}
              </CardContent>
            </Card>
          ))}
        </AccordionDetails>
      </Accordion>

      {/* Hotels */}
      <Accordion defaultExpanded>
        <AccordionSummary expandIcon={<ExpandMoreIcon />}>
          <Typography>Hotel Options</Typography>
        </AccordionSummary>
        <AccordionDetails>
          {suggestions.hotels.map((hotel, index) => (
            <Card key={index} sx={{ mb: 2 }}>
              <CardContent>
                <Typography variant="subtitle1" gutterBottom>
                  {hotel.name}
                </Typography>
                <Typography variant="body2" color="text.secondary" gutterBottom>
                  {hotel.address.street}, {hotel.address.city}
                </Typography>
                <Typography variant="h6" gutterBottom>
                  ${hotel.price} {hotel.currency}
                </Typography>
                <Typography variant="body2">
                  {hotel.room_type} • {hotel.board_type}
                </Typography>
                <Box sx={{ mt: 1 }}>
                  {hotel.amenities.slice(0, 3).map((amenity, idx) => (
                    <Chip
                      key={idx}
                      label={amenity}
                      size="small"
                      sx={{ mr: 0.5, mb: 0.5 }}
                    />
                  ))}
                </Box>
              </CardContent>
            </Card>
          ))}
        </AccordionDetails>
      </Accordion>
    </Box>
  );
};

export default TravelSuggestions;
