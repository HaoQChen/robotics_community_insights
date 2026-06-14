from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class CommunityPost:
    subreddit: str
    title: str
    score: int
    upvote_ratio: float
    num_comments: int
    created_utc: float
    url: str
    permalink: str
    excerpt: str = ""

    @property
    def created_at(self) -> datetime:
        return datetime.utcfromtimestamp(self.created_utc)
