# hamsajaisal.github.io

The home page of my free and open source projects: https://hamsajaisal.github.io/

Pages: home (`index.html`), About Me (`about/`), Tools & Applications (`tools/`), a guide for each tool (`tools/<name>/`), and the help desk (`support/`). The blog lives in its own repository and opens at `/blogs/`.

The home, About, Tools and guide pages are made from `_build/tools.json` by `_build/build.py`. To add a tool, change a description, or add a video to a guide, edit `_build/tools.json` and run:

```
python _build/build.py
```

A video is added by setting the tool's `video` to `{"youtube": "VIDEO-ID"}` or `{"archive": "ITEM-ID"}`. A tool without a video shows no player.

Every page has English and Malayalam; the language button switches between them (`?lang=ml` in a link also works).
