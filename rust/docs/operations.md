# Crawlora Flightradar24 Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `15`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| flightradar24 | `flightradar24.aircraft` | `flightradar24-aircraft` | `GET /flightradar24/aircraft` | `registration` (query String required)<br>`date` (query String)<br>`page` (query i64) | `ApiKeyAuth` | `Flightradar24AircraftResponse` |  |
| flightradar24 | `flightradar24.aircraft_families` | `flightradar24-aircraft-families` | `GET /flightradar24/aircraft/families` | none | `ApiKeyAuth` | `Flightradar24AircraftFamiliesResponse` |  |
| flightradar24 | `flightradar24.airline` | `flightradar24-airline` | `GET /flightradar24/airline` | `airline` (query String required) | `ApiKeyAuth` | `Flightradar24AirlineResponse` |  |
| flightradar24 | `flightradar24.airlines` | `flightradar24-airlines` | `GET /flightradar24/airlines` | none | `ApiKeyAuth` | `Flightradar24AirlinesResponse` |  |
| flightradar24 | `flightradar24.airport` | `flightradar24-airport` | `GET /flightradar24/airport` | `code` (query String required)<br>`plugin` (query String enum{details, flightdiary, schedule, weather, runways, satelliteImage, scheduledRoutesStatistics})<br>`satellite_scale` (query String enum{1, 2, 4})<br>`schedule_mode` (query String enum{arrivals, departures})<br>`schedule_timestamp` (query i64)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `Flightradar24AirportResponse` |  |
| flightradar24 | `flightradar24.airport_overview` | `flightradar24-airport-overview` | `GET /flightradar24/airport/overview` | `code` (query String required) | `ApiKeyAuth` | `Flightradar24AirportOverviewResponse` |  |
| flightradar24 | `flightradar24.airports` | `flightradar24-airports` | `GET /flightradar24/airports` | none | `ApiKeyAuth` | `Flightradar24AirportsResponse` |  |
| flightradar24 | `flightradar24.airports_country` | `flightradar24-airports-country` | `GET /flightradar24/airports/country` | `country` (query String required)<br>`state` (query String) | `ApiKeyAuth` | `Flightradar24AirportsCountryResponse` |  |
| flightradar24 | `flightradar24.airport_disruptions` | `flightradar24-airport-disruptions` | `GET /flightradar24/airports/disruptions` | `continent` (query String enum{worldwide, europe, north-america, south-america, asia, africa, oceania, antarctica})<br>`period` (query String enum{live, today, yesterday, tomorrow})<br>`type` (query String enum{arrivals, departures, both})<br>`indices` (query bool) | `ApiKeyAuth` | `Flightradar24AirportDisruptionsResponse` |  |
| flightradar24 | `flightradar24.airport_traffic_stats` | `flightradar24-airport-traffic-stats` | `GET /flightradar24/airports/traffic-stats` | `limit` (query i64) | `ApiKeyAuth` | `Flightradar24AirportTrafficStatsResponse` |  |
| flightradar24 | `flightradar24.flight` | `flightradar24-flight` | `GET /flightradar24/flight` | `flight` (query String required) | `ApiKeyAuth` | `Flightradar24FlightResponse` |  |
| flightradar24 | `flightradar24.flights` | `flightradar24-flights` | `GET /flightradar24/flights` | `query` (query String required)<br>`fetch_by` (query String enum{flight, reg} required)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `Flightradar24FlightsResponse` |  |
| flightradar24 | `flightradar24.flight_history` | `flightradar24-flight-history` | `GET /flightradar24/flights/history` | `number` (query String required)<br>`date` (query String)<br>`page` (query i64) | `ApiKeyAuth` | `Flightradar24FlightHistoryResponse` |  |
| flightradar24 | `flightradar24.find` | `flightradar24-find` | `GET /flightradar24/search` | `query` (query String required)<br>`limit` (query i64)<br>`type` (query String enum{airport, operator, live, schedule, aircraft}) | `ApiKeyAuth` | `Flightradar24FindResponse` |  |
| flightradar24 | `flightradar24.statistics` | `flightradar24-statistics` | `GET /flightradar24/statistics` | none | `ApiKeyAuth` | `Flightradar24StatisticsResponse` |  |
