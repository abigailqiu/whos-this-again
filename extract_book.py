import ebooklib
from ebooklib import epub 
from bs4 import BeautifulSoup

# title = book.get_metadata("DC", "title") #DC is standard XML namespace used in EPUBs to store bibligraphic metadata
# author = book.get_metadata("DC", "creator")

def parse(title: str): 
    book = epub.read_epub("books/" + title + ".epub")
    chapters = [] 
    for item in book.get_items_of_type(ebooklib.ITEM_DOCUMENT): #only processes HTML content files (no photos, css, metadata)
        soup = BeautifulSoup(item.get_body_content(), "html.parser") #get body content grabs only raw HTML bytes inside body tags
        paragraphs = [p.get_text().strip() for p in soup.find_all("p") if p.get_text().strip()] #filtering out all white space/nested tags of each paragraph tag

        if paragraphs: 
            chapters.append({
                "file_name": item.get_name, 
                "text": "\n\n".join(paragraphs)
            })
    return chapters

def slice(passage: str, title: str):
    chapters = parse(title) 
    chapter_idx = -1
    for i in range(len(chapters)): 
        if passage in chapters[i]["text"]: 
            position = chapters[i]["text"].find(passage) 
            chapter_idx = i
            break 
    if chapter_idx == -1: 
        return "Passage Not Found"
    prior_text = "\n".join(ch["text"] for ch in chapters[:chapter_idx]) 
    prior_text += chapters[chapter_idx]["text"][:position]
    return prior_text 

if __name__ == "__main__": 
    context = slice("January, Shōwa Year 29", "TaiwanTravelogue") #test
    print(context)