# Who's This Again?

Ever had an issue where you're reading a book, and all of a sudden you read across a name, and think, "Who was this person again?" You know they've appeared previously in the novel, but you just can't seem to remember the information about a specific person.

The idea of this shortcut is that when you're reading a book, you can share some text, and it will send a request to an API that asks an LLM to look for information about the highlighted portion, using only what has been previously mentioned in the book. So no spoilers!

This project was inspired by my personal reading habits. I like to take large chunks of breaks between my reading sessions, so oftentimes I am picking up in the middle of the book after a few weeks or months. I know things that have happened, but I can't seem to remember some smaller details that I just want to look for. I don't want to flip all the way through and try to find where it is.

https://github.com/user-attachments/assets/899b4366-28cc-45b0-8d41-183fe5dca315

## How to use it

I read in Apple Books, so that's what this is built around.

- **On Mac:** highlight some text, share it to the shortcut, and ask your question.
- **On iPhone/iPad:** copy the text, then press the shortcut in Control Center. (Sharing straight to the shortcut only works on Mac.)

## Get the shortcut

| | Mac | iPhone/iPad |
|---|---|---|
| **Link** | [Add the Mac shortcut](https://www.icloud.com/shortcuts/a4f991e0ac434a83ae7b482db6f4236b) | [Add the mobile shortcut](https://www.icloud.com/shortcuts/ba5f2c4e3523459dbe4ba7178dce0737) |
| **What it looks like** | <img src="images/mac-shortcut.png" alt="The shortcut on Mac" width="400"> | <img src="images/mobile-shortcut.png" alt="The shortcut on iPhone" width="220"> |

After you add it:
1. Open the shortcut and change the URL to wherever your API is running (see [Run it yourself](#run-it-yourself)). On your phone, `localhost` won't work because that means the phone itself, so use your deployed URL.
2. On iPhone/iPad, add it to Control Center: open Control Center, tap **+**, then **Add a Control**, and pick the Shortcuts one.

## How it works

1. The shortcut sends the highlighted text, your question, and the book title to the API.
2. The API opens the EPUB and finds the highlighted text. That's how it knows where you are, since page numbers change with your font size.
3. It cuts the book off right there. Everything after your highlight never gets sent to the LLM.
4. Gemini gets everything before that point plus your question, and is told to use only that text and not anything it already knows about the book.
5. You get a 1-3 sentence answer back, and you can keep reading.

Built with FastAPI, EbookLib, BeautifulSoup, the Gemini API, and Apple Shortcuts. Mine is hosted on Render.

## Run it yourself

You'll need Python 3, a [Gemini API key](https://aistudio.google.com/apikey), and an EPUB without DRM (books bought from the Apple Books store usually won't work).

```bash
git clone https://github.com/abigailqiu/whos-this-again.git
cd whos-this-again
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
mkdir -p books
```

**Add your books.** My books aren't in this repo because they're copyrighted, so put your own EPUBs in the `books/` folder. The file name is the title you'll use, so `books/Taiwan Travelogue.epub` is `"Taiwan Travelogue"`.

**Add your API key.** Make a file called `.env` with:

```
GEMINI_API_KEY=your-key-here
```

**Start it:**

```bash
uvicorn main:app --reload
```

Then go to `http://localhost:8000/docs` to try it out. Heads up that the book text up to your highlight gets sent to Google's Gemini API.

## The API

| Endpoint | What it does |
|---|---|
| `POST /ask` | Answers a question about what you've read so far |
| `GET /books_list` | Lists the titles in your `books/` folder |

`POST /ask` takes:

```json
{
  "passage": "the text you highlighted",
  "question": "Who is this again?",
  "title": "Taiwan Travelogue"
}
```

It sends back the answer as text, or a 404 if it can't find the book or the passage. The passage has to match the book exactly (curly quotes and all), so copy it instead of typing it.

## TODO

- Universal locator within the EPUB instead of first occurrence. Right now, if you highlight just a name, it finds the first time that name shows up in the book, so highlight a whole sentence for now.
- Cache the parsed books and past answers
