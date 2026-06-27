# Google Trends Scraper API

A FastAPI-based Google Trends scraper that returns publicly available Google Trends data.

## Features

- Interest Over Time
- Related Queries
- Related Topics (when available)

## Setup

Create a virtual environment:

bash
python -m venv venv


Activate virtual environment:

bash
venv\Scripts\activate


Install dependencies:

bash
pip install -r requirements.txt


## Run

bash
python -m uvicorn app.main:app --reload --port 9002


## Swagger Documentation

text
http://127.0.0.1:9002/docs


## Endpoint

### Search Trends

http
GET /trends/search


Query Parameter:

text
keyword


Example:

http
GET /trends/search?keyword=python


Example Response:

json
{
  "success": true,
  "data": {
    "keyword": "python",
    "interest_over_time": [],
    "related_queries": [],
    "related_topics": []
  }
}


## Notes

Google Trends data depends on Google's availability. Repeated requests may occasionally trigger Google rate limiting (HTTP 429). The application handles these cases gracefully.