
import os
from dotenv import load_dotenv
from perplexity import Perplexity
from prompt_loader import PromptLoader

# Load environment variables from .env file
load_dotenv()


def main():
    print("Hello from ai-update-checker!")
    
    # Get API key from environment variable
    api_key = os.getenv("PERPLEXITY_API_KEY")
    if not api_key:
        print("Error: PERPLEXITY_API_KEY environment variable is not set.")
        print("Please set your Perplexity API key in the .env file or as an environment variable.")
        return
    
    try:
        # Initialize prompt loader
        prompt_loader = PromptLoader()
        
        # Load search prompt
        search_prompt = prompt_loader.load_prompt("ai_news_search")
        print(f"Using prompt: {search_prompt[:50]}...")
        
        # Initialize Perplexity client
        client = Perplexity(api_key=api_key)
        
        # Perform search using the loaded prompt
        search = client.search.create(
            query=search_prompt,
            max_results=2,
            max_tokens_per_page=1024
        )
        
        print(f"Found {len(search.results)} results:")
        for result in search.results:
            print(f"{result.title}: {result.url}")
            print("-" * 100)
            
    except Exception as e:
        print(f"Error occurred: {e}")
        print("Please check your API key and try again.")


if __name__ == "__main__":
    main()




