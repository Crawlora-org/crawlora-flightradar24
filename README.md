# Flightradar24 clients for Crawlora

Official Crawlora client packages for the hosted Flightradar24 API. Access 15 API endpoints covering flight search and history, airline and aircraft details, airport disruptions, and traffic statistics from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Flightradar24 locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Flightradar24 or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/flightradar24`](javascript/README.md)
- Python: [`crawlora-flightradar24`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-flightradar24`](go.mod)
- Ruby: [`crawlora-flightradar24`](ruby/README.md)
- Java: [`net.crawlora:crawlora-flightradar24:0.1.0`](java/README.md)
- PHP: [`crawlora/flightradar24`](php/README.md)
- Rust: [`crawlora-flightradar24`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 15 selected public Flightradar24 API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/flightradar24/aircraft` | `flightradar24-aircraft` | Get a Flightradar24 aircraft page by registration |
| `GET` | `/flightradar24/aircraft/families` | `flightradar24-aircraft-families` | List Flightradar24 aircraft families |
| `GET` | `/flightradar24/airline` | `flightradar24-airline` | Get a Flightradar24 airline overview page |
| `GET` | `/flightradar24/airlines` | `flightradar24-airlines` | List Flightradar24 airlines |
| `GET` | `/flightradar24/airport` | `flightradar24-airport` | Get a Flightradar24 airport page |
| `GET` | `/flightradar24/airport/overview` | `flightradar24-airport-overview` | Get a Flightradar24 airport overview page |
| `GET` | `/flightradar24/airports` | `flightradar24-airports` | List Flightradar24 airports by country |
| `GET` | `/flightradar24/airports/country` | `flightradar24-airports-country` | List Flightradar24 airports in a country or state |
| `GET` | `/flightradar24/airports/disruptions` | `flightradar24-airport-disruptions` | List Flightradar24 airport disruption rankings |
| `GET` | `/flightradar24/airports/traffic-stats` | `flightradar24-airport-traffic-stats` | List Flightradar24 airport traffic statistics |
| `GET` | `/flightradar24/flight` | `flightradar24-flight` | Get one Flightradar24 flight |
| `GET` | `/flightradar24/flights` | `flightradar24-flights` | List Flightradar24 flights by flight number or registration |
| `GET` | `/flightradar24/flights/history` | `flightradar24-flight-history` | Get Flightradar24 flight history by flight number |
| `GET` | `/flightradar24/search` | `flightradar24-find` | Search Flightradar24 flights, airports and operators |
| `GET` | `/flightradar24/statistics` | `flightradar24-statistics` | Get Flightradar24 flight tracking statistics |

## License

MIT. See [LICENSE](LICENSE).
