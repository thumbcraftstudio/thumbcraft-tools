from thumbcraft_tools.checker import *
def test_good(): assert check_thumbnail_text("No Clicks?")["ok"]
def test_long(): assert not check_thumbnail_text("one two three four five six seven")["ok"]
def test_title(): assert check_title("How to make better thumbnails")["ok"]
def test_suggest(): assert suggest_thumbnail("how to make better youtube thumbnails fast")=="How To Make Better"
def test_hashtags(): assert check_hashtags("#youtube #creator")["ok"]
def test_batch(): assert len(check_batch([{"thumbnail":"No Clicks?","title":"Good title here"}]))==1
