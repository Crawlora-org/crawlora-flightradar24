# Flightradar24 API endpoint reference and client usage

This reference lists all 15 public Flightradar24 API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/flightradar24`, `crawlora-flightradar24`, and `crawlora-flightradar24` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Flightradar24 locally; Crawlora is independent from and not endorsed by Flightradar24 or its owners.

The package tracks the public API contract revision `sha256:1d8a080870642ebdc9417d4dd3d07f4a78f0e94d77e6136a6232f7b72522a817` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `flightradar24`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `aircraft` | `aircraft` | `flightradar24.aircraft` | `GET /flightradar24/aircraft` | `registration` (query, required), `date` (query, optional), `page` (query, optional) | Get a Flightradar24 aircraft page by registration |
| `aircraftFamilies` | `aircraft_families` | `flightradar24.aircraft_families` | `GET /flightradar24/aircraft/families` | — | List Flightradar24 aircraft families |
| `airline` | `airline` | `flightradar24.airline` | `GET /flightradar24/airline` | `airline` (query, required) | Get a Flightradar24 airline overview page |
| `airlines` | `airlines` | `flightradar24.airlines` | `GET /flightradar24/airlines` | — | List Flightradar24 airlines |
| `airport` | `airport` | `flightradar24.airport` | `GET /flightradar24/airport` | `code` (query, required), `plugin` (query, optional; values: `details`, `flightdiary`, `schedule`, `weather`, `runways`, `satelliteImage`, `scheduledRoutesStatistics`), `satellite_scale` (query, optional; values: `1`, `2`, `4`), `schedule_mode` (query, optional; values: `arrivals`, `departures`), `schedule_timestamp` (query, optional), `page` (query, optional), `limit` (query, optional) | Get a Flightradar24 airport page |
| `airportDisruptions` | `airport_disruptions` | `flightradar24.airport_disruptions` | `GET /flightradar24/airports/disruptions` | `continent` (query, optional; values: `worldwide`, `europe`, `north-america`, `south-america`, `asia`, `africa`, `oceania`, `antarctica`), `period` (query, optional; values: `live`, `today`, `yesterday`, `tomorrow`), `type` (query, optional; values: `arrivals`, `departures`, `both`), `indices` (query, optional) | List Flightradar24 airport disruption rankings |
| `airportOverview` | `airport_overview` | `flightradar24.airport_overview` | `GET /flightradar24/airport/overview` | `code` (query, required) | Get a Flightradar24 airport overview page |
| `airports` | `airports` | `flightradar24.airports` | `GET /flightradar24/airports` | — | List Flightradar24 airports by country |
| `airportsCountry` | `airports_country` | `flightradar24.airports_country` | `GET /flightradar24/airports/country` | `country` (query, required), `state` (query, optional) | List Flightradar24 airports in a country or state |
| `airportTrafficStats` | `airport_traffic_stats` | `flightradar24.airport_traffic_stats` | `GET /flightradar24/airports/traffic-stats` | `limit` (query, optional) | List Flightradar24 airport traffic statistics |
| `find` | `find` | `flightradar24.find` | `GET /flightradar24/search` | `query` (query, required), `limit` (query, optional), `type` (query, optional; values: `airport`, `operator`, `live`, `schedule`, `aircraft`) | Search Flightradar24 flights, airports and operators |
| `flight` | `flight` | `flightradar24.flight` | `GET /flightradar24/flight` | `flight` (query, required) | Get one Flightradar24 flight |
| `flightHistory` | `flight_history` | `flightradar24.flight_history` | `GET /flightradar24/flights/history` | `number` (query, required), `date` (query, optional), `page` (query, optional) | Get Flightradar24 flight history by flight number |
| `flights` | `flights` | `flightradar24.flights` | `GET /flightradar24/flights` | `query` (query, required), `fetch_by` (query, required; values: `flight`, `reg`), `page` (query, optional), `limit` (query, optional) | List Flightradar24 flights by flight number or registration |
| `statistics` | `statistics` | `flightradar24.statistics` | `GET /flightradar24/statistics` | — | Get Flightradar24 flight tracking statistics |

## Client forms

- JavaScript: import `Flightradar24Client` (also exported as `Client`) from `@crawlora-org/flightradar24`; use `new Flightradar24Client({ apiKey })` and `await client.method({ ... })`.
- Python: import `Flightradar24Client` (also exported as `Client`) from `crawlora_flightradar24`; use `with Flightradar24Client(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncFlightradar24Client`, used with `async with` and `await`.
- Rust: add `crawlora-flightradar24` with Cargo; import `Client` and the generated operation parameter struct, then call `client.flightradar24.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
