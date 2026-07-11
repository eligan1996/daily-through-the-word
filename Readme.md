# Daily Through the Word — Auto Poster

## Description
A Python CLI tool that posts daily scripture and devotional content simultaneously to Bluesky and Mastodon with a single command. Built for the Daily Through the Word devotional brand.

## Requirements
- Python 3.11+
- atproto
- Mastodon.py
- python-dotenv

## Installation

1. Clone this repository:
   git clone https://github.com/eligan1996/daily-through-the-word.git
   cd daily-through-the-word

2. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate

3. Install the required dependencies:
   pip install atproto Mastodon.py python-dotenv

## Setup

1. **Bluesky** — Get your App Password:
   - Log into bsky.app
   - Go to Settings → Privacy and Security → App Passwords
   - Create a new App Password and copy it

2. **Mastodon** — Get your Access Token:
   - Log into mastodon.social
   - Go to Preferences → Development → New Application
   - Select write:statuses scope and copy the Access Token

3. **Create a .env file** in the project root and add your credentials:
   BLUESKY_HANDLE="your-email@gmail.com"
   BLUESKY_APP_PASSWORD="xxxx-xxxx-xxxx-xxxx"
   MASTODON_ACCESS_TOKEN="your-access-token"
   MASTODON_API_BASE_URL="https://mastodon.social"

## Security
- Never share or commit your .env file
- .env, venv/, and .DS_Store are excluded via .gitignore
- post.py reads credentials from .env using python-dotenv
  so no sensitive information is hardcoded in the script

## How to Run

Navigate to the project folder, activate your virtual environment, 
and run:

   source venv/bin/activate
   python3 post.py

When prompted, type your scripture or devotional message and hit Enter. 
The tool will post simultaneously to both platforms.

## Example Output

   Enter your post: The Lord is gracious and full of compassion. Psalm 145:8
   ✅ Posted to Bluesky!
   ✅ Posted to Mastodon!
   🙏 Done! Posted to all platforms.

## Current Limitations
- Posts to Bluesky and Mastodon only (X, Facebook, and Threads 
  handled separately via Buffer)
- One post at a time — no batch posting yet
- No scheduling — posts immediately on run

## Future Improvements
- Add a scheduler to auto-post at a set time daily
- Load verses from a text file for batch scheduling
- Add support for posting images
- Add confirmation prompt before posting to catch typos

## Platforms
This tool is part of a larger multi-platform posting workflow:
- Bluesky ✅ (this script)
- Mastodon ✅ (this script)
- X, Facebook, Threads ✅ (handled via Buffer)
- Instagram (manual)

## Acknowledgements
Built with guidance and assistance from Claude AI (Anthropic).