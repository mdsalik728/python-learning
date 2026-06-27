prices={
    "maruti":230000,
    "hyundai":450000,
    "Tata":340000
}
prices_usd={cars:price/90 for cars,price in prices.items()}
print(prices_usd)