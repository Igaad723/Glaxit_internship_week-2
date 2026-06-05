data = []
seen = set()

def process_quotes(quotes, authors):
    global data, seen

    for quote, author in zip(quotes, authors):

        text = quote.text.strip() if quote else "No Content"
        author_name = author.text.strip() if author else "Unknown"

        entry = f"{text} — {author_name}"

        if entry not in seen:
            seen.add(entry)
            data.append(entry)

def get_data():
    return data