import re

def clean_text(text):
    
    text = text.lower()
    
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    
    return text


if __name__ == "__main__":
    
    print(clean_text("This is GREAT!!!"))