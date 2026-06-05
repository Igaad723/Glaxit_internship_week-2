import pandas as pd
from crawler import fetch_quotes
from processor import process_quotes, get_data

# Pagination control
for page in range(1, 6):

    quotes, authors = fetch_quotes(page)

    if not quotes:
        break

    process_quotes(quotes, authors)

# Final dataset
data = get_data()

df = pd.DataFrame(data, columns=["Quote + Author"])

df.to_csv("quotes.csv", index=False)

print("Scraping Completed!")
print("Total Records:", len(data))