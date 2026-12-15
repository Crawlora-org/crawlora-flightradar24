# @crawlora-org/flightradar24 — Flightradar24 API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Flightradar24 API.
It exposes 15 API endpoints for flight search and history, airline and aircraft details, airport disruptions, and traffic statistics through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-javascript-homepage). It does not run a browser or scrape Flightradar24 locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Flightradar24 or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-javascript-pricing)

## Install

```sh
npm install @crawlora-org/flightradar24
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=flightradar24-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { Flightradar24Client } from "@crawlora-org/flightradar24";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new Flightradar24Client({ apiKey });
const result1 = await client.aircraftFamilies({});
console.log(result1);
const result2 = await client.airline({ airline: "UAL" });
console.log(result2);
```

The client also exports `Client` as an alias for `Flightradar24Client`. Operation
methods are available directly in camelCase and through the `flightradar24`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Flightradar24 API endpoints

This package exposes each route below as a direct method and through the `flightradar24` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-flightradar24/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
