"""
News sources configuration for the AI Newsletter MVP.
Each category contains relevant RSS feeds and news sources.
"""

NEWS_SOURCES = {
    "AI": {
        "name": "Artificial Intelligence",
        "description": "Latest developments in AI, machine learning, and automation",
        "sources": [
            {
                "name": "OpenAI Blog",
                "url": "https://openai.com/blog/rss.xml",
                "type": "rss"
            },
            {
                "name": "Google AI Blog",
                "url": "https://ai.googleblog.com/feeds/posts/default",
                "type": "rss"
            },
            {
                "name": "Anthropic Blog",
                "url": "https://www.anthropic.com/news/rss.xml",
                "type": "rss"
            },
            {
                "name": "MIT Technology Review - AI",
                "url": "https://www.technologyreview.com/topic/artificial-intelligence/feed/",
                "type": "rss"
            },
            {
                "name": "Towards Data Science",
                "url": "https://towardsdatascience.com/feed",
                "type": "rss"
            }
        ]
    },
    "Machine Learning": {
        "name": "Machine Learning",
        "description": "ML algorithms, research papers, and practical applications",
        "sources": [
            {
                "name": "Papers with Code",
                "url": "https://paperswithcode.com/rss",
                "type": "rss"
            },
            {
                "name": "Distill.pub",
                "url": "https://distill.pub/rss.xml",
                "type": "rss"
            },
            {
                "name": "Fast.ai Blog",
                "url": "https://www.fast.ai/posts/index.xml",
                "type": "rss"
            },
            {
                "name": "Google Research Blog",
                "url": "https://research.googleblog.com/feeds/posts/default",
                "type": "rss"
            }
        ]
    },
    "Tech Industry": {
        "name": "Technology Industry",
        "description": "Tech industry news, startups, and innovation trends",
        "sources": [
            {
                "name": "TechCrunch",
                "url": "https://techcrunch.com/feed/",
                "type": "rss"
            },
            {
                "name": "The Verge",
                "url": "https://www.theverge.com/rss/index.xml",
                "type": "rss"
            },
            {
                "name": "Ars Technica",
                "url": "https://feeds.arstechnica.com/arstechnica/index/",
                "type": "rss"
            },
            {
                "name": "Hacker News",
                "url": "https://hnrss.org/frontpage",
                "type": "rss"
            }
        ]
    },
    "Startups": {
        "name": "Startups & Innovation",
        "description": "Startup ecosystem, funding news, and entrepreneurial insights",
        "sources": [
            {
                "name": "YC Blog",
                "url": "https://blog.ycombinator.com/feed/",
                "type": "rss"
            },
            {
                "name": "First Round Review",
                "url": "https://review.firstround.com/feed",
                "type": "rss"
            },
            {
                "name": "Andreessen Horowitz Blog",
                "url": "https://a16z.com/feed/",
                "type": "rss"
            },
            {
                "name": "Product Hunt",
                "url": "https://www.producthunt.com/feed",
                "type": "rss"
            }
        ]
    }
}
