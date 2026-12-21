# Platen

A private toolkit of 185 tools that run entirely in your browser. Nothing is uploaded and nothing is tracked.

**Live site:** https://meet-ball831.github.io/platen/

## What is inside

- **PDF:** merge, split, extract/delete/reorder pages, rotate, crop, resize, N-up, booklet, watermark, text, page numbers and Bates numbering, sign, protect and restrict, unlock, compress, text and image extraction, one-page inspector
- **Images:** convert, compress, resize, crop, 21 effects in one tool, funny face filters with stickers and meme text, background removal, green screen, favicons, social sizes
- **Audio and video:** audio editor and converter, voice changer, video editor, compress to a target size (8 MB, 10 MB, 25 MB, custom), funny video filters, funny camera, GIF maker, recorders, tone generators
- **Text, developer, data, design, business, social and utility tools**

## Funny filters and face detection

Funny Face Filters, Funny Video Filters and Funny Camera warp and decorate pictures around a center point that you choose with the X, Y and Size sliders. The site does not include a face-tracking model.

Funny Camera has an optional "Follow my face" setting that uses the browser's built-in Shape Detection API (`FaceDetector`). Support is very limited:

- **Chrome and other Chromium browsers (Edge, Brave, Opera):** the face detector is not enabled by default. It only appears after you turn on `chrome://flags/#enable-experimental-web-platform-features`, and even then it depends on the operating system and device supporting it (Chrome's documentation says to check the platform support matrix). Barcode detection is the only part of the API that Chrome enables by default.
- **Firefox and Safari:** no documentation found that either browser supports face detection, so assume it is unavailable.
- **Everywhere else:** the site checks for support and quietly turns the option off, so the filters still work with the sliders.

Source: Chrome for Developers, "The Shape Detection API". Browser support can change, so check the current compatibility tables before relying on it.

## How it works

The whole site is one self-contained `index.html`: no build step, no dependencies, no network requests. Fonts are embedded. It works offline once loaded, and you can open the file straight from disk.

## Run locally

Open `index.html` in a modern browser (Chrome or Edge recommended for video and camera tools).

## Deploy on GitHub Pages

Settings, Pages, Source: Deploy from a branch, Branch: `main`, Folder: `/ (root)`.

## Notes

- Video tools re-encode in real time in your browser.
- The voice changer records first, then processes; it is not a live voice changer.
- Stickers are emoji, so they look different on different devices.
- AES-256 encrypted PDFs are not supported yet.
- Old tool links, favorites and recents are redirected to the merged tools.
- Favorites, recent tools and invoice drafts are stored in your browser's local storage only.
