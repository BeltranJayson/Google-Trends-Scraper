from pytrends.request import TrendReq


async def get_trends(keyword: str):

    result = {
        "keyword": keyword,
        "interest_over_time": [],
        "related_queries": [],
        "related_topics": []
    }

    try:

        pytrends = TrendReq(
            hl="en-US",
            tz=480
        )

        pytrends.build_payload(
            kw_list=[keyword],
            timeframe="today 12-m"
        )

        # -----------------------------
        # Interest Over Time
        # -----------------------------
        try:

            interest_df = pytrends.interest_over_time()

            if not interest_df.empty:

                for index, row in interest_df.iterrows():

                    result["interest_over_time"].append({
                        "date": str(index),
                        "interest": int(row[keyword])
                    })

        except Exception as e:
            print(f"Interest Over Time Error: {e}")

        # -----------------------------
        # Related Queries
        # -----------------------------
        try:

            related_queries_data = pytrends.related_queries()

            if (
                keyword in related_queries_data
                and related_queries_data[keyword]
            ):

                top_queries = related_queries_data[keyword].get("top")

                if top_queries is not None:

                    for _, row in top_queries.head(10).iterrows():

                        result["related_queries"].append({
                            "query": str(row.get("query", "")),
                            "value": int(row.get("value", 0))
                        })

        except Exception as e:
            print(f"Related Queries Error: {e}")

        # -----------------------------
        # Related Topics
        # -----------------------------
        try:

            related_topics_data = pytrends.related_topics()

            if (
                related_topics_data
                and keyword in related_topics_data
            ):

                topic_data = related_topics_data[keyword]

                if topic_data:

                    topics_df = topic_data.get("top")

                    if topics_df is None:
                        topics_df = topic_data.get("rising")

                    if (
                        topics_df is not None
                        and not topics_df.empty
                    ):

                        for _, row in topics_df.head(10).iterrows():

                            result["related_topics"].append({
                                "topic_title": str(
                                    row.get("topic_title", "")
                                ),
                                "topic_type": str(
                                    row.get("topic_type", "")
                                ),
                                "value": row.get("value")
                            })

        except Exception as e:

            print(
                f"Related Topics unavailable "
                f"for '{keyword}': {e}"
            )

            result["related_topics"] = []

    except Exception as e:

        print(f"Google Trends Error: {e}")

        result["message"] = str(e)

    return result