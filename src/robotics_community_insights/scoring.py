from time import time
from .models import CommunityPost


def keyword_bonus(post: CommunityPost, keywords: list[str]) -> float:
    text = f"{post.title} {post.excerpt}".lower()
    return sum(2.0 for keyword in keywords if keyword.lower() in text)


def recency_bonus(created_utc: float) -> float:
    age_hours = max((time() - created_utc) / 3600, 0)
    if age_hours <= 24:
        return 10.0
    if age_hours <= 72:
        return 5.0
    if age_hours <= 168:
        return 2.0
    return 0.0


def heat_score(post: CommunityPost, keywords: list[str] | None = None) -> float:
    keywords = keywords or []
    return (
        post.score * 0.4
        + post.num_comments * 1.5
        + post.upvote_ratio * 5.0
        + recency_bonus(post.created_utc)
        + keyword_bonus(post, keywords)
    )
