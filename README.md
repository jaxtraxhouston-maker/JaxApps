# JaxApps

Updates for LumiCue, a slides, lighting and MIDI app for worship services.

- `beta/` holds the beta updates that LumiCue downloads by itself.

## Website

The JaxApps website is in `site/`. To change the words, edit `site-source/build.py` and run `python3 site-source/build.py`. The look is in `site/style.css`, the tile carousel in `site/app.js` and the tile drawings in `site-source/art.py`. Netlify puts changes to `site/` online by itself. The `beta/` folder is for LumiCue updates and must stay where it is.
