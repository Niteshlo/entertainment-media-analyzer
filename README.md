# Entertainment & Media Analyzer

> A Python web scraping pipeline that collects and analyzes real-time
> entertainment data from 4 different sources using BeautifulSoup,
> TVMaze API, and MongoDB Atlas.

---

## Data Sources

| # | Source | Website | Data Collected |
|---|--------|---------|----------------|
| 1 | ScrapeThisSite | scrapethissite.com | Oscar winning films, awards, nominations |
| 2 | TVMaze API | api.tvmaze.com/shows | TV shows, genres, ratings, networks |
| 3 | TVMaze Schedule | api.tvmaze.com/schedule | Episode schedules 2024-2025 |
| 4 | Billboard | billboard.com | Hot 100, Billboard 200, Artist 100 |

---

## Business Insights Generated

| Insight | Description |
|---------|-------------|
| Insight 1 | Top 10 most awarded Oscar films |
| Insight 2 | Oscar awards count by decade |
| Insight 3 | Top 10 highest rated TV shows |
| Insight 4 | Top 10 most popular TV genres |
| Insight 5 | Most streamed show genres from schedule |
| Insight 6 | Top 10 artists on Billboard charts |
| Insight 7 | Complete database summary |

---

## Tech Stack

```
Python 3.13
├── requests        - HTTP requests & API calls
├── beautifulsoup4  - HTML parsing
├── pymongo         - MongoDB Atlas driver
├── certifi         - SSL certificate handling
├── pandas          - Data processing
└── python-dotenv   - Environment variables

MongoDB Atlas - Cloud Database (AWS Frankfurt)
```

---

## Project Structure

```
entertainment-media-analyzer/
│
├── scrapers/
│   ├── __init__.py
│   ├── oscar_films.py       <- Scrapes Oscar film data
│   ├── tv_shows.py          <- Scrapes TV show catalog
│   ├── tv_schedule.py       <- Scrapes TV episode schedules
│   └── billboard.py         <- Scrapes Billboard music charts
│
├── config/
│   ├── __init__.py
│   └── database.py          <- MongoDB connection handler
│
├── analysis/
│   ├── __init__.py
│   ├── cleaner.py           <- Data cleaning pipeline
│   └── insights.py          <- Business analytics & reports
│
├── screenshots/
│   ├── 1.png                <- Scraping phase output
│   ├── 2.png                <- Cleaning phase output
│   ├── 3.png                <- Insights output part 1
│   └── 4.png                <- Insights output part 2
│
├── .env                     <- MongoDB credentials (not in repo)
├── .gitignore
├── requirements.txt
├── prompts.txt              <- AI prompts used
├── app.py                   <- Main pipeline runner
└── README.md
```

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/niteshkumarnithu059/entertainment-media-analyzer.git
cd entertainment-media-analyzer
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure MongoDB
Create `.env` file:
```
MONGODB_URI=your_mongodb_connection_string
DB_NAME=entertainment_db
```

### 4. Run full pipeline
```bash
python app.py
```

### 5. Run only insights
```bash
python analysis/insights.py
```

### 6. Test MongoDB connection
```bash
python config/database.py
```

---

## MongoDB Collections

| Collection | Source | Records |
|------------|--------|---------|
| `oscar_films` | scrapethissite.com | 87 |
| `tv_shows` | api.tvmaze.com | 485 |
| `tv_schedule` | api.tvmaze.com | 1,623 |
| `billboard_charts` | billboard.com | 300 |
| **Total** | 4 sources | **2,495** |

---

## Sample Results

```
INSIGHT 1 >> TOP 10 MOST AWARDED OSCAR FILMS
  1. Gravity          | Year: 2013 | Awards: 7 | Best Picture: NO
  2. Mad Max: Fury Rd | Year: 2015 | Awards: 6 | Best Picture: NO
  3. The Artist       | Year: 2011 | Awards: 5 | Best Picture: YES

INSIGHT 3 >> TOP 10 HIGHEST RATED TV SHOWS
  1. Breaking Bad     | Rating: 9.2 | Drama, Crime, Thriller
  2. Band of Brothers | Rating: 9.0 | Drama, Action, War
  3. Firefly          | Rating: 8.9 | Drama, Adventure

INSIGHT 6 >> TOP ARTISTS ON BILLBOARD CHARTS
  1. Noah Kahan       | Appearances: 24 | Best Position: #1
  2. Taylor Swift     | Appearances:  8 | Best Position: #8
```

---

## Output Screenshots

### Scraping Phase
![Scraping](screenshots/1.png)

### Cleaning Phase
![Cleaning](screenshots/2.png)

### Insights Part 1
![Insights 1](screenshots/3.png)

### Insights Part 2
![Insights 2](screenshots/4.png)

---

## Author

**Nitesh Kumar Puchakayala**
SRH University Hamburg — Data Management Project
Summer Semester 2026