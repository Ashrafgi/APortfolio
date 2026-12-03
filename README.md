# ashrafgi.space

Mohamed Ashraf’s bilingual static portfolio. The Python generator uses only the standard library. The HTML, authored CSS and JavaScript, self-hosted fonts, image derivatives and CV live in dist/. Keep the tracked assets in that directory when building a fresh checkout.

## Cloudflare Pages

Connect the portfolio GitHub repository in Workers & Pages → Create → Pages → Connect to Git. Select its production branch and use the following settings.

| Setting | Value |
| --- | --- |
| Framework preset | None |
| Root directory | Repository root |
| Build command | `python3 build.py` |
| Build output directory | `dist` |
| Environment variables | None |

The canonical production origin is https://ashrafgi.space. English uses / and Arabic uses /ar/. The build generates canonical URLs, language alternates, social previews metadata, robots.txt and sitemap.xml. The top-level 404.html enables proper missing-page responses on Pages. _headers configures browser caching for static assets.

After the first Pages deployment, add **ashrafgi.space** in the Pages project's **Custom domains**. For this apex domain the DNS zone must be active in the same Cloudflare account as the Pages project. If moving DNS from another provider, copy and verify existing DNS records, including email records, before updating the nameservers at the registrar. Confirm the domain and certificate show Active, then verify HTTPS, /ar/, /sitemap.xml, /robots.txt and an unknown route on the live domain.

## Local preview

Run `python3 build.py` from the repository root, then `python3 -m http.server 3000 --directory dist`. Open http://localhost:3000.

## Content

Edit major.json, career.json, archive.json and archive-years.json for project and career information. build.py contains the bilingual templates. image-sizes.json records actual pixel dimensions of the WebP files used for responsive delivery. The original source URLs remain in the inventory. A gallery's original_gallery_available flag controls whether the site displays the corresponding external link.
