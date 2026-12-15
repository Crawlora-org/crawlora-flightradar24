package net.crawlora.flightradar24;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Flightradar24 endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 15;
    public static final List<String> OPERATION_IDS = List.of(
            "flightradar24-aircraft",
            "flightradar24-aircraft-families",
            "flightradar24-airline",
            "flightradar24-airlines",
            "flightradar24-airport",
            "flightradar24-airport-disruptions",
            "flightradar24-airport-overview",
            "flightradar24-airport-traffic-stats",
            "flightradar24-airports",
            "flightradar24-airports-country",
            "flightradar24-find",
            "flightradar24-flight",
            "flightradar24-flight-history",
            "flightradar24-flights",
            "flightradar24-statistics"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("flightradar24-aircraft", new Operation("flightradar24-aircraft", "GET", "/flightradar24/aircraft", Map.ofEntries(Map.entry("registration", new Param("registration", "query", true, "string", List.of(), "csv")), Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-aircraft-families", new Operation("flightradar24-aircraft-families", "GET", "/flightradar24/aircraft/families", Map.of(), List.of("application/json")));
        operations.put("flightradar24-airline", new Operation("flightradar24-airline", "GET", "/flightradar24/airline", Map.ofEntries(Map.entry("airline", new Param("airline", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-airlines", new Operation("flightradar24-airlines", "GET", "/flightradar24/airlines", Map.of(), List.of("application/json")));
        operations.put("flightradar24-airport", new Operation("flightradar24-airport", "GET", "/flightradar24/airport", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv")), Map.entry("plugin", new Param("plugin", "query", false, "string", List.of("details", "flightdiary", "schedule", "weather", "runways", "satelliteImage", "scheduledRoutesStatistics"), "csv")), Map.entry("satellite_scale", new Param("satellite_scale", "query", false, "string", List.of("1", "2", "4"), "csv")), Map.entry("schedule_mode", new Param("schedule_mode", "query", false, "string", List.of("arrivals", "departures"), "csv")), Map.entry("schedule_timestamp", new Param("schedule_timestamp", "query", false, "integer", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-airport-overview", new Operation("flightradar24-airport-overview", "GET", "/flightradar24/airport/overview", Map.ofEntries(Map.entry("code", new Param("code", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-airports", new Operation("flightradar24-airports", "GET", "/flightradar24/airports", Map.of(), List.of("application/json")));
        operations.put("flightradar24-airports-country", new Operation("flightradar24-airports-country", "GET", "/flightradar24/airports/country", Map.ofEntries(Map.entry("country", new Param("country", "query", true, "string", List.of(), "csv")), Map.entry("state", new Param("state", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-airport-disruptions", new Operation("flightradar24-airport-disruptions", "GET", "/flightradar24/airports/disruptions", Map.ofEntries(Map.entry("continent", new Param("continent", "query", false, "string", List.of("worldwide", "europe", "north-america", "south-america", "asia", "africa", "oceania", "antarctica"), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("live", "today", "yesterday", "tomorrow"), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("arrivals", "departures", "both"), "csv")), Map.entry("indices", new Param("indices", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-airport-traffic-stats", new Operation("flightradar24-airport-traffic-stats", "GET", "/flightradar24/airports/traffic-stats", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-flight", new Operation("flightradar24-flight", "GET", "/flightradar24/flight", Map.ofEntries(Map.entry("flight", new Param("flight", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-flights", new Operation("flightradar24-flights", "GET", "/flightradar24/flights", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("fetch_by", new Param("fetch_by", "query", true, "string", List.of("flight", "reg"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-flight-history", new Operation("flightradar24-flight-history", "GET", "/flightradar24/flights/history", Map.ofEntries(Map.entry("number", new Param("number", "query", true, "string", List.of(), "csv")), Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("flightradar24-find", new Operation("flightradar24-find", "GET", "/flightradar24/search", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("airport", "operator", "live", "schedule", "aircraft"), "csv"))), List.of("application/json")));
        operations.put("flightradar24-statistics", new Operation("flightradar24-statistics", "GET", "/flightradar24/statistics", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Flightradar24 operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object aircraft(Map<String, ?> params) { return request("flightradar24-aircraft", params); }
    public Object aircraftFamilies(Map<String, ?> params) { return request("flightradar24-aircraft-families", params); }
    public Object airline(Map<String, ?> params) { return request("flightradar24-airline", params); }
    public Object airlines(Map<String, ?> params) { return request("flightradar24-airlines", params); }
    public Object airport(Map<String, ?> params) { return request("flightradar24-airport", params); }
    public Object airportOverview(Map<String, ?> params) { return request("flightradar24-airport-overview", params); }
    public Object airports(Map<String, ?> params) { return request("flightradar24-airports", params); }
    public Object airportsCountry(Map<String, ?> params) { return request("flightradar24-airports-country", params); }
    public Object airportDisruptions(Map<String, ?> params) { return request("flightradar24-airport-disruptions", params); }
    public Object airportTrafficStats(Map<String, ?> params) { return request("flightradar24-airport-traffic-stats", params); }
    public Object flight(Map<String, ?> params) { return request("flightradar24-flight", params); }
    public Object flights(Map<String, ?> params) { return request("flightradar24-flights", params); }
    public Object flightHistory(Map<String, ?> params) { return request("flightradar24-flight-history", params); }
    public Object find(Map<String, ?> params) { return request("flightradar24-find", params); }
    public Object statistics(Map<String, ?> params) { return request("flightradar24-statistics", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
