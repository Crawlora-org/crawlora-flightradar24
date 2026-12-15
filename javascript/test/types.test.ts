import { Flightradar24Client } from "../src/index.js";

const client = new Flightradar24Client({ apiKey: "test-key" });
void client.aircraft({"registration": "sample"});
void client.request("flightradar24-aircraft", {"registration": "sample"});
const streamResponse: Promise<Response> = client.request("flightradar24-aircraft", {"registration": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("flightradar24-aircraft", {"registration": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.aircraft({"registration": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("flightradar24-aircraft", {"registration": "sample", "date": "sample", "page": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("flightradar24-aircraft", {"registration": "sample"}, { responseType: "text" });
void rawText;


void client.aircraftFamilies();
void client.request("flightradar24-aircraft-families");
// @ts-expect-error The selected operation requires its documented params.
void client.aircraft();
