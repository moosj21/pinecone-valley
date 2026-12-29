# Pinecone Valley

A cozy, 100% offline-first life-sim, sneaky campground adventure, and cabin yard builder designed for kids on tablets (iPad & Fire HD 8) and desktop browsers.

Zero ads. Zero tracking. Zero external CDNs or accounts. Everything saves right on the device.

## Phase 1 Highlights

- **3 Connected Zones**: Cozy **Cabin Yard**, sneaky **Pine Campground**, and sunny **Sparkle Lake**
- **6 Animal Neighbors**:
  - **Maple Owl** (Cabin Clearing) — welcome guide & daily decorating quests
  - **Pippa Fox** (Campground) — sneaking tips & foraging quests
  - **Chef Bramble** (Campground) — camp cook who trades Pinecoins & decor for picnic snacks
  - **Barnaby Bear** (Sparkle Lake Shop) — buys fish/snacks and sells disguises, fishing rods, & the Yard Starter Pack
  - **Waffles Duck** (Sparkle Lake Pier) — fishing tips & daily angler quests
  - **Pebble Turtle** (East Shore) — master builder trading resources for rare yard items
- **10 Fish Species** in the Critter Journal: Minnow, Sunfish, Rainbow Trout, Mud Catfish, Lake Star, Silver Bass, Golden Koi, Sunken Chest, Pearl Clam, and Moon Jelly
- **24 Craftable & Buildable Yard Items**: decks, paths, carpets, stepping stones, flowers, fences, cozy beds, glowing campfires & lanterns, blossom trees, mini tents, duck ponds, star fountains, rainbow slides, treehouses, trampolines, and more
- **8 Disguises & Perks**: Camper Look, Ranger Cap, Chef Hat, Cool Shades, Ninja Wrap, Sparkle Tiara, Bouncy Helmet, and Valley Crown
- **Rich Avatar Customizer**: 10 ear styles, 6 back accessories, 8 skin/fur colors, 8 shirt colors, and 8 hair colors — editable anytime from Options or the Disguise Closet
- **3 Kid Save Slots**: separate campers, yards, backpacks, quests, and journals stored in `localStorage` (`pinecone-valley-save-v1`)
- **Kid-Friendly Options**: Sound toggle, Ranger Mode (**Chill** vs **Sneaky**), Day Speed (**Relaxed** vs **Normal**), collapsible Next Goal banner, Sugar Sprint snack boost, built-in **How to Play** guide, and instant **Warp Home to Cabin**

## Local Preview

Run a simple static server from this folder:

```bash
python3 -m http.server 8080
```

Then open `http://localhost:8080` in your browser.

*(Optional)* Generate app icons before deploying as a Progressive Web App:

```bash
python3 scripts/generate_icons.py
```

## Deploy to GitHub Pages

1. Push the `pinecone-valley` folder to a GitHub repository (`.nojekyll` is already included so GitHub Pages serves everything cleanly).
2. In GitHub, go to **Settings → Pages → Build and deployment**.
3. Choose **Deploy from a branch**, select your default branch and folder (`/` or `/pinecone-valley` depending on repo layout), and click **Save**.
4. Open the published HTTPS URL once while online so the Service Worker (`pinecone-valley-v1`) caches every file for offline play.

## Install on iPad & Fire Tablet

### iPad (Safari)
1. Open the hosted **Pinecone Valley** URL in **Safari**.
2. Wait until the **Offline Ready ✓** badge appears on the title screen.
3. Tap the **Share** button (square with upward arrow) and pick **Add to Home Screen**.
4. Tap **Add** — Pinecone Valley now launches full-screen offline!

### Amazon Fire HD 8 (Silk Browser)
1. Open the hosted **Pinecone Valley** URL in **Silk Browser**.
2. Wait for the **Offline Ready ✓** badge on the title screen.
3. Tap the **Menu** button (three dots) and select **Add to Home Screen** (or **Bookmark** for quick offline launch).
4. Rotate to landscape (`1280×800`) for the roomiest tablet layout!
