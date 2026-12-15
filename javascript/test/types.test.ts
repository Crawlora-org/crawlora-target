import { TargetClient } from "../src/index.js";

const client = new TargetClient({ apiKey: "test-key" });
void client.categoryProducts({"category_id": "sample"});
void client.request("target-category-products", {"category_id": "sample"});
const streamResponse: Promise<Response> = client.request("target-category-products", {"category_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("target-category-products", {"category_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.categoryProducts({"category_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("target-category-products", {"category_id": "sample", "page": 1, "sort": "relevance", "store_id": 1, "filter_ids": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("target-category-products", {"category_id": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("target-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.categoryProducts();
