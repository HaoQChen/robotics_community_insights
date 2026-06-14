# API Usage

Robotics Community Insights uses the Reddit API to access public community discussions for research and trend discovery.

## Data Accessed

The system may access:

- Subreddit name
- Post title
- Post URL
- Post score
- Number of comments
- Created timestamp
- Short self-text excerpts when available
- Public comments for topic summarization, when explicitly enabled

## Data Not Accessed

The system does not access:

- Private messages
- Email addresses
- Account credentials other than local API credentials
- Deleted or private content
- Non-public community data

## Rate Limiting

The client is designed to use conservative request limits and respect API rate-limit headers.

## Authentication

Credentials are loaded from environment variables and should never be committed to the repository.

Required variables:

```text
REDDIT_CLIENT_ID=
REDDIT_CLIENT_SECRET=
REDDIT_USERNAME=
REDDIT_PASSWORD=
REDDIT_USER_AGENT=
```
