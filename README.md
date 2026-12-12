# Freight Navigator Podcast

Public feed: https://podcast.thefreightnavigator.com/feed.xml

How it works: DJ Horn's n8n instance writes and voices each weekly episode, then sends the MP3 and show notes to the podcast Worker
(podcast.thefreightnavigator.com), which stores the MP3 as a GitHub release asset here and starts the `publish-episode` Action.
The Action renders a static-cover MP4 for YouTube, updates `episodes/*.json`, rebuilds `feed.xml` and `index.html`, and calls n8n back.
n8n then uploads the video to YouTube.

Episodes are written and voiced with AI tools from public news sources (cited in each episode's show notes).
