

def clean_text(text):
    stripped_text = str(text).strip() # Remove leading/trailing whitespace

    #print(f"{stripped_text}, {bool(stripped_text)}") # FOR DEBUGGING
    
    if bool(stripped_text) == False: # If the text is an empty string (as Python treats empty strings i.e. "", as False), return an error
            raise ValueError("This text is empty. Type something to save into inbox please.")
    # else
    return stripped_text

def format_item(number, text):
    return f"{number}. {text}"

