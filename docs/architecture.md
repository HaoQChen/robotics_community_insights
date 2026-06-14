# Architecture

The system follows a simple research pipeline.

```text
Public communities
        ↓
Reddit API client
        ↓
Post normalization
        ↓
Scoring and filtering
        ↓
Topic grouping
        ↓
Research report generation
        ↓
Links back to original discussions
```

## Components

### API Client

Fetches public posts from selected communities.

### Normalizer

Converts raw API responses into internal data models.

### Scoring Engine

Ranks discussions using transparent signals such as score, comment count, recency, and keyword relevance.

### Report Generator

Creates concise research summaries with original links.

### Configuration

Subreddit lists and keywords are stored in YAML configuration files.
