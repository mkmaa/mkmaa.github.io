import json
from scholarly import scholarly

USER_ID = "yVsShYQAAAAJ"  # Google Scholar ID

def fetch_scholar_stats(user_id):

    author = scholarly.search_author_id(user_id)
    author = scholarly.fill(author, sections=["indices", "publications"])

    total_citations = author.get("citedby", 0)
    h_index = author.get("hindex", 0)
    i10_index = author.get("i10index", 0)

    papers = []
    for pub in author["publications"]:
        pub_filled = scholarly.fill(pub)
        papers.append({
            "title": pub_filled["bib"]["title"],
            "citations": pub_filled.get("num_citations", 0),
            "year": pub_filled["bib"].get("pub_year", "N/A"),
        })

    return {
        "total": {
            "citations": total_citations,
            "h_index": h_index,
            "i10_index": i10_index
        },
        "papers": papers
    }


def save_for_badge(stats, filename="gs_data_shieldsio.json"):
    badge_data = {
        "schemaVersion": 1,
        "label": "Citations",
        "message": str(stats["total"]["citations"]),
        "color": "9cf"
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(badge_data, f, indent=2, ensure_ascii=False)


def save_full_stats(stats, filename="gs_full_stats.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    stats = fetch_scholar_stats(USER_ID)
    save_for_badge(stats)
    save_full_stats(stats)
    print("Updated stats:", stats["total"])





# import json, time
# from scholarly import scholarly

# USER_ID = "yVsShYQAAAAJ"

# def log(msg):
#     print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)

# def fetch_scholar_stats(user_id):
#     log("search_author_id...")
#     author = scholarly.search_author_id(user_id)

#     log("fill(author, indices+publications)...")
#     author = scholarly.fill(author, sections=["indices", "publications"])

#     log("extract totals...")
#     total_citations = author.get("citedby", 0)
#     h_index = author.get("hindex", 0)
#     i10_index = author.get("i10index", 0)

#     papers = []
#     pubs = author.get("publications", [])
#     log(f"got {len(pubs)} publications; start filling each pub...")

#     for i, pub in enumerate(pubs, 1):
#         title = pub.get("bib", {}).get("title", "N/A")
#         log(f"fill(pub) {i}/{len(pubs)}: {title[:60]}")
#         pub_filled = scholarly.fill(pub)   # ← 这里最容易卡/触发限流
#         papers.append({
#             "title": pub_filled["bib"]["title"],
#             "citations": pub_filled.get("num_citations", 0),
#             "year": pub_filled["bib"].get("pub_year", "N/A"),
#         })

#     return {
#         "total": {
#             "citations": total_citations,
#             "h_index": h_index,
#             "i10_index": i10_index
#         },
#         "papers": papers
#     }


# def save_for_badge(stats, filename="gs_data_shieldsio.json"):
#     badge_data = {
#         "schemaVersion": 1,
#         "label": "Citations",
#         "message": str(stats["total"]["citations"]),
#         "color": "9cf"
#     }
#     with open(filename, "w", encoding="utf-8") as f:
#         json.dump(badge_data, f, indent=2, ensure_ascii=False)


# def save_full_stats(stats, filename="gs_full_stats.json"):
#     with open(filename, "w", encoding="utf-8") as f:
#         json.dump(stats, f, indent=2, ensure_ascii=False)


# if __name__ == "__main__":
#     stats = fetch_scholar_stats(USER_ID)
#     save_for_badge(stats)
#     save_full_stats(stats)
#     print("Updated stats:", stats["total"])
