from .models import CommunityPost
from .scoring import heat_score


def generate_markdown_report(posts: list[CommunityPost], keywords: list[str] | None = None, top_n: int = 20) -> str:
    keywords = keywords or []
    ranked = sorted(posts, key=lambda p: heat_score(p, keywords), reverse=True)[:top_n]

    lines = ["# Robotics Community Insights Report", ""]
    lines.append("This report summarizes public community discussions and links back to original conversations.")
    lines.append("")

    for idx, post in enumerate(ranked, start=1):
        lines.append(f"## {idx}. {post.title}")
        lines.append(f"- Community: r/{post.subreddit}")
        lines.append(f"- Score: {post.score}")
        lines.append(f"- Comments: {post.num_comments}")
        lines.append(f"- Heat score: {heat_score(post, keywords):.1f}")
        lines.append(f"- Original discussion: {post.permalink}")
        if post.excerpt:
            lines.append(f"- Excerpt: {post.excerpt}")
        lines.append("")

    return "\n".join(lines)
