import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class Flightradar24Client extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-flightradar24-js/0.1.0" });
    this["aircraft"] = (...args) => this.request("flightradar24-aircraft", ...args);
    this["aircraftFamilies"] = (...args) => this.request("flightradar24-aircraft-families", ...args);
    this["airline"] = (...args) => this.request("flightradar24-airline", ...args);
    this["airlines"] = (...args) => this.request("flightradar24-airlines", ...args);
    this["airport"] = (...args) => this.request("flightradar24-airport", ...args);
    this["airportOverview"] = (...args) => this.request("flightradar24-airport-overview", ...args);
    this["airports"] = (...args) => this.request("flightradar24-airports", ...args);
    this["airportsCountry"] = (...args) => this.request("flightradar24-airports-country", ...args);
    this["airportDisruptions"] = (...args) => this.request("flightradar24-airport-disruptions", ...args);
    this["airportTrafficStats"] = (...args) => this.request("flightradar24-airport-traffic-stats", ...args);
    this["flight"] = (...args) => this.request("flightradar24-flight", ...args);
    this["flights"] = (...args) => this.request("flightradar24-flights", ...args);
    this["flightHistory"] = (...args) => this.request("flightradar24-flight-history", ...args);
    this["find"] = (...args) => this.request("flightradar24-find", ...args);
    this["statistics"] = (...args) => this.request("flightradar24-statistics", ...args);
  }
}

export { Flightradar24Client as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default Flightradar24Client;
