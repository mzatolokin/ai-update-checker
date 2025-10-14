
import os
import argparse
import json
from dotenv import load_dotenv
from perplexity import Perplexity
from .prompt_loader import PromptLoader
from .software_config import get_default_software_config, SoftwareConfig
from datetime import datetime

# Load environment variables from .env file
load_dotenv()


def main():
    parser = argparse.ArgumentParser(description="AI Update Checker")
    parser.add_argument(
        "-c", "--config", dest="config_path", help="Path to software config JSON file"
    )
    args = parser.parse_args()
    print("AI Update Checker - Checking for software updates...")
    
    # Get API key from environment variable
    api_key = os.getenv("PERPLEXITY_API_KEY")
    if not api_key:
        print("Error: PERPLEXITY_API_KEY environment variable is not set.")
        print("Please set your Perplexity API key in the .env file or as an environment variable.")
        return
    
    try:
        # Initialize components
        prompt_loader = PromptLoader()
        if args.config_path:
            software_config = SoftwareConfig()
            software_config.load_from_file(args.config_path)
        else:
            software_config = get_default_software_config()
        
        print(f"Checking updates for {len(software_config.software_list)} software packages:")
        for item in software_config.software_list:
            print(f"  - {item.name} (current: {item.current_version})")
        
        # Initialize Perplexity client
        client = Perplexity(api_key=api_key)
        
        # Process each software item individually
        for i, item in enumerate(software_config.software_list, 1):
            print(f"\n--- Checking {i}/{len(software_config.software_list)}: {item.name} ---")
            
            # Load prompt with individual software data (matches template variables)
            prompt = prompt_loader.load_prompt(
                "ai_updates_check",
                package_name=item.name
            )
            try:
                # Use chat completions so the model can follow the JSON instruction
                chat = client.chat.completions.create(
                    model="sonar",
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0,
                    max_tokens=256,
                )

                # Print raw model output (should be your JSON)
                if getattr(chat, "choices", None) and chat.choices:
                    content = getattr(chat.choices[0].message, "content", "")
                    # Try to parse JSON and print latest_version
                    try:
                        text = content.strip()
                        # Strip markdown code fences if present
                        if text.startswith("```"):
                            # remove first fence line, then strip trailing fence
                            lines = text.splitlines()
                            # drop first line (``` or ```json)
                            if lines:
                                lines = lines[1:]
                            # remove trailing fence line if present
                            if lines and lines[-1].strip().startswith("```"):
                                lines = lines[:-1]
                            text = "\n".join(lines).strip()

                        data = None
                        try:
                            data = json.loads(text)
                        except Exception:
                            # Try to extract the first JSON object from the text
                            import re
                            m = re.search(r"\{[\s\S]*\}", text)
                            if m:
                                data = json.loads(m.group(0))

                        if not isinstance(data, dict):
                            raise ValueError("No JSON object found")
                        latest_version = data.get("latest_version")
                        if latest_version:
                            print(f"  latest_version: {latest_version}")
                        else:
                            print("  latest_version not found in JSON")
                    except Exception:
                        print("  Failed to parse JSON for latest_version")
                else:
                    print(f"  No completion returned for {item.name}")
                    
            except Exception as e:
                print(f"Error checking {item.name}: {e}")
                continue
            
    except Exception as e:
        print(f"Error occurred: {e}")
        print("Please check your API key and try again.")


if __name__ == "__main__":
    main()