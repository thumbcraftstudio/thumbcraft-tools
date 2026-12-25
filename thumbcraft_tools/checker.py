import re
def check_thumbnail_text(text):
    words=text.strip().split(); issues=[]; tips=[]
    if not words: issues.append("Text is empty")
    if len(words)>5: issues.append("More than 5 words: hard to read at small size"); tips.append("Keep 2-4 big words")
    if len(text)>40: issues.append("Over 40 characters: shorten it")
    if text.isupper() and len(words)>3: issues.append("All caps long text can look spammy")
    if re.search(r"[!?]{3,}",text): issues.append("Too many punctuation marks")
    if words and max(len(x) for x in words)>14: issues.append("One word is very long")
    score=max(0,100-25*len(issues))
    return {"text":text,"words":len(words),"characters":len(text),"score":score,"issues":issues,"tips":tips,"ok":score>75}
def check_title(title):
    issues=[]
    if len(title)>70: issues.append("Title over 70 characters may be truncated")
    if len(title)<10: issues.append("Title is very short")
    if title.isupper() and title: issues.append("All-caps title")
    if title.count("!")>2: issues.append("Too many exclamation marks")
    return {"title":title,"characters":len(title),"issues":issues,"ok":not issues}
def suggest_thumbnail(text,limit=4):
    words=[w.strip("!?.,") for w in text.split() if w.strip()]
    return " ".join(words[:limit]).title()
def check_hashtags(tags):
    tags=[t if t.startswith("#") else "#"+t for t in tags.split() if t]
    issues=[]
    if len(tags)>15: issues.append("More than 15 hashtags: YouTube may ignore them")
    if any(len(t)>30 for t in tags): issues.append("A hashtag is very long")
    return {"hashtags":tags,"count":len(tags),"issues":issues,"ok":not issues}
def check_batch(rows):
    return [{"thumbnail":check_thumbnail_text(r.get("thumbnail","")),"title":check_title(r.get("title","")) if r.get("title") else None,"suggestion":suggest_thumbnail(r.get("thumbnail",""))} for r in rows]
