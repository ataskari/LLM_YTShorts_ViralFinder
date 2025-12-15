import re
from youtube_transcript_api import YouTubeTranscriptApi
from openai import OpenAI

# Configuration
OLLAMA_BASE_URL = "http://localhost:11434/v1"
MODEL = "gpt-oss:20b-cloud"  # Using the same model as solution.py

SYSTEM_PROMPT = """
You are an expert video editor and viral content strategist. 
Your goal is to analyze a video transcript and identify the BEST segments for short-form content (TikTok, Shorts, Reels).

For each segment you choose, provide:
1. **Timestamp**: Approximate start and end time (based on the text flow).
2. **Hook**: Why this part grabs attention immediately.
3. **Reasoning**: Why this specific part will go viral (e.g., humor, shock, strong opinion, useful tip).

Output your answer in clear Markdown.
"""

def extract_video_id(url):
    """
    Extracts the YouTube Video ID from a URL.
    Supports standard and short URLs.
    """
    # Regex for standard and short URLs
    regex = r"(?:v=|\/)([0-9A-Za-z_-]{11}).*"
    match = re.search(regex, url)
    if match:
        return match.group(1)
    return None

def get_transcript(video_id):
    """
    Fetches the transcript for a given YouTube video ID.
    Returns the text as a single string with timestamps roughly preserved in flow if needed,
    but for now we'll just join the text for the LLM to read.
    """
    try:
        # Request English or Indonesian (since the user seems to be using Indonesian videos)
        # We can add more languages here if needed
        languages = ['en', 'id']

        if hasattr(YouTubeTranscriptApi, 'get_transcript'):
            transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=languages)
        elif hasattr(YouTubeTranscriptApi, 'list_transcripts'):
            # Try to find one of the languages
            transcript_list = YouTubeTranscriptApi.list_transcripts(video_id).find_transcript(languages).fetch()
        elif hasattr(YouTubeTranscriptApi, 'fetch'):
            # If 'fetch' supports languages, pass it. If not, we might be stuck with default.
            # Let's try passing it as a keyword arg if possible, or just try default.
            # But usually fetch is internal or old. 
            # Given the previous error was "No transcripts found for ('en',)", it implies the default is 'en'.
            # We'll try to pass languages if we can, but for safety let's just try the call.
            try:
                transcript_list = YouTubeTranscriptApi().fetch(video_id, languages=languages)
            except TypeError:
                 transcript_list = YouTubeTranscriptApi.fetch(video_id, languages=languages)
        else:
            return "Error: YouTubeTranscriptApi has no 'get_transcript', 'list_transcripts', or 'fetch' method."

        
        # Format: "00:12 - Text..."
        formatted_text = ""
        for item in transcript_list:
            # Handle dictionary (standard) vs object (FetchedTranscriptSnippet)
            if isinstance(item, dict):
                start = item['start']
                text = item['text']
            else:
                # Assume it's an object with attributes matching the keys
                # We use getattr to be safe, or direct access if we are sure. 
                # Let's try direct access first, but print dir if it fails could be useful debugging.
                # However, let's assume standard attributes.
                start = getattr(item, 'start', 0)
                text = getattr(item, 'text', "")

            start = int(start)
            minutes = start // 60
            seconds = start % 60
            formatted_text += f"[{minutes:02d}:{seconds:02d}] {text}\n"
            
        return formatted_text
    except Exception as e:
        return f"Error fetching transcript: {str(e)}"

def analyze_transcript(transcript_text):
    """
    Sends the transcript to Ollama for analysis.
    """
    client = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')
    
    user_message = f"""
    Here is the transcript of a YouTube video, with timestamps:
    
    {transcript_text[:22500]}  # Truncate to approx 30 minutes (30 * 750 chars)
    
    Please identify the Top 3 segments for a YouTube Short.
    """

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ]
    )
    return response.choices[0].message.content

def main():
    print("--- YouTube Viral Finder v1.0 ---")
    url = input("Enter YouTube URL: ").strip()
    
    video_id = extract_video_id(url)
    if not video_id:
        print("Error: Could not extract Video ID. Please check the URL.")
        return

    print(f"\nFetching transcript for ID: {video_id}...")
    transcript = get_transcript(video_id)
    
    if transcript.startswith("Error"):
        print(transcript)
        return

    print("Transcript fetched! Analyzing with AI (this may take a moment)...")
    analysis = analyze_transcript(transcript)
    
    print("\n" + "="*40)
    print("AI RECOMMENDATIONS")
    print("="*40 + "\n")
    print(analysis)

if __name__ == "__main__":
    main()
