def modify_text(base_text: str, movement: str) -> str:
    """
    Applies the head movement to alter or enhance the base ISL translation.
    """
    base_text = base_text.strip()
    if not base_text:
        return ""
        
    modifiers = {
        "nod": " (affirmed)",
        "shake": " (negated)",
        "tilt": " (uncertain)",
        "neutral": ""
    }
    
    modifier = modifiers.get(movement, "")
    return base_text + modifier
