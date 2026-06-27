from fastapi import FastAPI, HTTPException

from app.services.google_trends import get_trends

app = FastAPI(
    title="Google Trends Scraper API",
    version="1.0.0"
)



@app.get("/trends/search", tags=["Google Trends"])
async def trends_search(keyword: str):

    if not keyword or not keyword.strip():
        raise HTTPException(
            status_code=400,
            detail="Keyword is required"
        )

    try:

        result = await get_trends(keyword)

        return {
            "success": True,
            "data": result
        }

    except Exception as e:

        return {
            "success": False,
            "data": {
                "keyword": keyword,
                "interest_over_time": [],
                "related_queries": [],
                "related_topics": []
            },
            "message": str(e)
        }