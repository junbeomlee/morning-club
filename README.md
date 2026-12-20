# morning club

One static page (`index.html`) for the morning club: 아침 식탁 on Wednesdays and 아침 운동 on Fridays, both at 6:30.

## Applications

Apply buttons open a Google Form. Set its link in `APPLY_URL` near the top of the script in `index.html`. While `APPLY_URL` is empty, the buttons open an in-page draft form that sends nothing, so do not go live without it.

## Deploy

Vercel, imported from this repo with no build step (Framework preset: Other). Every push to `main` deploys.
