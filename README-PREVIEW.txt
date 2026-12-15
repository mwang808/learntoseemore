LearnToSeeMore V6.0 RC — dist preview (review build, noindex; not deployed)

Preview locally:
  1. Unzip this archive.
  2. From the unzipped folder, run:
       python3 -m http.server 8080 --bind 127.0.0.1 --directory dist
  3. Open http://127.0.0.1:8080/  (Chinese: http://127.0.0.1:8080/zh/)
  4. Stop the server with Ctrl+C.

Notes:
- Serve over HTTP; do not open files directly (clean URLs need a server).
- YouTube embeds and external source links require a network connection.
  If an embed does not play, use the "Watch on YouTube" link under the player.
- This is a review build: every page carries noindex,nofollow and editorial
  status is not yet publication-approved. Do not deploy as production.
