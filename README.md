# Platen

A private toolkit of 185 tools that run entirely in your browser. Nothing is uploaded and nothing is tracked.

**Live site:** https://meet-ball831.github.io/platen/

## What is inside

- **PDF:** merge, split, extract/delete/reorder pages, rotate, crop, resize, N-up, booklet, watermark, text, page numbers and Bates numbering, sign, protect and restrict, unlock, compress, text and image extraction, one-page inspector
- **Images:** convert, compress, resize, crop, 21 effects in one tool, funny face filters with stickers and meme text, background removal, green screen, favicons, social sizes
- **Audio and video:** audio editor and converter, voice changer (Helium, Giant, Vocalist, Announcer, Robot, Deep, Chipmunk, etc.), video editor, compress to a target size (8 MB, 10 MB, 25 MB, custom), funny video filters, funny camera, GIF maker, recorders, tone generators
- **Text, developer, data, design, business, social and utility tools**

## Reverse-Engineered Filters and Audio Effects

- **Baby Doll Lens (Cabbage Patch Kid / "ggg11"):** Features authentic beady doll eyes ($0.17\times u$), bilateral chubby cheek bulges, rosy cheek blush, button nose, and pursed toddler mouth.
- **Voice Changer Suite (Instagram Reels & TikTok):**
  - **Helium:** $+16$ semitone pitch shift matching the viral high-pitched dialogue audio.
  - **Giant:** $-8$ semitones with $+12\text{ dB}$ resonant $200\text{ Hz}$ low-shelf bass response.
  - **Vocalist:** Dual stereo LFO chorus ($0.4\text{ Hz}$ / $0.25\text{ Hz}$), high-presence vocal EQ, and slapback delay.
  - **Announcer:** Broadcast vocal strip with $80\text{ Hz}$ high-pass, $180\text{ Hz}$ warmth, $2.8\text{ kHz}$ speech clarity, soft-clipping compressor, and room acoustic reflection.
  - **Robot:** $55\text{ Hz}$ carrier ring modulation blended with $12\text{ ms}$ metallic comb-filtering.

## Face Detection & Tracking

Funny Face Filters, Funny Video Filters and Funny Camera track facial landmark anchors (eyes, nose, mouth, chin, cheeks). The site embeds an OpenCV LBP frontal face cascade detector for automatic face location, and includes manual drag handles and real-time pixel template tracking.

## Notes

- All processing is 100% offline in your browser with zero server uploads or external network requests.
- Single self-contained bundle with embedded typography and assets.
