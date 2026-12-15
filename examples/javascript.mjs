import { Flightradar24Client } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new Flightradar24Client({ apiKey });

  const aircraftFamilies = await client.aircraftFamilies({  });
  console.log("aircraftFamilies", aircraftFamilies);
  const airline = await client.airline({ airline: "UAL" });
  console.log("airline", airline);
