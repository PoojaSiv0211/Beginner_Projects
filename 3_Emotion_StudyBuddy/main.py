POS = {"good","great","happy","excited","love","awesome","nice","cool","confident"}
NEG = {"sad","tired","angry","upset","hate","worried","anxious","bad","stressed"}

def sentiment(text):
    words = {w.strip('.,!?').lower() for w in text.split()}
    score = sum((w in POS) - (w in NEG) for w in words)
    return "positive" if score>0 else "negative" if score<0 else "neutral"

def reply(user):
    s = sentiment(user)
    if s=="positive":
        return "Great! Start a 25-min Pomodoro on your toughest topic."
    if s=="negative":
        return "I hear you. Breathe. Let's do 5 flashcards for a small win."
    return "Okay. What's one task to finish in 25 minutes? I'll keep you on track."

if __name__=="__main__":
    for msg in ["I'm happy and excited","Feeling tired and stressed","okay let's study"]:
        print(f"User: {msg}\nBot:  {reply(msg)}\n")
