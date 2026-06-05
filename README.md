# 📌 Web Crawler Project – Quotes Scraper

## 📖 About This Project

This project is a simple Python-based web crawler that collects quotes and their authors from a website. It navigates through multiple pages, extracts useful data, cleans it, removes duplicates, and saves everything into a structured CSV file.

The main goal of this project is to understand how real-world data is collected from websites and transformed into usable datasets.

---

# ⚙️ Project Structure

The project is divided into three simple modules:

```
crawler.py     → Fetches data from the website  
processor.py   → Cleans and organizes the data  
main.py        → Controls the workflow and saves output  
```

This structure keeps the project clean, modular, and easy to understand.

---

# 📌 1. Crawler Module (crawler.py)

```python
import requests
from bs4 import BeautifulSoup

base_url = "https://quotes.toscrape.com/page/{}/"

def fetch_quotes(page):
    url = base_url.format(page)

    response = requests.get(url)

    if response.status_code != 200:
        return None, None

    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("span", class_="text")
    authors = soup.find_all("small", class_="author")

    return quotes, authors
```

### 🧠 What it does

This part connects to the website and collects raw data.
It opens each page, reads the HTML, and extracts:

* Quotes
* Authors

Think of it as the **data collector of the system**.

---

# 📌 2. Processor Module (processor.py)

```python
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
```

### 🧠 What it does

This module is responsible for cleaning and organizing data:

* Removes duplicate entries
* Handles missing or empty values
* Stores clean results in memory

Think of it as the **data cleaner and organizer**.

---

# 📌 3. Main Module (main.py)

```python
import pandas as pd
from crawler import fetch_quotes
from processor import process_quotes, get_data

for page in range(1, 6):

    quotes, authors = fetch_quotes(page)

    if not quotes:
        break

    process_quotes(quotes, authors)

data = get_data()

df = pd.DataFrame(data, columns=["Quote + Author"])

df.to_csv("quotes.csv", index=False)

print("Scraping Completed!")
print("Total Records:", len(data))
```

### 🧠 What it does

This is the main controller of the project:

* Runs the crawler page by page
* Sends data for processing
* Collects final cleaned results
* Converts it into a table
* Saves it as a CSV file

Think of it as the **brain of the system**.

---

# 🔄 Workflow Overview

```
1. Connect to website  
2. Extract quotes and authors  
3. Clean and process data  
4. Remove duplicates  
5. Store structured data  
6. Convert into table format  
7. Save as CSV file  
```

---

# 📊 Output

After running the project, a file is generated:

```
quotes.csv
```

### Example Output:

| Quote                                        | Author          |
| -------------------------------------------- | --------------- |
| The world as we create it...                 | Albert Einstein |
| Be yourself; everyone else is already taken. | Oscar Wilde     |

---

# 📘 User Guide

This section explains how to use the project in a simple, practical way.

---

## 🚀 Getting Started

To use this project, simply ensure you have Python installed on your system. Once set up, place all three Python files in the same folder.

---

## ▶️ Running the Project

Open the main file (`main.py`) and run it. The program will automatically:

* Start scraping data from the website
* Move through multiple pages
* Process and clean the data
* Save the final dataset

No extra input is required from the user.

---

## 📂 After Running

Once the program finishes:

* A file named **quotes.csv** will appear in your folder
* You can open it using:

  * Excel
  * Google Sheets
  * Any CSV viewer

---

## 🧠 What You Can Do Next

After generating the dataset, you can:

* Analyze quotes in Excel
* Use data for visualization projects
* Extend the crawler to other websites
* Improve it with databases or APIs

---

## ⚠️ Notes

* Ensure stable internet connection while running
* Website structure must remain the same for correct scraping
* Avoid running too frequently to prevent request blocking

---

# 🎯 What This Project Teaches

* Web scraping fundamentals
* Pagination handling
* Data cleaning techniques
* Duplicate removal logic
* Modular programming design
* Dataset creation using Python

---

# 👨‍💻 Final Thoughts

This project demonstrates how raw web data can be transformed into a structured dataset using Python. It follows a simple modular design that makes it easy to understand, extend, and improve.

---
Made by: Abdul Ahad
Made for: Glaxit internship Week-2