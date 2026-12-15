require "json"
require "net/http"
require "uri"

module Crawlora
  module Flightradar24
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"flightradar24-aircraft": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-aircraft", "method": "GET", "params": [{"description": "Aircraft registration such as N661UA, D-AIUC or G-EUUU (2 to 12 letters, digits and hyphens, case-insensitive).", "in": "query", "name": "registration", "required": true, "type": "string", "x-example": "N661UA"}, {"description": "Show the history up to this day, written YYYY-MM-DD; a day outside the available window is clamped to the nearest covered day.", "in": "query", "name": "date", "type": "string", "x-example": "2026-12-03"}, {"description": "1-based page number of the history rows; meta.hasMore says whether another page exists.", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/flightradar24/aircraft", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "registration", "required": true, "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-aircraft-families": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-aircraft-families", "method": "GET", "params": [], "path": "/flightradar24/aircraft/families", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightradar24-airline": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airline", "method": "GET", "params": [{"description": "Airline slug: the ICAO code (ual, rch) or the IATA code, a hyphen and the ICAO code (ua-ual, lh-dlh), case-insensitive; the url of every row of the airlines route is a valid slug.", "in": "query", "name": "airline", "required": true, "type": "string", "x-example": "ua-ual"}], "path": "/flightradar24/airline", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "airline", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-airlines": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airlines", "method": "GET", "params": [], "path": "/flightradar24/airlines", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightradar24-airport": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airport", "method": "GET", "params": [{"description": "Airport IATA or ICAO code such as JFK or KJFK.", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "JFK"}, {"description": "Comma-separated data blocks to include; omit for every block.", "enum": ["details", "flightdiary", "schedule", "weather", "runways", "satelliteImage", "scheduledRoutesStatistics"], "in": "query", "name": "plugin", "type": "string"}, {"description": "Scale of the satellite image block (the plugin must be requested or omitted).", "enum": ["1", "2", "4"], "in": "query", "name": "satellite_scale", "type": "string"}, {"description": "Which schedule the schedule plugin returns.", "enum": ["arrivals", "departures"], "in": "query", "name": "schedule_mode", "type": "string"}, {"description": "Unix timestamp the schedule is anchored at.", "in": "query", "minimum": 0, "name": "schedule_timestamp", "type": "integer"}, {"description": "1-based schedule page.", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Schedule rows per page, 1 to 100.", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/flightradar24/airport", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}, {"enum": ["details", "flightdiary", "schedule", "weather", "runways", "satelliteImage", "scheduledRoutesStatistics"], "in": "query", "name": "plugin", "type": "string"}, {"enum": ["1", "2", "4"], "in": "query", "name": "satellite_scale", "type": "string"}, {"enum": ["arrivals", "departures"], "in": "query", "name": "schedule_mode", "type": "string"}, {"in": "query", "name": "schedule_timestamp", "type": "integer"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-airport-disruptions": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airport-disruptions", "method": "GET", "params": [{"description": "Continent to rank.", "enum": ["worldwide", "europe", "north-america", "south-america", "asia", "africa", "oceania", "antarctica"], "in": "query", "name": "continent", "type": "string", "x-example": "europe"}, {"description": "Which day to rank; the live ranking is the default.", "enum": ["live", "today", "yesterday", "tomorrow"], "in": "query", "name": "period", "type": "string"}, {"description": "Which board to rank.", "enum": ["arrivals", "departures", "both"], "in": "query", "name": "type", "type": "string"}, {"description": "Whether to include the delay index of every airport in scope (live period only); false returns null for it.", "in": "query", "name": "indices", "type": "boolean"}], "path": "/flightradar24/airports/disruptions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["worldwide", "europe", "north-america", "south-america", "asia", "africa", "oceania", "antarctica"], "in": "query", "name": "continent", "type": "string"}, {"enum": ["live", "today", "yesterday", "tomorrow"], "in": "query", "name": "period", "type": "string"}, {"enum": ["arrivals", "departures", "both"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "indices", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "flightradar24-airport-overview": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airport-overview", "method": "GET", "params": [{"description": "Airport IATA or ICAO code such as JFK or KJFK (3 or 4 letters or digits, case-insensitive).", "in": "query", "name": "code", "required": true, "type": "string", "x-example": "JFK"}], "path": "/flightradar24/airport/overview", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-airport-traffic-stats": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airport-traffic-stats", "method": "GET", "params": [{"description": "Number of airports to return, 1 to 1000 (default is a short list).", "in": "query", "maximum": 1000, "minimum": 1, "name": "limit", "type": "integer"}], "path": "/flightradar24/airports/traffic-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-airports": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airports", "method": "GET", "params": [], "path": "/flightradar24/airports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "flightradar24-airports-country": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-airports-country", "method": "GET", "params": [{"description": "Country slug: the lower-case English country name with each run of spaces and punctuation as one hyphen, such as united-states or ivory-coast.", "in": "query", "name": "country", "required": true, "type": "string", "x-example": "united-states"}, {"description": "State or region slug taken from the country page's states list, such as ak or ca; omit for the whole country.", "in": "query", "name": "state", "type": "string", "x-example": "ak"}], "path": "/flightradar24/airports/country", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "country", "required": true, "type": "string"}, {"in": "query", "name": "state", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-find": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-find", "method": "GET", "params": [{"description": "Search text such as UA1, a registration, an airport code or an operator name.", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "UA1"}, {"description": "Maximum results to return, 1 to 100.", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer", "x-example": 5}, {"description": "Restrict results to one result type.", "enum": ["airport", "operator", "live", "schedule", "aircraft"], "in": "query", "name": "type", "type": "string"}], "path": "/flightradar24/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["airport", "operator", "live", "schedule", "aircraft"], "in": "query", "name": "type", "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-flight": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-flight", "method": "GET", "params": [{"description": "Hexadecimal Flightradar24 flight id such as 42dd0709. Ids are short-lived: take a current one from the search route (results with type live), from the flights route (rows with an id) or from the aircraft route (flights[].flightId of landed legs).", "in": "query", "name": "flight", "required": true, "type": "string", "x-example": "42dd0709"}], "path": "/flightradar24/flight", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "flight", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "flightradar24-flight-history": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-flight-history", "method": "GET", "params": [{"description": "Flight number such as UA1, BA117 or LH400 (2 to 8 letters or digits, case-insensitive).", "in": "query", "name": "number", "required": true, "type": "string", "x-example": "UA1"}, {"description": "Show the history up to this day, written YYYY-MM-DD; a day outside the available window is clamped to the nearest covered day.", "in": "query", "name": "date", "type": "string", "x-example": "2026-12-03"}, {"description": "1-based page number; the meta.hasMore flag says whether another page exists.", "in": "query", "minimum": 1, "name": "page", "type": "integer"}], "path": "/flightradar24/flights/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "number", "required": true, "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-flights": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-flights", "method": "GET", "params": [{"description": "Flight number such as UA1 or aircraft registration such as N661UA.", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "UA1"}, {"description": "Whether query is a flight number (flight) or an aircraft registration (reg).", "enum": ["flight", "reg"], "in": "query", "name": "fetch_by", "required": true, "type": "string", "x-example": "flight"}, {"description": "1-based page number; the response page.more flag says whether another page exists.", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Rows per page, 1 to 100.", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer", "x-example": 3}], "path": "/flightradar24/flights", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["flight", "reg"], "in": "query", "name": "fetch_by", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "flightradar24-statistics": {"bodyParam": null, "bodyRequired": false, "id": "flightradar24-statistics", "method": "GET", "params": [], "path": "/flightradar24/statistics", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["flightradar24-aircraft", "flightradar24-aircraft-families", "flightradar24-airline", "flightradar24-airlines", "flightradar24-airport", "flightradar24-airport-disruptions", "flightradar24-airport-overview", "flightradar24-airport-traffic-stats", "flightradar24-airports", "flightradar24-airports-country", "flightradar24-find", "flightradar24-flight", "flightradar24-flight-history", "flightradar24-flights", "flightradar24-statistics"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-flightradar24-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('aircraft') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-aircraft', params, response_type: response_type)
      end
      define_method('aircraft_families') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-aircraft-families', params, response_type: response_type)
      end
      define_method('airline') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-airline', params, response_type: response_type)
      end
      define_method('airlines') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-airlines', params, response_type: response_type)
      end
      define_method('airport') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-airport', params, response_type: response_type)
      end
      define_method('airport_overview') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-airport-overview', params, response_type: response_type)
      end
      define_method('airports') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-airports', params, response_type: response_type)
      end
      define_method('airports_country') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-airports-country', params, response_type: response_type)
      end
      define_method('airport_disruptions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-airport-disruptions', params, response_type: response_type)
      end
      define_method('airport_traffic_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-airport-traffic-stats', params, response_type: response_type)
      end
      define_method('flight') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-flight', params, response_type: response_type)
      end
      define_method('flights') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-flights', params, response_type: response_type)
      end
      define_method('flight_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-flight-history', params, response_type: response_type)
      end
      define_method('find') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-find', params, response_type: response_type)
      end
      define_method('statistics') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('flightradar24-statistics', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
