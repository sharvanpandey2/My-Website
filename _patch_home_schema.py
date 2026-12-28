# -*- coding: utf-8 -*-
"""Replace the home page's single ProfessionalService block with a schema @graph.

WHY. The original block described the business but told Google nothing about the site:
no Organization identity to attach a knowledge panel to, no WebSite entity, no list of
the countries SR-ONE actually sells into, and no link from the home page to the four
service pages that now exist. A @graph carries all of that and still validates as one
block.

Idempotent: keyed on a mark the new text introduces, so re-running is a no-op.
Run from the repo root:  python _patch_home_schema.py
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "index.html")

COUNTRIES = [
    "India", "United States", "United Kingdom", "Ireland", "Germany", "Netherlands",
    "France", "Poland", "Thailand", "Singapore", "Japan", "Canada", "Australia",
    "United Arab Emirates",
]
AREA = ",".join('{"@type":"Country","name":"%s"}' % c for c in COUNTRIES)

SERVICES = [
    ("Digital Marketing Consulting", "digital-marketing",
     "SEO, paid marketing, social media marketing, content strategy, marketing "
     "analytics, lead generation and conversion optimization."),
    ("Technology Consulting", "technology-consulting",
     "Data and analytics, business intelligence, cloud solutions, automation, AI "
     "solutions, software development and digital transformation."),
    ("IT Staffing and Recruitment", "it-staffing",
     "IT staffing, contract staffing, permanent recruitment, staff augmentation and "
     "specialist technology and digital marketing talent."),
    ("Hotel Revenue Management Consulting", "hotel-revenue-management",
     "Hotel revenue management, RevPAR and ADR optimization, distribution and channel "
     "strategy, OTA and direct booking strategy, hotel operations and PMS/RMS."),
]
OFFERS = ",".join(
    '{"@type":"Offer","itemOffered":{"@type":"Service","name":"%s","url":'
    '"https://sroneconsultancy.com/%s/","description":"%s"}}' % (n, s, d)
    for n, s, d in SERVICES)

NEW = '''<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
  {"@type":"Organization",
   "@id":"https://sroneconsultancy.com/#organization",
   "name":"SR-ONE Consultancy",
   "alternateName":["SR-ONE","SR ONE","SR One","SRONE","SR One Consultancy","SRONE Consultancy"],
   "url":"https://sroneconsultancy.com/",
   "logo":{"@type":"ImageObject","url":"https://sroneconsultancy.com/srone-logo.svg"},
   "image":"https://sroneconsultancy.com/og-image.png",
   "email":"consultancysrone@gmail.com",
   "telephone":"+91-9696260564",
   "slogan":"People. Technology. Growth.",
   "description":"SR-ONE Consultancy provides digital marketing, technology consulting, IT staffing and recruitment, and hotel revenue management and operations consulting.",
   "areaServed":[%(area)s],
   "contactPoint":[{"@type":"ContactPoint","contactType":"sales","email":"consultancysrone@gmail.com","telephone":"+91-9696260564","availableLanguage":["English","Hindi"]}],
   "sameAs":[]},
  {"@type":"WebSite",
   "@id":"https://sroneconsultancy.com/#website",
   "url":"https://sroneconsultancy.com/",
   "name":"SR-ONE Consultancy",
   "alternateName":["SR-ONE","SR ONE","SR One","SRONE","SR One Consultancy","SRONE Consultancy"],
   "inLanguage":"en",
   "publisher":{"@id":"https://sroneconsultancy.com/#organization"}},
  {"@type":"ProfessionalService",
   "@id":"https://sroneconsultancy.com/#business",
   "name":"SR-ONE Consultancy",
   "url":"https://sroneconsultancy.com/",
   "image":"https://sroneconsultancy.com/og-image.png",
   "email":"consultancysrone@gmail.com",
   "telephone":"+91-9696260564",
   "priceRange":"$$",
   "parentOrganization":{"@id":"https://sroneconsultancy.com/#organization"},
   "description":"Digital marketing, technology consulting, IT staffing and hotel revenue management consulting for businesses in India and 13 other countries.",
   "areaServed":[%(area)s],
   "makesOffer":[%(offers)s]}
]}
</script>''' % {"area": AREA, "offers": OFFERS}

MARK = 'https://sroneconsultancy.com/#organization'

s = io.open(P, encoding="utf-8").read()
if MARK in s:
    print("already applied")
    sys.exit(0)

start = s.find('<script type="application/ld+json">')
end = s.find("</script>", start)
if start < 0 or end < 0:
    raise SystemExit("could not find the JSON-LD block in index.html")
end += len("</script>")

old = s[start:end]
if "ProfessionalService" not in old:
    raise SystemExit("the first JSON-LD block is not the business block; aborting")

s = s[:start] + NEW + s[end:]
if MARK not in s:
    raise SystemExit("replacement applied but its mark is absent")
io.open(P, "w", encoding="utf-8", newline="\n").write(s)
print("replaced %d bytes of schema with %d bytes" % (len(old), len(NEW)))
