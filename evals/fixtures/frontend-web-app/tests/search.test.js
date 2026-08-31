import test from "node:test";
import assert from "node:assert/strict";

import { searchCatalog } from "../src/search.js";

const products = [
  { name: "Café table", category: "Furniture" },
  { name: "Reading lamp", category: "Lighting" }
];

test("returns every product for an empty query", () => {
  assert.deepEqual(searchCatalog(products, ""), products);
});

test("matches names and categories without case or diacritic sensitivity", () => {
  assert.deepEqual(searchCatalog(products, "CAFE"), [products[0]]);
  assert.deepEqual(searchCatalog(products, "lighting"), [products[1]]);
});

test("returns an empty collection when no product matches", () => {
  assert.deepEqual(searchCatalog(products, "garden"), []);
});
