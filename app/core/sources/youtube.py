from urllib.parse import urlparse, parse_qs

from youtube_transcript_api import YouTubeTranscriptApi, FetchedTranscript


def detect_source(url: str) -> str:
    '''
    Detect if the source is one of the available sources:
    - Youtube
    - ArXiv
    
    Arguments:
    url: str - The URL of the content to be summarized
    
    Returns:
    str - The source of the content (e.g., "Youtube", "ArXiv")
    '''
    
    if "youtube.com" in url or "youtu.be" in url:
        return "Youtube"
    elif "arxiv.org" in url:
        return "ArXiv"
    else:
        raise ValueError(f"Unsupported source: {url}")
    

def get_video_id(url: str) -> str:
    '''
    Get the video ID from a YouTube URL.
    
    Arguments:
    url: str - The URL of the YouTube video
    
    Returns:
    str - The video ID (e.g., "abc123" for "https://youtu.be/abc123?t=42")
    '''
    
    # Without "https://", urlparse cannot tell the domain from the path
    if "://" not in url:
        url = "https://" + url
    
    parts = urlparse(url)
    path = parts.path.strip("/").split("/")     # "/shorts/abc123" -> ["shorts", "abc123"]
    video_id = ""
    
    if parts.netloc.endswith("youtu.be"):                               # youtu.be/ID
        video_id = path[0]
    elif path[0] == "watch":                                            # youtube.com/watch?v=ID
        video_id = parse_qs(parts.query).get("v", [""])[0]
    elif path[0] in ("shorts", "live", "embed") and len(path) > 1:      # youtube.com/shorts/ID
        video_id = path[1]
    
    if not video_id:
        raise ValueError(f"No video ID found in URL: {url}")
    
    return video_id


def extract_youtube_content(url: str) -> FetchedTranscript:
    '''
    Extract the transcript of a YouTube video given its URL.
    
    Arguments:
    url: str - The URL of the YouTube video
    
    Returns:
    FetchedTranscript - The transcript object fetched from YouTube
    '''
    
    # Check first if the URL is valid   
    if not url:
        raise ValueError("URL cannot be empty.")
    
    # Detect the source of the content and create Ytt API object
    source = detect_source(url)
    ytt_api = YouTubeTranscriptApi()

    # Extract the transcript based on the detected source. Currently only Youtube is supported, but this can be extended to other sources in the future.
    if source == "Youtube":
        video_id = get_video_id(url)
        result = ytt_api.fetch(video_id)
        return result
    else:
        raise ValueError(f"Unsupported source: {url}")
            

def youtube_digest(ytt_object: FetchedTranscript) -> str:
    '''
    Process the transcript of a YouTube video and extract key points.
    
    Arguments:
    object: FetchedTranscript - The transcript object fetched from YouTube
    
    Returns:
    list[str] - A list of key points extracted from the transcript
    '''
    
    ytt_text = []
    for entry in ytt_object:
        text = entry.text
        ytt_text.append(text)
  
    # Create a full text string from the list 
    ytt_text_string = " ".join(ytt_text)
    
    return ytt_text_string
 
            
def get_content_digest(url: str) -> str:
    '''
    Get the content digest for a given URL.
    
    Arguments:
    url: str - The URL of the content to be summarized
    
    Returns:
    str - The content digest (summary) of the content
    '''
    
    content = extract_youtube_content(url)
    return youtube_digest(content)
 
        
    