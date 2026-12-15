<?php

declare(strict_types=1);

namespace Crawlora\Flightradar24;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'flightradar24';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 15;
    public const OPERATION_IDS = ["flightradar24-aircraft", "flightradar24-aircraft-families", "flightradar24-airline", "flightradar24-airlines", "flightradar24-airport", "flightradar24-airport-disruptions", "flightradar24-airport-overview", "flightradar24-airport-traffic-stats", "flightradar24-airports", "flightradar24-airports-country", "flightradar24-find", "flightradar24-flight", "flightradar24-flight-history", "flightradar24-flights", "flightradar24-statistics"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"flightradar24-aircraft": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-aircraft", "method": "GET", "params": [{"description": "Aircraft registration such as N661UA, D-AIUC or G-EUUU (2 to 12 letters, digits and hyphens, case-insensitive).", "in": "query", "name": "registration", "required": true, "type": "string", "x-example": "N661UA"}, {"description": "Show the history up to this day, written YYYY-MM-DD; a day outside the available window is clamped to the nearest covered day.", "in": "query", "name": "date", "type": "string", "x-example": "2026-12-03"}, {"description": "1-based page number of the history rows; meta.hasMore says whether another page exists.", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/flightradar24/aircraft", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "registration", "required": true, "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-aircraft-families": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-aircraft-families", "method": "GET", "params": [], "path": "/flightradar24/aircraft/families", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightradar24-airline": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airline", "method": "GET", "params": [{"description": "Airline slug: the ICAO code (ual, rch) or the IATA code, a hyphen and the ICAO code (ua-ual, lh-dlh), case-insensitive; the url of every row of the airlines route is a valid slug.", "in": "query", "name": "airline", "required": true, "type": "string", "x-example": "ua-ual"}], "path": "/flightradar24/airline", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "airline", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-airlines": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airlines", "method": "GET", "params": [], "path": "/flightradar24/airlines", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightradar24-airport": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airport", "method": "GET", "params": [{"description": "Airport IATA or ICAO code such as JFK or KJFK.", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "JFK"}, {"description": "Comma-separated data blocks to include; omit for every block.", "enum": ["details", "flightdiary", "schedule", "weather", "runways", "satelliteImage", "scheduledRoutesStatistics"], "in": "query", "name": "plugin", "type": "string"}, {"description": "Scale of the satellite image block (the plugin must be requested or omitted).", "enum": ["1", "2", "4"], "in": "query", "name": "satellite_scale", "type": "string"}, {"description": "Which schedule the schedule plugin returns.", "enum": ["arrivals", "departures"], "in": "query", "name": "schedule_mode", "type": "string"}, {"description": "Unix timestamp the schedule is anchored at.", "in": "query", "minimum": 0, "name": "schedule_timestamp", "type": "integer"}, {"description": "1-based schedule page.", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Schedule rows per page, 1 to 100.", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/flightradar24/airport", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["details", "flightdiary", "schedule", "weather", "runways", "satelliteImage", "scheduledRoutesStatistics"], "in": "query", "name": "plugin", "type": "string"}, {"enum": ["1", "2", "4"], "in": "query", "name": "satellite_scale", "type": "string"}, {"enum": ["arrivals", "departures"], "in": "query", "name": "schedule_mode", "type": "string"}, {"in": "query", "name": "schedule_timestamp", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-airport-disruptions": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airport-disruptions", "method": "GET", "params": [{"description": "Continent to rank.", "enum": ["worldwide", "europe", "north-america", "south-america", "asia", "africa", "oceania", "antarctica"], "in": "query", "name": "continent", "type": "string", "x-example": "europe"}, {"description": "Which day to rank; the live ranking is the default.", "enum": ["live", "today", "yesterday", "tomorrow"], "in": "query", "name": "period", "type": "string"}, {"description": "Which board to rank.", "enum": ["arrivals", "departures", "both"], "in": "query", "name": "type", "type": "string"}, {"description": "Whether to include the delay index of every airport in scope (live period only); false returns null for it.", "in": "query", "name": "indices", "type": "boolean"}], "path": "/flightradar24/airports/disruptions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["worldwide", "europe", "north-america", "south-america", "asia", "africa", "oceania", "antarctica"], "in": "query", "name": "continent", "type": "string"}, {"enum": ["live", "today", "yesterday", "tomorrow"], "in": "query", "name": "period", "type": "string"}, {"enum": ["arrivals", "departures", "both"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "indices", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "flightradar24-airport-overview": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airport-overview", "method": "GET", "params": [{"description": "Airport IATA or ICAO code such as JFK or KJFK (3 or 4 letters or digits, case-insensitive).", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "JFK"}], "path": "/flightradar24/airport/overview", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-airport-traffic-stats": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airport-traffic-stats", "method": "GET", "params": [{"description": "Number of airports to return, 1 to 1000 (default is a short list).", "in": "query", "maximum": 1000, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/flightradar24/airports/traffic-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-airports": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airports", "method": "GET", "params": [], "path": "/flightradar24/airports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightradar24-airports-country": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airports-country", "method": "GET", "params": [{"description": "Country slug: the lower-case English country name with each run of spaces and punctuation as one hyphen, such as united-states or ivory-coast.", "in": "query", "name": "country", "required": true, "type": "string", "x-example": "united-states"}, {"description": "State or region slug taken from the country page's states list, such as ak or ca; omit for the whole country.", "in": "query", "name": "state", "type": "string", "x-example": "ak"}], "path": "/flightradar24/airports/country", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "required": true, "type": "string"}, {"in": "query", "name": "state", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-find": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-find", "method": "GET", "params": [{"description": "Search text such as UA1, a registration, an airport code or an operator name.", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "UA1"}, {"description": "Maximum results to return, 1 to 100.", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer", "x-example": 5}, {"description": "Restrict results to one result type.", "enum": ["airport", "operator", "live", "schedule", "aircraft"], "in": "query", "name": "type", "type": "string"}], "path": "/flightradar24/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["airport", "operator", "live", "schedule", "aircraft"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-flight": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-flight", "method": "GET", "params": [{"description": "Hexadecimal Flightradar24 flight id such as 42dd0709. Ids are short-lived: take a current one from the search route (results with type live), from the flights route (rows with an id) or from the aircraft route (flights[].flightId of landed legs).", "in": "query", "name": "flight", "required": true, "type": "string", "x-example": "42dd0709"}], "path": "/flightradar24/flight", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "flight", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-flight-history": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-flight-history", "method": "GET", "params": [{"description": "Flight number such as UA1, BA117 or LH400 (2 to 8 letters or digits, case-insensitive).", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "UA1"}, {"description": "Show the history up to this day, written YYYY-MM-DD; a day outside the available window is clamped to the nearest covered day.", "in": "query", "name": "date", "type": "string", "x-example": "2026-12-03"}, {"description": "1-based page number; the meta.hasMore flag says whether another page exists.", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/flightradar24/flights/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "number", "required": true, "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-flights": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-flights", "method": "GET", "params": [{"description": "Flight number such as UA1 or aircraft registration such as N661UA.", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "UA1"}, {"description": "Whether query is a flight number (flight) or an aircraft registration (reg).", "enum": ["flight", "reg"], "in": "query", "name": "fetch_by", "required": true, "type": "string", "x-example": "flight"}, {"description": "1-based page number; the response page.more flag says whether another page exists.", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Rows per page, 1 to 100.", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer", "x-example": 3}], "path": "/flightradar24/flights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["flight", "reg"], "in": "query", "name": "fetch_by", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-statistics": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-statistics", "method": "GET", "params": [], "path": "/flightradar24/statistics", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-flightradar24-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function aircraft(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-aircraft", $params, $responseType);
    }
    public function aircraft_families(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-aircraft-families", $params, $responseType);
    }
    public function airline(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-airline", $params, $responseType);
    }
    public function airlines(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-airlines", $params, $responseType);
    }
    public function airport(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-airport", $params, $responseType);
    }
    public function airport_overview(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-airport-overview", $params, $responseType);
    }
    public function airports(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-airports", $params, $responseType);
    }
    public function airports_country(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-airports-country", $params, $responseType);
    }
    public function airport_disruptions(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-airport-disruptions", $params, $responseType);
    }
    public function airport_traffic_stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-airport-traffic-stats", $params, $responseType);
    }
    public function flight(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-flight", $params, $responseType);
    }
    public function flights(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-flights", $params, $responseType);
    }
    public function flight_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-flight-history", $params, $responseType);
    }
    public function find(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-find", $params, $responseType);
    }
    public function statistics(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("flightradar24-statistics", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
