import argparse
from pathlib import Path

from .config import load_config
from .reddit_client import build_reddit_client, fetch_hot_posts
from .report import generate_markdown_report


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate robotics community insight reports.")
    parser.add_argument("--config", default="config/subreddits.yaml", help="Path to YAML config file.")
    parser.add_argument("--limit", type=int, default=10, help="Posts per community.")
    parser.add_argument("--output", default="community_report.md", help="Output report path.")
    args = parser.parse_args()

    cfg = load_config(args.config)
    reddit = build_reddit_client()
    posts = fetch_hot_posts(reddit, cfg["communities"], limit=args.limit)
    report = generate_markdown_report(posts, cfg["keywords"])

    output = Path(args.output)
    output.write_text(report, encoding="utf-8")
    print(f"Wrote report to {output}")


if __name__ == "__main__":
    main()
