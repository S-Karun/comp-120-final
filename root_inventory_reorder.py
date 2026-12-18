import csv


with open("inventory_data.csv", newline="", encoding="utf-8") as file:
    for item in csv.DictReader(file):
        try:
            reorder_threshold = float(item["reorder_threshold"])
            stock_text = item["stock_level"].strip()
            stock_level = (
                0 if stock_text.lower() == "out of stock" else float(stock_text)
            )
        except (ValueError, TypeError):
            continue

        if stock_level < reorder_threshold:
            print(item["product_id"], item["category"])
