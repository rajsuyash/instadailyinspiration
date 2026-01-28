import random
import config

# Fallback list of Lord Krishna quotes (high quality, verified)
KRISHNA_QUOTES = [
    "You have the right to work, but for the work's sake only. You have no right to the fruits of work.",
    "Change is the law of the universe. You can be a millionaire, or a pauper in an instant.",
    "The soul can never be cut to pieces by any weapon, nor burned by fire, nor moistened by water, nor withered by the wind.",
    "Man is made by his belief. As he believes, so he is.",
    "There is neither this world, nor the world beyond, nor happiness for the one who doubts.",
    "Delusion arises from anger. The mind is bewildered by delusion.",
    "Set thy heart upon thy work, but never on its reward.",
    "Perform your obligatory duty, because action is indeed better than inaction.",
    "He who has no attachments can really love others, for his love is pure and divine.",
    "The only way you can conquer me is through love and there I am gladly conquered.",
    "Happiness is a state of mind, that has nothing to do with the external world.",
    "Whatever happened, happened for the good. Whatever is happening, is happening for the good. Whatever will happen, will also happen for the good.",
    "We are kept from our goal not by obstacles, but by a clear path to a lesser goal.",
    "A person is the friend of himself, and he is also the enemy of himself.",
    "Calmness, gentleness, silence, self-restraint, and purity: these are the disciplines of the mind."
]

def get_viral_script(niche=None):
    """
    In a full production env, this would call OpenAI/Gemini to generate a fresh script.
    For now, we return a random high-quality quote from our database.
    This ensures reliability even without an API key.
    """
    # If niche is different or we add LLM Logic later, we put it here.
    
    selected_quote = random.choice(KRISHNA_QUOTES)
    
    # We can format the script to be more 'reel-like'
    # Intro: "Lord Krishna Says..."
    # Body: The Quote
    # Outro: "Hare Krishna"
    
    script_text = f"Lord Krishna says: {selected_quote}"
    
    return script_text

if __name__ == "__main__":
    print(get_viral_script())
