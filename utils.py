import string

def get_next_word(text, target, case_sensitive=True):
    translator = str.maketrans('', '', string.punctuation.replace("'", "").replace("?", ""))
    cleaned_text = text.translate(translator)
    
    words = cleaned_text.split()
    
    try:
        if case_sensitive:
            index = words.index(target)
        else:
            index = next(i for i, word in enumerate(words) if word.lower() == target.lower())
        
        if index + 1 < len(words):
            next_word = words[index + 1]
            next_word = next_word.replace("?", "")
            
            
            if next_word.replace("'", "").isalpha():
                return next_word[0].upper() + next_word[1:].replace("?", "")
            else:
                return next_word
        return None
        
    except (ValueError, StopIteration):
        return None

start_text = """
To start with:

Class list - show all classes
Entity list - show all class entities (individuals) by its classname

COMMANDS 

Which animal produces P?
(ex: Which animal produces milk?)

How long does it take to produce 1 unit of P?
(ex: How long does it take to produce 1 unit of Pumpkin?)

How long will it take to produce N units of P, with M producers? 
(ex: How long will it take to produce 10 units of Soybean, with 3 producers?)

How many materials will I need to produce N units of P? 
(ex: How many materials will I need to produce 34 units of cookie?)

How much money will I earn from N units of P? - shows min/default/max values
(ex: How much money will i earn from 5 units of pancake?)

How much money will I need to clear the site from N units of P? (bush/tree/swamp/stone)
(ex: How much money will I need to clear the site from 12 units of swamp?)

How much money will I need to buy N animals of type P with their shelters?
(ex: How much money will I need to buy 10  animals of type chicken with their shelters? )
"""