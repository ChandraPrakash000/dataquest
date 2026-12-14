DATAQUEST — INSTALLABLE WEB APP

Files:
- index.html: the app
- manifest.webmanifest: install/app metadata
- sw.js: offline cache
- icon.svg: app icon

LOCAL PREVIEW:
Open index.html in a modern browser. Some PWA features (installation and offline service worker) require HTTPS hosting or localhost.

FREE HOSTING WITH GITHUB PAGES:
1. Sign in to GitHub and create a new public repository named dataquest.
2. Upload all four files from this folder to the repository's root (not inside another folder).
3. Open the repository's Settings > Pages.
4. Under Build and deployment, choose Deploy from a branch.
5. Select branch main and folder /(root), then Save.
6. Wait for GitHub Pages to publish. It will show a website URL.
7. Open that URL in Chrome on Android, tap the browser menu, then Install app / Add to Home screen.
8. On Windows Chrome or Edge, open the URL and use the install icon in the address bar or browser menu.

NOTES:
- Progress is stored locally in each browser/device and does not sync between devices.
- This starter version uses guided, prewritten tutor replies; it is not connected to live AI.
- Do not place private API keys in these files.
