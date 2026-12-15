import { TargetClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new TargetClient({ apiKey });

  const search = await client.search({ q: "coffee" });
  console.log("search", search);
  const stores = await client.stores({ place: "98101", limit: 3 });
  console.log("stores", stores);
