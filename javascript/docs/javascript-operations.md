# Crawlora Flightradar24 JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `15`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| flightradar24 | `flightradar24.aircraft` | `flightradar24-aircraft` | `GET /flightradar24/aircraft` | `registration` (query string required)<br>`date` (query string)<br>`page` (query number) | `ApiKeyAuth` | `Flightradar24AircraftResponse` |  |
| flightradar24 | `flightradar24.aircraftFamilies` | `flightradar24-aircraft-families` | `GET /flightradar24/aircraft/families` | none | `ApiKeyAuth` | `Flightradar24AircraftFamiliesResponse` |  |
| flightradar24 | `flightradar24.airline` | `flightradar24-airline` | `GET /flightradar24/airline` | `airline` (query string required) | `ApiKeyAuth` | `Flightradar24AirlineResponse` |  |
| flightradar24 | `flightradar24.airlines` | `flightradar24-airlines` | `GET /flightradar24/airlines` | none | `ApiKeyAuth` | `Flightradar24AirlinesResponse` |  |
| flightradar24 | `flightradar24.airport` | `flightradar24-airport` | `GET /flightradar24/airport` | `code` (query string required)<br>`plugin` (query "details" \| "flightdiary" \| "schedule" \| "weather" \| "runways" \| "satelliteImage" \| "scheduledRoutesStatistics")<br>`satellite_scale` (query "1" \| "2" \| "4")<br>`schedule_mode` (query "arrivals" \| "departures")<br>`schedule_timestamp` (query number)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `Flightradar24AirportResponse` |  |
| flightradar24 | `flightradar24.airportOverview` | `flightradar24-airport-overview` | `GET /flightradar24/airport/overview` | `code` (query string required) | `ApiKeyAuth` | `Flightradar24AirportOverviewResponse` |  |
| flightradar24 | `flightradar24.airports` | `flightradar24-airports` | `GET /flightradar24/airports` | none | `ApiKeyAuth` | `Flightradar24AirportsResponse` |  |
| flightradar24 | `flightradar24.airportsCountry` | `flightradar24-airports-country` | `GET /flightradar24/airports/country` | `country` (query string required)<br>`state` (query string) | `ApiKeyAuth` | `Flightradar24AirportsCountryResponse` |  |
| flightradar24 | `flightradar24.airportDisruptions` | `flightradar24-airport-disruptions` | `GET /flightradar24/airports/disruptions` | `continent` (query "worldwide" \| "europe" \| "north-america" \| "south-america" \| "asia" \| "africa" \| "oceania" \| "antarctica")<br>`period` (query "live" \| "today" \| "yesterday" \| "tomorrow")<br>`type` (query "arrivals" \| "departures" \| "both")<br>`indices` (query boolean) | `ApiKeyAuth` | `Flightradar24AirportDisruptionsResponse` |  |
| flightradar24 | `flightradar24.airportTrafficStats` | `flightradar24-airport-traffic-stats` | `GET /flightradar24/airports/traffic-stats` | `limit` (query number) | `ApiKeyAuth` | `Flightradar24AirportTrafficStatsResponse` |  |
| flightradar24 | `flightradar24.flight` | `flightradar24-flight` | `GET /flightradar24/flight` | `flight` (query string required) | `ApiKeyAuth` | `Flightradar24FlightResponse` |  |
| flightradar24 | `flightradar24.flights` | `flightradar24-flights` | `GET /flightradar24/flights` | `query` (query string required)<br>`fetch_by` (query "flight" \| "reg" required)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `Flightradar24FlightsResponse` |  |
| flightradar24 | `flightradar24.flightHistory` | `flightradar24-flight-history` | `GET /flightradar24/flights/history` | `number` (query string required)<br>`date` (query string)<br>`page` (query number) | `ApiKeyAuth` | `Flightradar24FlightHistoryResponse` |  |
| flightradar24 | `flightradar24.find` | `flightradar24-find` | `GET /flightradar24/search` | `query` (query string required)<br>`limit` (query number)<br>`type` (query "airport" \| "operator" \| "live" \| "schedule" \| "aircraft") | `ApiKeyAuth` | `Flightradar24FindResponse` |  |
| flightradar24 | `flightradar24.statistics` | `flightradar24-statistics` | `GET /flightradar24/statistics` | none | `ApiKeyAuth` | `Flightradar24StatisticsResponse` |  |
