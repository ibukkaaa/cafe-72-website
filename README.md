# Cafe 72 – animated cafe website

A scroll-driven website for Cafe 72 in Basavanagudi, Bengaluru. Scrolling takes you from space down to the metro line, along the street, up the stairs and to a table, where you can open the menu or play Ludo.

**Live site:** https://cafe72.pythonanywhere.com

![The journey on a PC](docs/pc.jpg)

## What it does

- **Scroll journey:** Earth, the metro, the shopfront and a walk inside the cafe, all controlled by the scroll. Phones and PCs each get their own version.
- **Menu:** dishes on a turning table you can swipe, then the full menu with prices.
- **Ludo:** a playable board, opened from the table.
- **Story:** the lychee tree, the staircase railings and the other pieces of the cafe, told along the way.
- **Visit:** address, opening hours, directions and a call button.

## How it works

- **Scroll video on PCs:** the journey is one 1,719-frame VP9 video. The browser unpacks it in groups of 16 frames with WebCodecs, keeps only the frames near the current scroll position, and draws them to a canvas. It arrives in small pieces, so the page starts before everything has downloaded.
- **Scroll frames on phones:** WebP frames, unpacked ahead of the scroll and released once passed.
- **Fallbacks:** browsers without WebCodecs get picture frames. A Three.js version of the journey stands in if those can't load.
- **Hosting:** a small Flask app serves the static files on PythonAnywhere.

## Run it

```bash
pip install -r requirements.txt
flask --app app run
```

Then open http://127.0.0.1:5000.

## Files

| Path | What it holds |
|---|---|
| `app.py` | Flask app that serves the site |
| `site/index.html` | Page, styles, menu, Ludo and the scroll players |
| `site/trip5.js` | Three.js scenes and the main animation loop |
| `site/reel*.js` | PC scroll video, in pieces |
| `site/flight*.js`, `metro*.js`, `walk*.js` | Phone scroll frames |
| `site/wide*.js` | PC picture frames, used as the fallback |

## Credits

Made by [Aaqib Faiyad](https://github.com/ibukkaaa) with AI-assisted development. The journey scenes and the sizzler clip were made with AI video tools, modelled on the real cafe. The photos show Cafe 72 and its dishes.
