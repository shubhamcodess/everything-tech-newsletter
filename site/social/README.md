# Social preview card

`card.html` is the 1280x640 preview image (light day-shift paper, the site fonts). Render it to `site/static/social-card.png` (used as og:image):

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --force-device-scale-factor=1 --window-size=1280,640 --virtual-time-budget=5000 --screenshot=site/static/social-card.png "file://$PWD/site/social/card.html"
```

For the GitHub repo preview, upload the same PNG in Settings → General → Social preview.
