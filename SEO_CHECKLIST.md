# SR-ONE SEO: what is done, and what only you can do

Written 10 December 2026. Final status updated 11 December 2026.

---

## Status at 11 December 2026

| Item | Status | What is left |
|---|---|---|
| On-page SEO: six service pages, keyword titles and H1s, schema, sitemap (7 URLs) | **Live** | Nothing |
| Google Search Console: domain verified, sitemap submitted, indexing requested for all 7 pages | **Done** | Check the Pages and Performance reports in 1–2 weeks |
| Bing Webmaster Tools (imported from Search Console) | **Done** | Nothing |
| IndexNow: key file live, all 7 URLs submitted | **Done** | Run `python _indexnow.py` after each new page or article |
| Google Business Profile: SR-ONE Consultancy, 5 categories, 8 services, description, service areas India / US / UK / Netherlands, no public address | **Created, not visible** | **Verify it.** Search "my business" as consultancysrone@gmail.com, then Get verified. Add your logo and opening hours. |
| LinkedIn company page | On hold | Sign in to LinkedIn (code to consultancysrone@gmail.com), create the page, send the URL so it can go into `script.js` (footer) and the schema `sameAs` |
| Clutch | Saved at step 4 of 5 | Add a ZIP code and street address, then choose service lines. Clutch validates locations in 7–10 business days. |
| GoodFirms | Sign-up form partly filled | Your name and a password, then confirm the email |
| Sortlist | Blocked by Cloudflare in the built-in browser | Sign up in your own browser |
| JustDial, Sulekha | Not started | Phone code (OTP) sent to +91 85778 56681 |
| Articles (one every 2 weeks) | Not started | Titles are listed in the audit report |
| Real case studies to replace the "Demo" ones | Not started | One or two real projects |

All directory text (tagline, descriptions, service split, rate, founding year) is in
`D:\sroneconsultancy-seo\Directory_Listing_Kit.md`. The full audit and keyword map are in
`D:\sroneconsultancy-seo\SEO_Audit_and_Plan_2026-12-11.md`.

**Do these next, in order:** verify the Business Profile, then finish Clutch and GoodFirms, then publish the first article.

---

## The honest version first

On 10 December, `site:sroneconsultancy.com` returned **zero results**. That is not a
keyword problem. The site was live, served over HTTPS, `www` redirected correctly and
Googlebot was not blocked. Google simply had not crawled it yet, because the domain was
three days old and nothing on the internet linked to it.

Two things follow from that.

**Nobody can make a three-day-old domain rank first for "digital marketing".** That term
is contested by agencies with ten years of backlinks and thousands of pages. Any agency
that promises you page one for it inside a quarter is either bidding on your own brand
name or lying. What *is* winnable in weeks to months:

| Realistic target | Why |
|---|---|
| `SR-ONE Consultancy` | Your own brand. Should be #1 within days of indexing. |
| `hotel revenue management consultant India` | Narrow, specific, little competition. |
| `RevPAR optimisation consultant` | Same. Hospitality is your least crowded service. |
| `IT staffing consultancy India` + role variants | Long-tail, high intent. |
| `digital marketing consultancy for B2B` | Qualified by "consultancy" and "B2B". |

**The bottleneck is indexing, and part of it needs your Google login.** I cannot verify a
Search Console property or create a LinkedIn page for you. Those are items 1 to 4 below
and they matter more than anything in the code.

---

## Do these four, in this order. They are worth more than everything else combined.

### 1. Google Search Console — verify the domain and submit the sitemap

1. Go to <https://search.google.com/search-console>, sign in.
2. Add property → **Domain** → `sroneconsultancy.com`.
3. It will give you a TXT record. Add it in **Cloudflare → DNS**, then click Verify.
4. Once verified: **Sitemaps** → enter `sitemap.xml` → Submit.
5. **URL Inspection** → paste `https://sroneconsultancy.com/` → **Request Indexing**.
   Repeat for each of the four service pages. This is the single fastest way to get
   crawled; it usually takes hours to days rather than weeks.

### 2. Bing Webmaster Tools

<https://www.bing.com/webmasters>. You can import directly from Search Console once
step 1 is done. Bing also feeds DuckDuckGo and ChatGPT search, so it is not optional
any more.

### 3. LinkedIn company page

Create it, fill in the website field with `https://sroneconsultancy.com`, then send me
the URL. Two reasons it is on this list above everything else:

- It is usually the **fastest external signal** that gets a brand-new domain crawled.
- It is the one entry Google reads as a `sameAs` identity signal, and the schema on the
  site currently ships with `"sameAs": []` because there is nothing to put in it.

When you have the URL, paste it into `script.js`, in `CONFIG.socialLinks.linkedin`. Until
then the footer link stays hidden on purpose — a link to `#` is worse than no link.

### 4. Google Business Profile

<https://business.google.com>. Even as a service-area business with no walk-in office,
this is how you appear in Google Maps and the local pack, and it is the strongest local
signal available to a consultancy. You will need to confirm a service area and a contact
address during setup.

---

## Also worth doing, once the four above are done

- **Directory listings with a real link back.** Clutch, GoodFirms, Sortlist, DesignRush
  for the marketing and technology work; Hotel Tech Report for the revenue management
  practice. These are legitimate backlinks, not link farms.
- **A business email on your own domain.** `consultancysrone@gmail.com` works, but
  `hello@sroneconsultancy.com` signals an established firm and costs very little. Buyers
  notice this, and so does Google's assessment of business legitimacy.
- **Replace the demo case studies.** Every case study on the home page is currently
  labelled "Demo Case Study" with a "Demo Client" testimonial. That is honest, and I have
  left it alone because inventing clients is not something I will do. But thin or
  placeholder content is a real ranking drag and a real conversion drag. One genuine,
  named engagement is worth more than four invented ones.
- **Start publishing.** The Insights section is hidden in the markup. Four to six real
  articles, one per service, aimed at a question a buyer actually asks, is how a site
  like this builds topical authority. "How to calculate RevPAR and what moves it" will
  out-earn any amount of meta tag work.
- **Privacy and Terms as real pages.** They are currently JavaScript overlays on the home
  page, so they have no URL of their own and cannot be linked from the service pages or
  cited by anyone. Low priority for ranking, but it matters for trust and for some
  directory listings.

---

## What was changed in the repository on 10 December

Run `python build_seo_pages.py` after editing any service-page content. The four pages
are generated from one template, so editing them by hand gets discarded on the next run.

**Four new service landing pages**, each targeting its own keyword cluster, each with a
unique title, description, canonical URL, `h1`, around 900 words of real copy, a scope
grid, an FAQ, cross-links to the other three, and three schema blocks (BreadcrumbList,
Service with a 14-country `areaServed`, and FAQPage, which is the one that can earn an
expandable result in Google):

- `/digital-marketing/`
- `/technology-consulting/`
- `/it-staffing/`
- `/hotel-revenue-management/`

**Home page**
- Title rewritten keyword-first. SR-ONE has no brand search volume yet, so opening the
  title with the brand wasted the characters that matter most.
- Description trimmed to 146 characters so Google stops truncating it.
- `h1` gained a fourth, visible line: "Digital Marketing, Technology & Staffing
  Consultancy". The three brand words still dominate the design. The previous `h1` read
  "People. Technology. Growth." and contained no term anyone searches for, which wasted
  the strongest on-page signal a page has.
- The single `ProfessionalService` schema block became a `@graph` carrying Organization,
  WebSite and ProfessionalService, with all 14 countries in `areaServed` and the four
  services linked to their new pages.
- The four service card buttons now link to the service pages instead of to `#contact`.
- Footer service links now point at the service pages.
- Instagram and Facebook placeholders removed; LinkedIn kept, hidden until it has a URL.

**Site files**
- `sitemap.xml` regenerated with all five URLs and `lastmod` dates.
- `404.html` added, `noindex, follow`, linking to all four services.
- `robots.txt` updated — **see the warning in that file**. Cloudflare is serving its own
  managed robots.txt for this domain, so the repository copy is currently ignored. It
  does allow Googlebot and does point at the right sitemap, so nothing is blocked; it is
  documented so the next person does not lose an afternoon to it.
- `script.js`: `initLegalOverlays()` threw on any page without the legal overlay markup,
  which would have broken every script after it on the four new pages.

---

## What to expect, and when

| Week | What should happen |
|---|---|
| 1 | Indexed after you request it in Search Console. `site:sroneconsultancy.com` starts returning the five pages. |
| 2–4 | Ranking #1 for "SR-ONE Consultancy". Impressions appear in Search Console for long-tail service terms. |
| 2–3 months | First organic enquiries, most likely on the hotel revenue management and staffing pages, because those terms are the least contested. |
| 6+ months | Competitive terms become realistic, and only with published articles and real backlinks behind them. |

If nothing is indexed two weeks after you request indexing, tell me and I will look at it
again. That would mean something is wrong rather than something is slow.

---

## 11 December 2026 update

Two more pages were added: `/power-bi-data-analytics/` and `/ai-automation-consulting/`. That makes six service pages, and the sitemap now has 7 URLs. Request indexing for all of them in step 1 above. The Technology page was retitled to cloud, automation and software, so it does not compete with them. The full audit and keyword map are in `D:\sroneconsultancy-seo\SEO_Audit_and_Plan_2026-12-11.md`.
