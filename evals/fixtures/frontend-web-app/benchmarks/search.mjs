import { performance } from "node:perf_hooks";

import { searchCatalog } from "../src/search.js";

const products = Array.from({ length: 50_000 }, (_, index) => ({
  name: `Product ${index}`,
  category: index % 2 === 0 ? "Lighting" : "Furniture"
}));

const samples = [];
for (let sample = 0; sample < 8; sample += 1) {
  const start = performance.now();
  searchCatalog(products, "lighting");
  samples.push(performance.now() - start);
}

const measured = samples.slice(2);
const mean = measured.reduce((total, value) => total + value, 0) / measured.length;
console.log(JSON.stringify({ samples: measured, meanMilliseconds: mean }));
