import os
from typing import Iterable

import praw
from dotenv import load_dotenv

from .models import CommunityPost


REDDIT_BASE_URL = "https://www.reddit.com"


def build_reddit_client() -> praw.Reddit:
    load_dotenv()
    return praw.Reddit(
        client_id=os.getenv("REDDIT_CLIENT_ID"),
        client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
        username=os.getenv("REDDIT_USERNAME"),
        password=os.getenv("REDDIT_PASSWORD"),
        user_agent=os.getenv(
            "REDDIT_USER_AGENT",
            "robotics_community_insights/0.1 by u/your_username",
        ),
    )


def normalize_submission(submission) -> CommunityPost:
    permalink = f"{REDDIT_BASE_URL}{submission.permalink}"
    excerpt = (getattr(submission, "selftext", "") or "").strip().replace("\n", " ")
    if len(excerpt) > 280:
        excerpt = excerpt[:277] + "..."

    return CommunityPost(
        subreddit=str(submission.subreddit),
        title=submission.title,
        score=int(submission.score or 0),
        upvote_ratio=float(getattr(submission, "upvote_ratio", 0.0) or 0.0),
        num_comments=int(submission.num_comments or 0),
        created_utc=float(submission.created_utc),
        url=submission.url,
        permalink=permalink,
        excerpt=excerpt,
    )


def fetch_hot_posts(reddit: praw.Reddit, communities: Iterable[str], limit: int = 10) -> list[CommunityPost]:
    posts: list[CommunityPost] = []
    for community in communities:
        subreddit = reddit.subreddit(community)
        for submission in subreddit.hot(limit=limit):
            posts.append(normalize_submission(submission))
    return posts
