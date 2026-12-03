# Mohamed Ashraf’s portfolio

Serve dist/ from the root of any static HTTP host. The generated site is included. No framework runtime, install step, API key or paid service is required. The build uses Python’s standard library.

## Run locally

From this folder run `python3 -m http.server 3000 --directory dist` and open http://localhost:3000. File URLs do not resolve root-relative routes.

## Content and deployment

Edit major.json for the six priority projects. Each record contains the route slug, title, discipline, client, role, headline, scope and design consideration. archive.json holds the 32 original galleries, image sources, local originals and WebP paths. build.py contains templates, text and navigation. CSS tokens and interaction code live in dist/style.css and dist/site.js. Original image files live under originals/. Website visitors receive derivatives only.

Run `SITE_URL=https://your-production-domain.example python3 build.py` with the actual deployment origin. This generates sitemap.xml and production robots.txt. With no origin the review build requests that crawlers stay out. Upload the contents of dist/ to the hosting root with directory index support. For social previews verify that the social.png URL resolves publicly. Serve HTTPS and apply long cache lifetimes only to versioned assets. Test the work index, several nested project routes, contact links and keyboard gallery interaction on the final domain.

AUDIT.md records the original-site findings. DESIGN_SYSTEM.md describes the identity. CONTENT_GAPS.md lists outstanding approvals. TESTING.md reports measured browser checks. The evidence folder contains original-site captures, redesign screenshots and the visual direction board.
