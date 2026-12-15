import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class Flightradar24Client extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  aircraft(params: OperationParamsMap["flightradar24-aircraft"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  aircraftFamilies(params?: OperationParamsMap["flightradar24-aircraft-families"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airline(params: OperationParamsMap["flightradar24-airline"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airlines(params?: OperationParamsMap["flightradar24-airlines"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airport(params: OperationParamsMap["flightradar24-airport"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airportOverview(params: OperationParamsMap["flightradar24-airport-overview"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airports(params?: OperationParamsMap["flightradar24-airports"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airportsCountry(params: OperationParamsMap["flightradar24-airports-country"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airportDisruptions(params?: OperationParamsMap["flightradar24-airport-disruptions"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  airportTrafficStats(params?: OperationParamsMap["flightradar24-airport-traffic-stats"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flight(params: OperationParamsMap["flightradar24-flight"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flights(params: OperationParamsMap["flightradar24-flights"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  flightHistory(params: OperationParamsMap["flightradar24-flight-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  find(params: OperationParamsMap["flightradar24-find"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statistics(params?: OperationParamsMap["flightradar24-statistics"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  aircraft(params: OperationParamsMap["flightradar24-aircraft"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  aircraftFamilies(params?: OperationParamsMap["flightradar24-aircraft-families"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airline(params: OperationParamsMap["flightradar24-airline"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airlines(params?: OperationParamsMap["flightradar24-airlines"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airport(params: OperationParamsMap["flightradar24-airport"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airportOverview(params: OperationParamsMap["flightradar24-airport-overview"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airports(params?: OperationParamsMap["flightradar24-airports"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airportsCountry(params: OperationParamsMap["flightradar24-airports-country"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airportDisruptions(params?: OperationParamsMap["flightradar24-airport-disruptions"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  airportTrafficStats(params?: OperationParamsMap["flightradar24-airport-traffic-stats"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flight(params: OperationParamsMap["flightradar24-flight"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flights(params: OperationParamsMap["flightradar24-flights"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  flightHistory(params: OperationParamsMap["flightradar24-flight-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  find(params: OperationParamsMap["flightradar24-find"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statistics(params?: OperationParamsMap["flightradar24-statistics"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  aircraft(...args: OperationRequestArgs<"flightradar24-aircraft">): Promise<OperationResponseMap["flightradar24-aircraft"]>;
  aircraftFamilies(...args: OperationRequestArgs<"flightradar24-aircraft-families">): Promise<OperationResponseMap["flightradar24-aircraft-families"]>;
  airline(...args: OperationRequestArgs<"flightradar24-airline">): Promise<OperationResponseMap["flightradar24-airline"]>;
  airlines(...args: OperationRequestArgs<"flightradar24-airlines">): Promise<OperationResponseMap["flightradar24-airlines"]>;
  airport(...args: OperationRequestArgs<"flightradar24-airport">): Promise<OperationResponseMap["flightradar24-airport"]>;
  airportOverview(...args: OperationRequestArgs<"flightradar24-airport-overview">): Promise<OperationResponseMap["flightradar24-airport-overview"]>;
  airports(...args: OperationRequestArgs<"flightradar24-airports">): Promise<OperationResponseMap["flightradar24-airports"]>;
  airportsCountry(...args: OperationRequestArgs<"flightradar24-airports-country">): Promise<OperationResponseMap["flightradar24-airports-country"]>;
  airportDisruptions(...args: OperationRequestArgs<"flightradar24-airport-disruptions">): Promise<OperationResponseMap["flightradar24-airport-disruptions"]>;
  airportTrafficStats(...args: OperationRequestArgs<"flightradar24-airport-traffic-stats">): Promise<OperationResponseMap["flightradar24-airport-traffic-stats"]>;
  flight(...args: OperationRequestArgs<"flightradar24-flight">): Promise<OperationResponseMap["flightradar24-flight"]>;
  flights(...args: OperationRequestArgs<"flightradar24-flights">): Promise<OperationResponseMap["flightradar24-flights"]>;
  flightHistory(...args: OperationRequestArgs<"flightradar24-flight-history">): Promise<OperationResponseMap["flightradar24-flight-history"]>;
  find(...args: OperationRequestArgs<"flightradar24-find">): Promise<OperationResponseMap["flightradar24-find"]>;
  statistics(...args: OperationRequestArgs<"flightradar24-statistics">): Promise<OperationResponseMap["flightradar24-statistics"]>;
}
export { Flightradar24Client as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default Flightradar24Client;
