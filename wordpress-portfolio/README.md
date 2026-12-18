# Azim Khan Portfolio — WordPress Version (Hostinger ke liye)

Ye folder aapke **same static portfolio** ko WordPress me convert karke deta hai, taaki aap
baad me text, photos aur blog posts **khud edit/update kar sako** — koi coding nahi chahiye.

Is folder me 3 cheezein hain:

| File | Kya hai |
|---|---|
| `azim-portfolio.zip` | WordPress **theme** — design, CSS, JS, saari photos/logos ke saath |
| `azim-content.xml` | **Content import file** — saari pages (Home, About, Projects…) aur 4 blog stories |
| `azim-portfolio/` | Theme ke source files (ZIP yahin se banta hai) |
| `tools/build_package.py` | Build script — static site badalne par package dobara generate karta hai |

> **Note:** Repo ki original static files (`index.html` waghera) bilkul waisi hi hain,
> jaise pehle the. Ye WordPress version unke upar se bana hai aur uske saath sync rehta hai.

---

## Pehli baar install kaise karein (step by step)

### Step 1 — Hostinger par WordPress install karein

1. **hPanel** kholiye (hostinger login) → **Websites** → apni site par **Manage** karein.
2. Left sidebar me **Website → Auto Installer** kholein → **WordPress** select karein.
3. Detail bharein:
   - **Website title:** `Azim Khan`
   - **Administrator email / username / password** — ye aapka WP login hai
     (username `"admin"` mat rakhiye, strong password banayein)
4. **Next** → latest version, language `English` rakhin, update schedule me
   **"Update only to minor version"** → **Install**.
5. Install ke baad site: `https://aapkidomain.com` aur admin panel:
   `https://aapkidomain.com/wp-admin`

**SSL (https) on karein:** hPanel → WordPress → **Overview** → **Force HTTPS** toggle ON.
(Aggle step me bhi domain DNS Hostinger par point hona chahiye — usually Auto Installer
khud handle kar leta hai.)

---

### Step 2 — Theme upload karein

1. `wp-admin` me login karein.
2. **Appearance → Themes → Add New Theme → Upload Theme**.
3. `azim-portfolio.zip` select karein → **Upload Now** → **Activate**.

> ⚠️ Theme ka folder naam `azim-portfolio` hi rehne dein — site ke image URLs usi par
> depend karte hain.

---

### Step 3 — Content import karein (pages + blog posts)

1. **Plugins → Add New Plugin** → search **"WordPress Importer"** (publisher:
   `wordpressdotorg`) → **Install Now → Activate**.
2. **Tools → Import** → **WordPress** ke saamne **Run Importer**.
3. **Choose File** → `azim-content.xml` → **Upload file and import**.
4. Agar author select karne ka option aaye to apna **admin account** choose karein → **Submit**.
   ("Download and import file attachments" checkbox ka koi effect nahi — sab images theme
   me bundled hain, alag se import ki zarurat nahi.)

Import ke baad ye mil jayega:

- **13 Pages:** Home, About, Experience, Projects, Expertise, Highlights, Media, Contact,
  Journal (blog list), aur 4 project detail pages (Ericsson, L&T Bengaluru, L&T Mahape, Luminous)
- **4 Posts:** media stories (Growth built on delivery, The people behind the process,
  From concept to handover, Design vision on the ground)

---

### Step 4 — Zaroori settings

1. **Settings → Reading**
   - "Your homepage displays" → **A static page**
   - Homepage: **Home** → Save
   - "Discourage search engines…" **UNCHECKED** rakhein (SEO ke liye)
2. **Settings → Permalinks** → **Post name** select → **Save Changes**.
   (⚠️ Ye zaroori hai — `/about/` jaise links tabhi chalenge.)
3. **Settings → General**
   - Site Title: `Azim Khan`
   - Tagline: `Chief Executive Officer, FocusOn Interiors — PAN-India design & build`
     (ye meta description fallback hai)
4. **Default content delete karein:** Posts → "Hello world!" → Trash; Pages → "Sample Page" → Trash.

---

### Step 5 — Site check karein

- Home (`/`), About, Experience, Projects, Expertise, Highlights, Media, Contact kholein.
- Projects page par **sector filter** aur kisi bhi gallery photo par **click → viewer**
  (arrow keys, swipe) chal raha hai.
- Mobile width me **hamburger menu** khulta hai.
- Contact page par **Copy** buttons kaam karte hain.
- Koi gallery page ajeeb lage to: **Settings → Permalinks → dobara Save** (rewrite flush).

---

## Ab aap edit kaise karein? (rozmarra wala kaam)

### Text badalna (kisi bhi page par)

1. **Pages → All Pages** → page kholin (jaise *About*).
2. Content ek **Custom HTML block** ke andar hoga — usi ke andar apna text badlein
   (heading, paragraph — jahan change chahiye).
3. **Update** → **View Page**.

**Do baatein dhyan rakhein:**

- Sirf **text** badlein. `class="..."` / `style="..."` wale tags aur `<div>` structure ko
  mat chhuein — layout unhi se banta hai.
- Page ka **browser title** = page ka *Title* field; **meta description** = *Excerpt* box
  (Excerpt nazar na aaye to screen ke upar **Screen Options → Excerpt** tick karein).

### Naya blog post daalna

1. **Posts → Add New**.
2. Title likhein, normal blocks me likhein (paragraph, heading, image).
3. **Excerpt** me 1–2 line ki summary likhein (cards me dikhti hai).
4. **Featured image** set karein (Media Library se) — na set karein to post ki pehli
   image card par lag jaati hai.
5. **Publish.** Post apne aap `/blog/` (Journal page) par card ban ke aa jayegi.

> Media page ke 4 purane stories cards hardcoded hain (design ke hisaab se) — nayi
> posts `/blog/` par dikhti hain. Media page par bhi card add karne ho to
> **Pages → Media** ke HTML me maujood card ka pattern copy kar lein.

### Photo/ image badalna

- **Option A — same image hi replace karna (layout 100% same rahega):**
  hPanel → **Files → File Manager** → `public_html/wp-content/themes/azim-portfolio/assets/`
  → relevant folder (`images/`, `logos/`, `project-photos/`…) → usi naam se nayi file
  upload karein (overwrite). Purani file ka naam wahi rehna chahiye.
- **Option B — nayi alag image lagani:**
  WordPress **Media Library → Add New** se upload karein → uska URL copy karein →
  page ke HTML me purane `<img src="...">` ki jagah paste kar dein.

### Menu (navigation) badalna

Menu theme ke andar define hai (design ke hisaab se). Badalna ho to:
**Appearance → Theme File Editor → functions.php → `ak_nav_items()`** — wahan
`array( '/about/', 'About' )` ki tarah lines add/remove karein. Wahi list header,
mobile menu aur footer — teeno jagah lagti hai.

(Theme File Editor na dikhe to: hPanel → File Manager →
`wp-content/themes/azim-portfolio/functions.php` edit karein.)

### Contact details / footer badalna

- **Email, phone, LinkedIn** footer me hain: **Theme File Editor → footer.php**
  (aur mobile menu ke liye `header.php`).
- Contact page ke cards ka text: **Pages → Contact** (HTML block).

---

## SEO ke liye (optional but recommended)

- **Rank Math** ya **Yoast SEO** plugin install karein — har page ka title/description
  wahan se edit ho jayega.
- **LiteSpeed Cache** plugin (Hostinger ka apna hai) enable karein — site fast chalegi.
- Google Search Console me site add kar sitemap dein.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| Pages404 dikhein | **Settings → Permalinks → Save** (bina kuch badle) |
| Images404 | Theme folder ka naam `azim-portfolio` hai — na badlein; File Manager me path check karein |
| Import fail ho | File `azim-content.xml` asli honi chahiye (zip se extract karke); PHP memory kam ho to hPanel → **PHP Configuration** me limit badhayein |
| Site white screen | **hPanel → PHP Configuration** → PHP 8.1+ select karein |
| Edit ke baad layout toota | Page kholke `Ctrl+Z` (Gutenberg undo) ya HTML block me galti hata dein; sabse safe: chhota text change karein |
| Theme upload me error | ZIP ke andar folder `azim-portfolio/` hona chahiye (ye package me hai) — alag se zip mat banayein |
| Admin bhool jayein | `yourdomain.com/wp-admin` → Lost password, ya hPanel → WordPress → Reset |

**Backup:** hPanel → **Files → Backups** (ya UpdraftPlus plugin) — edit se pehle
backup lena achhi aadat hai.

---

## Package ko dobara generate karna (developers ke liye)

Static site (`index.html` etc.) me koi change ho to:

```bash
python3 wordpress-portfolio/tools/build_package.py
```

Ye `style.css`, `main.js`, `404.php`, `azim-content.xml` aur `azim-portfolio.zip`
dobara bana deta hai aur khud validate karta hai (links, images, CSS conflicts).

Tests chalane ke liye:

```bash
python3 -m unittest discover -s tests
```

---

## Design/behaviour — kya waisa hi hai jaise static site me

- Dark design system, intro animation, scroll reveals, marquee logos — sab same.
- Galleries ka on-page viewer (keyboard + swipe) — `assets/js/gallery.js`.
- No-JS fallback (photos inline, menu visible) — `header.php` ke `<noscript>` me.
- Home page ka `<title>`: *Azim Khan — Chief Executive Officer, FocusOn Interiors*
  (`functions.php` me `document_title` filter).
- JSON-LD (Person/ProfilePage) home aur about par — same as original.
- Comments/pingbacks band hain (portfolio ke liye zaroori nahi).
