# Crawlora Flightradar24 API client for Java

The official Java client for Crawlora's hosted Flightradar24 API. It exposes 15 endpoints covering flight search and history, airline and aircraft details, airport disruptions, and traffic statistics. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-flightradar24</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-java-console) to get an API key.

```java
import net.crawlora.flightradar24.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.aircraftFamilies(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Flightradar24 API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-flightradar24)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-java-api-docs)
