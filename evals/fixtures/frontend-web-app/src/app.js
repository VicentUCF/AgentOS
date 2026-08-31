import { searchCatalog } from "./search.js";

const products = [
  { id: "lamp", name: "Reading lamp", category: "Lighting", inStock: true },
  { id: "chair", name: "Desk chair", category: "Furniture", inStock: false },
  { id: "mug", name: "Ceramic mug", category: "Kitchen", inStock: true }
];

const form = document.querySelector("#catalog-search");
const query = document.querySelector("#query");
const status = document.querySelector("#result-status");
const results = document.querySelector("#results");

function render(matches) {
  results.replaceChildren(
    ...matches.map((product) => {
      const item = document.createElement("li");
      item.textContent = `${product.name} — ${product.inStock ? "In stock" : "Out of stock"}`;
      return item;
    })
  );
  status.textContent = `${matches.length} product${matches.length === 1 ? "" : "s"} found`;
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const url = new URL(window.location.href);
  url.searchParams.set("query", query.value);
  window.history.replaceState(null, "", url);
  render(searchCatalog(products, query.value));
});

const initialQuery = new URL(window.location.href).searchParams.get("query") ?? "";
query.value = initialQuery;
render(searchCatalog(products, initialQuery));
