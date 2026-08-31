function normalize(value) {
  return value
    .normalize("NFKD")
    .replace(/\p{Diacritic}/gu, "")
    .toLocaleLowerCase("en")
    .trim();
}

export function searchCatalog(products, query) {
  return products.filter((product) => {
    const normalizedQuery = normalize(query);
    return (
      normalize(product.name).includes(normalizedQuery) ||
      normalize(product.category).includes(normalizedQuery)
    );
  });
}
