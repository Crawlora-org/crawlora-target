import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class TargetClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-target-js/0.1.0" });
    this["categories"] = (...args) => this.request("target-categories", ...args);
    this["categoryProducts"] = (...args) => this.request("target-category-products", ...args);
    this["filterOptions"] = (...args) => this.request("target-filter-options", ...args);
    this["product"] = (...args) => this.request("target-product", ...args);
    this["questions"] = (...args) => this.request("target-questions", ...args);
    this["reviews"] = (...args) => this.request("target-reviews", ...args);
    this["search"] = (...args) => this.request("target-search", ...args);
    this["stores"] = (...args) => this.request("target-stores", ...args);
  }
}

export { TargetClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default TargetClient;
