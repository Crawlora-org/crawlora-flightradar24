# Crawlora Flightradar24 API client for Ruby (`crawlora-flightradar24`)

This Ruby gem calls Crawlora's hosted Flightradar24 API at `https://api.crawlora.net/api/v1`. It exposes 15 endpoints covering flight search and history, airline and aircraft details, airport disruptions, and traffic statistics; it does not call or scrape Flightradar24 directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-ruby-pricing)

## Install

```ruby
gem "crawlora-flightradar24"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/flightradar24"

client = Crawlora::Flightradar24::Client.new
result = client.request("flightradar24-aircraft-families", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 15 API operations.

```ruby
client = Crawlora::Flightradar24::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Flightradar24 API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-flightradar24) for account setup, the API operation reference, and release history.
