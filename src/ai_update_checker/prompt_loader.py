"""
Utility for loading prompts from external files with template support.
"""
import os
from pathlib import Path
from typing import Dict, Optional, Any
from datetime import datetime


class PromptLoader:
    """Loads and manages prompts from external files."""
    
    def __init__(self, prompts_dir: Optional[str] = None):
        """
        Initialize the prompt loader.
        
        Args:
            prompts_dir: Path to prompts directory. If None, uses default location.
        """
        if prompts_dir is None:
            # Get the directory of this file, then go to prompts/
            current_dir = Path(__file__).parent
            prompts_dir = current_dir / "prompts"
        
        self.prompts_dir = Path(prompts_dir)
        self._cache: Dict[str, str] = {}
    
    def load_prompt(self, prompt_name: str, use_cache: bool = True, **variables) -> str:
        """
        Load a prompt from file with optional variable substitution.
        
        Args:
            prompt_name: Name of the prompt file (without .txt extension)
            use_cache: Whether to use cached version if available
            **variables: Variables to substitute in the prompt template
            
        Returns:
            The prompt content as string with variables substituted
            
        Raises:
            FileNotFoundError: If prompt file doesn't exist
        """
        cache_key = f"{prompt_name}_{hash(str(sorted(variables.items())))}"
        
        if use_cache and cache_key in self._cache:
            return self._cache[cache_key]
        
        prompt_file = self.prompts_dir / f"{prompt_name}.txt"
        
        if not prompt_file.exists():
            raise FileNotFoundError(f"Prompt file not found: {prompt_file}")
        
        with open(prompt_file, 'r', encoding='utf-8') as f:
            content = f.read().strip()
        
        # Substitute only provided placeholders like {package_name} without
        # interpreting other braces in the prompt (e.g., JSON blocks)
        if variables:
            for key, value in variables.items():
                placeholder = '{' + str(key) + '}'
                content = content.replace(placeholder, str(value))
        
        if use_cache:
            self._cache[cache_key] = content
        
        return content
    
    def list_prompts(self) -> list:
        """List all available prompt files."""
        if not self.prompts_dir.exists():
            return []
        
        return [f.stem for f in self.prompts_dir.glob("*.txt")]
    
    def clear_cache(self):
        """Clear the prompt cache."""
        self._cache.clear()


# Convenience function for quick access
def get_prompt(prompt_name: str, prompts_dir: Optional[str] = None) -> str:
    """
    Quick function to load a single prompt.
    
    Args:
        prompt_name: Name of the prompt file
        prompts_dir: Path to prompts directory
        
    Returns:
        The prompt content
    """
    loader = PromptLoader(prompts_dir)
    return loader.load_prompt(prompt_name)
