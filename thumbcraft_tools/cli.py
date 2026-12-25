import argparse, json, csv, sys
from .checker import *
def main():
    p=argparse.ArgumentParser(prog="thumbcraft",description="Check YouTube thumbnail text, title and hashtags")
    p.add_argument("--thumbnail",default="",help="Thumbnail text")
    p.add_argument("--title",default="",help="Video title")
    p.add_argument("--hashtags",default="",help="Hashtags, space separated")
    p.add_argument("--csv",default="",help="CSV file with thumbnail,title columns (batch mode)")
    p.add_argument("--suggest",action="store_true",help="Suggest shorter thumbnail text")
    a=p.parse_args()
    if a.csv:
        with open(a.csv,newline="",encoding="utf-8") as f: rows=list(csv.DictReader(f))
        print(json.dumps(check_batch(rows),indent=2)); return
    if not a.thumbnail: p.error("--thumbnail is required unless --csv is used")
    out={"thumbnail":check_thumbnail_text(a.thumbnail),"title":check_title(a.title) if a.title else None,"hashtags":check_hashtags(a.hashtags) if a.hashtags else None}
    if a.suggest: out["suggestion"]=suggest_thumbnail(a.thumbnail)
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
