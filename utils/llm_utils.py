from google import genai
import base64
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def validate_with_llm(query, retrieved_clips):
    """
    Pass retrieved video clips to the LLM for ranking and validation, including opinion.

    Args:
        query (str): The original search query.
        retrieved_clips (list): List of retrieved video filenames.

    Returns:
        str: The LLM's response, including opinions and analysis.
    """
    # Get API key from environment variable
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        return "Error: GOOGLE_API_KEY not found. Please set it in your .env file or environment variables."
    
    # Initialize client with API key from environment
    client = genai.Client(api_key=api_key)
    
    if not retrieved_clips:
        return "No video clips retrieved for analysis."
    
    video_file_name = f"clips/{retrieved_clips[0]}"
    
    if not os.path.exists(video_file_name):
        return f"Video file not found: {video_file_name}"
    
    video_bytes = open(video_file_name, 'rb').read()

    # Encode video bytes to base64
    video_base64 = base64.b64encode(video_bytes).decode('utf-8')

    # Prompt for LLM Validation: Define a prompt for ranking and validating retrieved videos.
    prompt = f"""
    You are an AI security analyst. Given the user's query: "{query}", analyze the retrieved surveillance data below.
    
    Retrieved Surveillance Data:
    {retrieved_clips}
    Transcribe the audio from this video, giving timestamps for salient events in the video. Also provide visual descriptions.
    
    Extract and present the insights in a structured format:
    - **Summary of Events**
    - **Behavioral Patterns**
    - **Alerts & Notifications**
    - **Identifications & Profiles**
    - **Potential Threat Assessment**
    
    Ensure the response is clear, concise, and actionable.
    """
    
    # Create the content payload for the new API
    contents = [
        {
            "mime_type": "video/mp4",
            "data": video_base64,
        },
        prompt,
    ]
    
    try:
        # Use the new Gemini 3.0 API pattern
        response = client.models.generate_content(
            model="gemini-3-pro-preview",  # Can also use: "gemini-3-pro", "gemini-2.5-flash", etc.
            contents=contents
        )
        return response.text
    except Exception as e:
        return f"Error generating response: {str(e)}"
