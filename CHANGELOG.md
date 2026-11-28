# Meridian Nova changelog

## Nova 2 (black / pink-maroon edition)
- New black and pink-maroon interface: smooth page transitions, animated score bars, slide-in mobile menu with scrim, sticky blurred top bar, reduced-motion support.
- Fixed: deleting a research record or speech failed (code looked up `researchs` / `speechs`).
- Fixed: "Open / learn from this result" now opens the page, scrolls to the record and highlights it.
- Fixed: `javascript:` source links are no longer rendered as clickable.
- Fixed: import validates every list and fills missing ids/dates; storage errors show a message instead of failing silently.
- Fixed: stale offline cache. The service worker is now network-first with cache fallback (cache v3).
- Added: PWA icons (installable), hash routing (#research etc.), `/` shortcut to focus search, search term highlighting, search refreshes after edits, Updates filter in the library, example records button.
- Judge: whole-word matching (no more "data" matching "database"), agenda-focus check using the agenda field.

## Nova rebuild
- Added a standalone Adaptive Search page, weighted lexical ranking, local query history, and a substantive-depth audit.
