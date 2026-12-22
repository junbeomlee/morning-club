# morning club

One static page (`index.html`) for the morning club: 아침 식탁 on Wednesdays and 아침 운동 on Fridays, both at 6:30.

## Applications

Apply buttons open a Google Form. Set its link in `APPLY_URL` near the top of the script in `index.html`. While `APPLY_URL` is empty, the buttons open an in-page draft form that sends nothing, so do not go live without it.

## Deploy

Vercel, imported from this repo with no build step (Framework preset: Other). Every push to `main` deploys.

## Icons and link preview

`favicon.svg` is the source icon; `design/icons.py` draws `favicon.ico` and `apple-touch-icon.png` from the same shapes. `og.png` (1200x630) is a headless-Chrome screenshot of `design/og.html`:

```sh
python3 design/icons.py
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
  --force-device-scale-factor=1 --virtual-time-budget=6000 --window-size=1200,630 \
  --screenshot="$PWD/og.png" "file://$PWD/design/og.html"
```

`og:image` must be an absolute URL for KakaoTalk, Facebook and most other crawlers, so `index.html` names the live domain, https://themorningclub.kr.
