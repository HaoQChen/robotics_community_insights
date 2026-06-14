from time import time

from robotics_community_insights.models import CommunityPost
from robotics_community_insights.scoring import heat_score, keyword_bonus


def make_post(**kwargs):
    defaults = dict(
        subreddit="robotics",
        title="Autonomous wheelchair navigation with ROS",
        score=100,
        upvote_ratio=0.95,
        num_comments=20,
        created_utc=time(),
        url="https://example.com",
        permalink="https://www.reddit.com/r/robotics/example",
        excerpt="A discussion about assistive technology.",
    )
    defaults.update(kwargs)
    return CommunityPost(**defaults)


def test_keyword_bonus_detects_relevant_terms():
    post = make_post()
    assert keyword_bonus(post, ["wheelchair", "ROS"]) >= 4.0


def test_heat_score_increases_with_comments():
    low = make_post(num_comments=1)
    high = make_post(num_comments=50)
    assert heat_score(high) > heat_score(low)
