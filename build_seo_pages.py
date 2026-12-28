# -*- coding: utf-8 -*-
"""Generate SR-ONE's service landing pages, sitemap and robots file.

WHY THIS EXISTS. On 10 December 2026 sroneconsultancy.com returned nothing for
`site:sroneconsultancy.com`. The site was live, HTTPS-clean, www redirected to the apex and
Googlebot was not blocked. It simply had ONE page. A single page can rank for roughly one
query, and that page's <h1> read "People. Technology. Growth.", which contains no term a
buyer would ever type.

This script is the fix for the half of that problem which lives in the repository. It
builds one landing page per service, each targeting its own keyword cluster, each carrying
its own title, description, canonical, breadcrumb, Service schema and FAQ schema. The other
half -- Search Console verification, sitemap submission, the LinkedIn page -- needs a Google
login and is written up in SEO_CHECKLIST.md instead.

GENERATED, NOT HAND-EDITED. Every page here comes out of ONE template, so the four cannot
drift apart the way four hand-written files always do. Edit the data below and re-run:

    python build_seo_pages.py

Idempotent: it overwrites its own output and touches nothing else. index.html is NOT
generated -- it is edited in place, because it holds hand-written content this script has
no business rewriting.
"""
import io
import os
import re
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://sroneconsultancy.com"
TODAY = datetime.date.today().isoformat()

# The countries SR-ONE sells into. India is the base; the rest were named by the owner on
# 10 December 2026. This single list feeds areaServed in every JSON-LD block and the
# "where we work" line on every page, so the site cannot claim different coverage in two
# places -- which is exactly how a schema block and a footer start contradicting each other.
COUNTRIES = [
    "India", "United States", "United Kingdom", "Ireland", "Germany", "Netherlands",
    "France", "Poland", "Thailand", "Singapore", "Japan", "Canada", "Australia",
    "United Arab Emirates",
]
COUNTRY_PROSE = ("India, the United States, the United Kingdom, Ireland, Germany, the "
                 "Netherlands, France, Poland, Thailand, Singapore, Japan, Canada, "
                 "Australia and the UAE")

EMAIL = "consultancysrone@gmail.com"
PHONE = "+91-9696260564"
PHONE_HUMAN = "+91 96962 60564"


# ---------------------------------------------------------------------------------------
# THE PAGES. One dict per service. `kw` is the phrase the page is trying to win; it has to
# appear in the title, the h1 and the first paragraph, and nowhere else by force.
# ---------------------------------------------------------------------------------------
PAGES = [
    {
        "slug": "digital-marketing",
        "kw": "Digital Marketing Consultancy",
        "title": "Digital Marketing Consultancy | SEO & Paid | SR-ONE",
        "desc": ("Digital marketing consultancy for B2B growth: SEO, paid marketing, "
                 "social, content, analytics and lead generation. India-based, "
                 "working across 14 countries."),
        "h1": "Digital Marketing Consultancy That Turns Visibility Into Pipeline",
        "eyebrow": "Digital Marketing",
        "intro": (
            "SR-ONE is a digital marketing consultancy working with B2B and growth-stage "
            "companies that already have a product worth buying and need more of the "
            "right people to find it. We are not a volume agency selling retainers by the "
            "channel. We start from the pipeline number you need, work backwards to the "
            "channels that can realistically produce it, and run only those."),
        "sections": [
            ("Search engine optimisation that targets buying intent, not traffic", [
                "Most SEO reporting celebrates sessions. Sessions do not pay invoices. We "
                "build keyword strategy around the queries a buyer types when they are "
                "close to a decision, which are usually lower in volume and far higher in "
                "value than the head terms an agency will quote you for.",
                "The work covers technical SEO (crawlability, indexation, site speed, "
                "structured data), on-page optimisation, content gap analysis against the "
                "competitors who already outrank you, and the internal linking that "
                "decides which of your pages Google treats as the authority on a topic."]),
            ("Paid marketing with a cost-per-qualified-lead target", [
                "Google Ads, Meta and LinkedIn campaigns built against a cost per "
                "qualified lead you agree in advance, not a cost per click. We handle "
                "campaign architecture, audience and keyword research, ad creative, "
                "landing page alignment and the conversion tracking that makes the "
                "numbers trustworthy in the first place.",
                "Where spend is not producing qualified pipeline, we say so and cut it. "
                "That is the whole point of hiring a consultancy rather than an agency "
                "whose fee scales with your budget."]),
            ("Social media, content and the rest of the funnel", [
                "Content strategy and social media marketing that supports the search and "
                "paid work rather than running beside it. A content calendar that does "
                "not map to a keyword cluster or a sales objection is decoration.",
                "Conversion rate optimisation on the pages that already get traffic is "
                "usually the cheapest growth available to a business, and it is the first "
                "place we look before recommending anyone spend more on acquisition."]),
            ("Marketing analytics you can actually act on", [
                "Attribution set up properly, dashboards that answer a question rather "
                "than display every metric available, and a monthly read that tells you "
                "which channel to put the next rupee or dollar into. We work in GA4, "
                "Google Tag Manager, Looker Studio and the CRM you already run."]),
        ],
        "includes": [
            ("Digital Strategy", "Channel mix, budget allocation and a 90-day roadmap tied to a pipeline target."),
            ("SEO", "Technical, on-page and content SEO aimed at commercial-intent queries."),
            ("Paid Marketing", "Google Ads, Meta and LinkedIn run to a cost-per-qualified-lead target."),
            ("Social Media Marketing", "Organic social that supports search and sales, not vanity metrics."),
            ("Content Strategy", "Topic clusters mapped to buying stages and real sales objections."),
            ("Marketing Analytics", "GA4, GTM, Looker Studio and CRM reporting set up to be trusted."),
            ("Lead Generation", "Inbound and outbound programmes with qualification built in."),
            ("Conversion Optimization", "Landing page and funnel testing on the traffic you already have."),
        ],
        "faqs": [
            ("How long does SEO take to show results?",
             "For a new domain, expect three to six months before organic search produces "
             "meaningful enquiries, and longer in competitive categories. Technical fixes "
             "and indexation improvements show up in weeks; ranking for commercial terms "
             "does not. Any consultancy promising first-page results in 30 days is either "
             "bidding on your brand name or misleading you."),
            ("Do you work with businesses outside India?",
             "Yes. SR-ONE is based in India and works with clients across " + COUNTRY_PROSE +
             ". Engagements run remotely, with working hours aligned to your timezone."),
            ("Do you offer SEO and paid marketing separately?",
             "Yes, though they work better together. Paid search tells you within weeks "
             "which keywords convert, which is the fastest way to decide what the SEO "
             "programme should target. Running them in isolation wastes that signal."),
            ("What size of business do you work with?",
             "Mostly growth-stage and mid-market companies in technology, financial "
             "services, healthcare, retail, professional services, manufacturing and "
             "hospitality. The common factor is a product that already sells, not a "
             "particular headcount."),
        ],
    },
    {
        "slug": "technology-consulting",
        "kw": "Technology Consulting",
        # Retitled 11 December 2026 to cloud, automation and software: data/BI and AI now
        # have their own pages, and two pages chasing the same query split its ranking.
        "title": "Technology Consulting | Cloud, Automation & Software | SR-ONE",
        "desc": ("Technology consulting for cloud solutions, process automation, custom "
                 "software and digital transformation. India-based, working across "
                 "14 countries."),
        "h1": "Technology Consulting That Removes Friction Instead of Adding Tools",
        "eyebrow": "Technology Solutions",
        "intro": (
            "SR-ONE provides technology consulting to businesses that have outgrown "
            "spreadsheets and manual process but do not want a two-year transformation "
            "programme to fix it. We build the smallest thing that solves the problem, "
            "put it in production, and only then discuss what comes next."),
        "sections": [
            ("Data and analytics", [
                "Most companies do not have a data problem, they have a data trust "
                "problem: three systems give three different answers to the same question "
                "and nobody knows which to believe. We start by reconciling the sources "
                "and defining the metrics once, because no dashboard is worth building on "
                "top of numbers the business argues about.",
                "From there: data pipelines, warehouse design, and business intelligence "
                "reporting that a manager can read without a analyst sitting next to them."]),
            ("Cloud, automation and AI", [
                "Cloud migration and cloud-native build where it lowers cost or raises "
                "reliability, and not as an end in itself. Process automation aimed at the "
                "manual steps your team actually complains about, which are rarely the "
                "ones a process map identifies.",
                "AI solutions where there is a measurable task to improve: document "
                "extraction, classification, summarisation, customer-facing assistants "
                "grounded in your own content. We will tell you when a rules engine would "
                "do the job cheaper and more predictably than a model."]),
            ("Software and app development", [
                "Custom software and application development for the workflows no "
                "off-the-shelf product covers. Built to be handed over: documented, "
                "tested, and deployable by your own team or ours."]),
            ("Digital transformation, scoped honestly", [
                "Digital transformation is a label, not a project. What we deliver is a "
                "sequence of changes each of which pays for itself, ordered so the "
                "earliest ones fund the later ones. That ordering is most of the value of "
                "hiring a technology consulting partner at all."]),
        ],
        "includes": [
            ("Data & Analytics", "Pipelines, warehouse design and metric definitions the business agrees on."),
            ("Business Intelligence", "Reporting and dashboards built around decisions, not available fields."),
            ("Cloud Solutions", "Migration and cloud-native architecture where it lowers cost or risk."),
            ("Automation", "Removing the manual steps that consume your team's week."),
            ("AI Solutions", "Extraction, classification, summarisation and grounded assistants."),
            ("Software & App Development", "Custom build for workflows no product off the shelf covers."),
            ("Technology Consulting", "Architecture review, vendor selection and delivery oversight."),
            ("Digital Transformation", "A sequenced roadmap where each stage funds the next."),
        ],
        "faqs": [
            ("Do you build solutions or only advise?",
             "Both. Advice that stops at a slide deck rarely survives contact with a "
             "delivery team, so SR-ONE scopes the work and then builds it, or works "
             "alongside your engineers while they do."),
            ("Which cloud platforms do you work with?",
             "AWS, Microsoft Azure and Google Cloud. The right one is usually the one your "
             "team already knows, and we will say so rather than recommend a migration "
             "that buys nothing."),
            ("Can you work with our existing systems?",
             "Yes. Most engagements start with systems already in place: an ERP, a CRM, a "
             "warehouse, and several spreadsheets doing load-bearing work. Replacing all "
             "of it is almost never the right first move."),
            ("Do you offer AI consulting?",
             "Yes, for defined tasks with a measurable baseline. We do not take on open "
             "ended 'AI strategy' work, because without a task to improve there is nothing "
             "to evaluate the result against."),
        ],
    },
    {
        # Added 11 December 2026. Power BI and data analytics are what SR-ONE most wants to
        # sell into the US, UK and Netherlands, and before this page the only mention of them
        # was two tags inside the Technology card. "Power BI consulting" and "hire Power BI
        # developer India" are narrow, commercial queries a new domain can realistically win;
        # "data analytics" on its own is not.
        "slug": "power-bi-data-analytics",
        "kw": "Power BI Consulting and Data Analytics",
        "title": "Power BI Consulting & Dashboard Development | SR-ONE",
        "desc": ("Power BI consulting and dashboard development: data modelling, DAX "
                 "and reporting automation for teams in the US, UK, Netherlands and "
                 "India."),
        "h1": "Power BI Consulting and Dashboard Development for Decisions, Not Decoration",
        "eyebrow": "Data Analytics & Power BI",
        "intro": (
            "SR-ONE provides Power BI consulting and data analytics services to businesses "
            "that already have the data but cannot get a straight answer out of it. We build "
            "Power BI dashboards around the decisions your managers make every week, on a "
            "data model the finance team, sales team and leadership all agree on, so the "
            "meeting is about what to do next rather than whose number is right."),
        "sections": [
            ("Power BI dashboard development", [
                "A useful dashboard answers a small number of questions well. We start by "
                "agreeing those questions with the people who will use the report, then "
                "design pages around them: headline measures first, the drill-down that "
                "explains them second, and nothing on the canvas that nobody will act on.",
                "Typical builds include sales and pipeline reporting, finance and management "
                "accounts, marketing performance, operations and inventory, and HR and "
                "workforce dashboards. Each one is built to be read on a laptop in a meeting "
                "and on a phone between meetings."]),
            ("Data modelling, DAX and Power Query", [
                "Most slow or untrustworthy Power BI reports have the same cause: a weak data "
                "model underneath. We design star-schema models, write DAX measures that are "
                "documented and testable, and move transformation logic into Power Query or "
                "upstream into the warehouse where it belongs.",
                "If you already have reports that take a minute to load or give different "
                "totals on different pages, a model review is usually the fastest fix "
                "available, and it is often a short, fixed-scope piece of work."]),
            ("Data analytics and reporting automation", [
                "Connecting the sources your business actually runs on: Excel and SharePoint, "
                "SQL Server, Azure, Google Sheets, CRM and ERP systems, marketing platforms and "
                "flat-file exports. We automate the refresh so the weekly report stops being "
                "someone's Monday morning.",
                "Where Power BI is not the right tool for a question, such as a one-off "
                "analysis or a statistical model, we will do the analysis directly and tell "
                "you so rather than force it into a dashboard."]),
            ("Offshore Power BI developers for teams in the US, UK and Netherlands", [
                "SR-ONE is based in India and works with clients in the United States, the "
                "United Kingdom, the Netherlands and across Europe. A dedicated Power BI "
                "developer or analyst can work as part of your team, with overlap hours "
                "agreed for your timezone, at a lower cost than a local contractor and "
                "without the overhead of a permanent hire.",
                "Governance comes with it: workspace structure, row-level security, "
                "deployment pipelines and a handover your own team can maintain."]),
        ],
        "includes": [
            ("Power BI Dashboards", "Report design around the decisions your team makes each week."),
            ("Data Modelling", "Star-schema models that keep reports fast and totals consistent."),
            ("DAX & Power Query", "Documented measures and transformations your team can maintain."),
            ("Data Integration", "Excel, SQL, Azure, CRM, ERP and marketing platform sources."),
            ("Reporting Automation", "Scheduled refresh that replaces manual weekly reporting."),
            ("Power BI Audit", "A review of existing reports that are slow or disagree with each other."),
            ("Governance & Security", "Workspaces, row-level security and deployment pipelines."),
            ("Dedicated Power BI Developer", "An offshore developer working to your timezone."),
        ],
        "faqs": [
            ("What does a Power BI consultant do?",
             "A Power BI consultant works out which questions a business needs its reporting "
             "to answer, connects and models the data behind them, and builds the dashboards. "
             "Good consulting also covers data quality, security and a handover, so the "
             "reports keep working after the consultant leaves."),
            ("Can you fix our existing Power BI reports?",
             "Yes. Many engagements start with reports that are slow, hard to maintain, or "
             "show different numbers on different pages. We review the data model, DAX and "
             "refresh setup, then fix the causes rather than rebuild everything from scratch."),
            ("Do you work with clients in the US, UK and Netherlands?",
             "Yes. SR-ONE is based in India and works remotely with clients across " +
             COUNTRY_PROSE + ", with overlap hours agreed for your timezone."),
            ("Can we hire a dedicated Power BI developer?",
             "Yes. You can engage a dedicated Power BI developer or data analyst on a monthly "
             "basis, working inside your team and tools, or commission a fixed-scope project "
             "such as a set of dashboards or a model rebuild."),
            ("Do you work with tools other than Power BI?",
             "Yes, including Excel, SQL, Azure data services, Looker Studio and Python for "
             "analysis. Power BI is our main reporting tool because most of our clients "
             "already pay for it through Microsoft 365."),
        ],
    },
    {
        # Added 11 December 2026. "AI consulting services for small business" and "AI
        # automation" came up repeatedly in Google's own suggestions; the generic head term
        # "AI consulting" is owned by large firms and is not a realistic target.
        "slug": "ai-automation-consulting",
        "kw": "AI Consulting and Automation",
        "title": "AI Consulting & Automation Services for SMBs | SR-ONE",
        "desc": ("AI consulting and automation for small and mid-sized businesses: "
                 "document processing, AI assistants and workflow automation. US, UK, "
                 "Netherlands, India."),
        "h1": "AI Consulting and Automation Services With a Measurable Result",
        "eyebrow": "AI Services",
        "intro": (
            "SR-ONE provides AI consulting and automation services to small and mid-sized "
            "businesses that want AI to take work off their team, not add another tool to "
            "manage. We start from a specific task that costs you time or money today, "
            "measure how it is done now, and only then decide whether AI, simple automation "
            "or neither is the right answer."),
        "sections": [
            ("AI automation for everyday business processes", [
                "The best first AI projects are dull ones: reading invoices, purchase orders "
                "and forms; sorting and routing incoming email; summarising long documents; "
                "drafting first replies for a person to check. Each has a clear before and "
                "after, which is what makes the result measurable.",
                "We build these into the tools your team already uses, such as Microsoft 365, "
                "Google Workspace, your CRM or a shared inbox, so nobody has to learn a new "
                "system to benefit."]),
            ("AI assistants grounded in your own content", [
                "Internal assistants that answer questions from your own policies, product "
                "documentation or knowledge base, and customer-facing assistants that hand "
                "over to a person when they reach the limit of what they know. Answers are "
                "grounded in your content and cite where they came from."]),
            ("AI strategy that starts with a task, not a slide", [
                "If you are not sure where AI would help, we run a short assessment: which "
                "processes take the most hours, which of those are a good fit for current AI "
                "tools, what each would cost to build and run, and what it would save. You "
                "get a ranked shortlist, not a vision statement.",
                "We will also tell you where a rules-based automation would do the job more "
                "cheaply and predictably than a model, which is more often than most AI "
                "vendors admit."]),
            ("Data, privacy and AI readiness", [
                "AI is only as useful as the data it can reach. We connect it to your systems "
                "with sensible access controls, keep personal and confidential data handling "
                "in line with the rules that apply to you, including GDPR for UK and EU "
                "clients, and put basic monitoring in place so you can see what it is doing."]),
        ],
        "includes": [
            ("AI Opportunity Assessment", "A ranked list of tasks worth automating, with cost and saving."),
            ("Document Processing", "Extracting data from invoices, forms, contracts and email."),
            ("AI Assistants", "Internal and customer assistants grounded in your own content."),
            ("Workflow Automation", "Connecting AI steps into Microsoft 365, Google Workspace and CRM."),
            ("AI for Analytics", "Natural-language questions over your reporting and data."),
            ("AI-Ready Data", "Cleaning and structuring the data an AI system depends on."),
            ("Privacy & Governance", "Access control, GDPR-aware data handling and monitoring."),
            ("Training & Handover", "Your team trained to run and adjust what we build."),
        ],
        "faqs": [
            ("What does an AI consultant do for a small business?",
             "An AI consultant identifies which tasks in your business AI can realistically "
             "speed up, builds and tests the solution, and connects it to the tools you "
             "already use. The useful ones also tell you when AI is not the right answer."),
            ("How do we know if an AI project is worth it?",
             "Measure the task first: how long it takes, how often, and how many errors it "
             "produces. That baseline is what the AI solution is judged against. Without it "
             "there is no way to tell whether the project paid for itself."),
            ("Is our data safe if we use AI?",
             "It can be, with the right setup. We use business-grade AI services that do not "
             "train on your data, restrict what the system can access, and design data "
             "handling around the regulations that apply to you, such as GDPR."),
            ("Do you work with businesses in the US, UK and Netherlands?",
             "Yes. SR-ONE is based in India and works remotely with clients across " +
             COUNTRY_PROSE + "."),
        ],
    },
    {
        "slug": "it-staffing",
        "kw": "IT Staffing and Recruitment",
        "title": "IT Staffing & Recruitment Services | SR-ONE",
        "desc": ("IT staffing and recruitment: contract staffing, permanent hiring, "
                 "staff augmentation and specialist technology talent across "
                 "14 countries."),
        "h1": "IT Staffing and Recruitment, Matched to the Role You Actually Need Filled",
        "eyebrow": "Manpower / Staffing",
        "intro": (
            "SR-ONE provides IT staffing and recruitment services to companies hiring "
            "technology and digital marketing talent. We fill roles we understand. Where "
            "a brief sits outside what we can genuinely assess, we say so rather than "
            "forward a stack of CVs and let you do the screening."),
        "sections": [
            ("Contract staffing and staff augmentation", [
                "Contract staffing for a defined piece of work, and staff augmentation "
                "where you need a specialist alongside your own team for a quarter or two "
                "rather than a permanent hire. Both are faster to stand up than a "
                "permanent search and reversible if the requirement changes.",
                "We handle sourcing, technical screening, rate negotiation, onboarding and "
                "the contractual side, so the engagement does not land on your HR team."]),
            ("Permanent recruitment", [
                "Permanent hiring for engineering, data, cloud, product and digital "
                "marketing roles. A shortlist is three to five candidates we have "
                "interviewed ourselves against your brief, with notes on where each one is "
                "strong and where they are not. A shortlist of twelve is not a shortlist."]),
            ("Technology and digital marketing talent", [
                "Because SR-ONE also delivers technology and digital marketing work, we "
                "can assess the people we put forward on the same criteria our own "
                "consultants are held to. That is the practical difference between a "
                "staffing partner who has done the job and one who is matching keywords "
                "on a CV."]),
            ("Workforce solutions across borders", [
                "We place candidates with clients in " + COUNTRY_PROSE + ", including "
                "offshore and nearshore delivery teams based in India working to a client "
                "timezone. Compliance, contracting and payroll arrangements vary by "
                "country and we will walk you through what applies before you commit."]),
        ],
        "includes": [
            ("IT Staffing", "Engineering, data, cloud, QA, DevOps and support roles."),
            ("Contract Staffing", "Specialists for a defined scope, stood up in weeks."),
            ("Permanent Recruitment", "Interviewed shortlists of three to five, with honest notes."),
            ("Technology Talent", "Assessed by people who deliver the same work themselves."),
            ("Digital Marketing Talent", "SEO, paid, analytics and content specialists."),
            ("Business & Professional Staffing", "Finance, operations and project roles."),
            ("Workforce Solutions", "Offshore and nearshore teams aligned to your timezone."),
            ("Staff Augmentation", "A specialist beside your team without a permanent hire."),
        ],
        "faqs": [
            ("How quickly can you fill a role?",
             "Contract and augmentation roles typically produce a shortlist within one to "
             "two weeks. Permanent searches for specialist technology roles take longer, "
             "usually three to six weeks to shortlist, depending on how narrow the brief "
             "is and how competitive the skill set is."),
            ("Do you place candidates outside India?",
             "Yes. SR-ONE places into " + COUNTRY_PROSE + ", including offshore teams "
             "based in India working to a client's hours."),
            ("What is the difference between contract staffing and staff augmentation?",
             "Contract staffing fills a role for a fixed term against a defined scope. "
             "Staff augmentation adds a specialist to your existing team under your own "
             "management. The commercial terms are similar; the reporting line is not."),
            ("Do you charge the candidate?",
             "No. Fees are paid by the hiring company. Candidates are never charged."),
        ],
    },
    {
        "slug": "hotel-revenue-management",
        "kw": "Hotel Revenue Management Consulting",
        "title": "Hotel Revenue Management Consulting | SR-ONE",
        "desc": ("Hotel revenue management consulting: RevPAR and ADR optimisation, "
                 "distribution and channel strategy, OTA and direct booking, PMS "
                 "and RMS."),
        "h1": "Hotel Revenue Management Consulting That Moves RevPAR, Not Just Rate",
        "eyebrow": "Hospitality Consulting",
        "intro": (
            "SR-ONE provides hotel revenue management consulting to independent hotels, "
            "small groups and serviced apartment operators. RevPAR is the number that "
            "matters, and it is the product of rate and occupancy, so a strategy that "
            "lifts one by sacrificing the other has achieved nothing. We work on both, "
            "alongside the distribution mix that decides what you keep from each booking."),
        "sections": [
            ("RevPAR and ADR optimisation", [
                "Pricing built from your own demand pattern rather than a competitor's "
                "rate shop: day-of-week and seasonal curves, length-of-stay controls, "
                "lead-time behaviour, and the segment mix that produces the highest net "
                "contribution rather than the highest headline ADR.",
                "Most independent properties are leaving revenue on the table in two "
                "specific places: unmanaged shoulder dates, and a rate parity position "
                "that quietly hands margin to an OTA. Both are fixable in weeks."]),
            ("Distribution, channel strategy and direct bookings", [
                "An OTA is a sales channel, not an enemy, but paying 15 to 25 per cent "
                "commission on a guest who would have booked direct is a straightforward "
                "loss. We rebuild the channel mix so the OTAs do the job they are good at, "
                "filling distressed inventory, while the direct channel takes the demand "
                "it can win.",
                "Direct booking strategy covers the booking engine, rate parity, metasearch, "
                "the website itself and the loyalty or repeat-guest mechanics that make "
                "direct worth defending."]),
            ("Hotel operations and cost efficiency", [
                "Revenue work fails when operations cannot deliver the rate being charged. "
                "We review departmental costs, staffing rosters against occupancy, F&B "
                "contribution and the guest experience touchpoints that drive the review "
                "scores your rate position depends on."]),
            ("Property technology: PMS and RMS", [
                "Selection, implementation and configuration of property management and "
                "revenue management systems, plus the channel manager in between. A "
                "correctly configured mid-market RMS beats an expensive one nobody has "
                "set up properly, which is the more common situation by a wide margin."]),
        ],
        "includes": [
            ("Hotel Revenue Management", "Pricing, forecasting and segment strategy on your own demand data."),
            ("RevPAR & ADR Optimization", "Both halves of RevPAR, not rate at the cost of occupancy."),
            ("Distribution & Channel Strategy", "A channel mix built around net contribution per booking."),
            ("OTA & Direct Booking Strategy", "Parity, metasearch, booking engine and repeat-guest mechanics."),
            ("Hotel Operations Management", "Rosters, departmental cost and service delivery against rate."),
            ("Cost & Efficiency Optimization", "Where margin leaves the P&L, and what to do about it."),
            ("Guest Experience Strategy", "Review scores treated as a revenue input, because they are."),
            ("Property Technology (PMS/RMS)", "Selection, implementation and configuration that sticks."),
        ],
        "faqs": [
            ("What size of hotel do you work with?",
             "Independent properties and small groups, typically 20 to 250 keys, plus "
             "serviced apartment and aparthotel operators. Large chains generally have "
             "in-house revenue teams; our work is for operators who do not."),
            ("Do you work with hotels outside India?",
             "Yes. SR-ONE works with hospitality clients across " + COUNTRY_PROSE +
             ", including Gulf properties. Revenue management is largely remote work, so "
             "location is rarely a constraint."),
            ("How is hotel revenue management consulting priced?",
             "Either a fixed-scope project, such as a pricing and distribution rebuild, or "
             "an ongoing monthly retainer where we act as your outsourced revenue manager. "
             "Which one fits depends on whether you need a reset or a permanent function."),
            ("How quickly does RevPAR respond?",
             "Distribution and parity corrections often show inside one booking cycle, "
             "four to eight weeks. Pricing strategy changes take a full seasonal cycle to "
             "judge properly, because you are comparing against the same period last year."),
        ],
    },
]

SLUGS = {p["slug"]: p for p in PAGES}
NAV_ORDER = ["power-bi-data-analytics", "ai-automation-consulting", "digital-marketing",
             "technology-consulting", "it-staffing", "hotel-revenue-management"]


# ---------------------------------------------------------------------------------------
# CASE STUDIES. Same header, footer and styles as the service pages, with a shorter body.
# No client names: add one only when the client has agreed. The readiness figures were given
# by the owner on 28 December 2026; `metric_note` says what each one measures, so keep the
# two together. `date` is the publish date and does not move on a rebuild.
# ---------------------------------------------------------------------------------------
CASES = [
    {
        "slug": "tableau-to-power-bi-migration",
        "kw": "Tableau to Power BI Migration",
        "date": "2026-12-28",
        "title": "Tableau to Power BI Migration Consultant | SR-ONE",
        "desc": ("Tableau to Power BI migration case study: ChatGPT-powered conversion gets "
                 "dashboards 80\u201390% ready, then a consultant finishes and tests them."),
        "h1": "Tableau to Power BI Migration, Powered by ChatGPT",
        "intro": (
            "Moving from Tableau to Power BI usually means rebuilding every dashboard by "
            "hand. We used ChatGPT-powered AI to handle the repetitive conversion work, and "
            "kept an experienced BI developer in charge of the model, the design and the "
            "final numbers."),
        "facts": [("From", "Tableau"), ("To", "Power BI"), ("AI used", "ChatGPT"),
                  ("Checked by", "BI developer")],
        "overview": (
            "The goal was to move Tableau dashboards to Power BI without rebuilding each "
            "one from zero, and without changing the numbers people already trust."),
        "solution": (
            "We built a conversion process around ChatGPT. The AI reads the Tableau logic "
            "and drafts the Power BI version. A BI developer then completes the data model, "
            "the layout and the complex calculations, and tests the report."),
        "metric": "80\u201390%",
        "metric_label": "ready after AI conversion",
        "metric_note": "The remaining 10\u201320% is finished and tested by a BI developer.",
        "challenge": (
            "Tableau and Power BI do not work the same way. Calculated fields, level of "
            "detail (LOD) expressions and table calculations have no one-click equivalent "
            "in DAX. Rewriting them one at a time is slow, and a small mistake in one "
            "formula can change a total that managers rely on."),
        "steps": [
            ("Take stock", "List the dashboards, data sources, calculated fields, filters and parameters, and agree what is worth moving."),
            ("Convert with AI", "ChatGPT explains each Tableau calculation in plain language and drafts the matching DAX measure."),
            ("Rebuild", "A developer builds the Power BI data model and report pages, and corrects the drafted DAX where needed."),
            ("Test", "Compare Power BI with the original Tableau dashboard under the same filters, then tune the report for speed."),
        ],
        "map_head": ("In Tableau", "In Power BI"),
        "map": [
            ("Calculated field", "DAX measure or calculated column"),
            ("LOD expression", "DAX measure using CALCULATE"),
            ("Parameter", "Field parameter, numeric range parameter or slicer"),
            ("Joins and blends", "Relationships in a star-schema model"),
            ("Dashboard actions", "Cross-filtering and drill-through"),
        ],
        "result": [
            "After the AI conversion, a dashboard is 80\u201390% ready in Power BI. The "
            "developer's time goes into the last part: the data model, the layout, and "
            "calculations such as nested LOD expressions that need a person who knows both "
            "tools.",
            "The reporting logic now sits in Power BI as DAX measures on one data model, "
            "not inside separate workbooks."],
        "takeaways": [
            "AI is strongest on standard calculated fields and the first draft of DAX.",
            "Table calculations and nested LOD expressions still need an expert.",
            "No report is signed off until its numbers match the original dashboard."],
        "faqs": [
            ("Can Tableau dashboards be converted to Power BI automatically?",
             "Partly. In our process, AI conversion gets a dashboard 80\u201390% ready. A Power "
             "BI developer finishes the data model, the layout and the complex calculations, "
             "and then tests the numbers against the original."),
            ("How are Tableau LOD expressions converted to DAX?",
             "Most become DAX measures that use CALCULATE with functions such as ALLEXCEPT or "
             "REMOVEFILTERS to control the level of detail. Nested LOD expressions usually "
             "need to be redesigned by hand."),
            ("What does a Tableau to Power BI migration consultant do?",
             "A consultant reviews your Tableau workbooks, decides what is worth moving, "
             "converts the logic to DAX, rebuilds the data model and reports, and tests the "
             "result. SR-ONE does this remotely for clients in India and abroad."),
        ],
        "cta_h2": "Want to see a Tableau dashboard become a Power BI report?",
        "cta_p": "Ask for a demo and we will walk you through the conversion step by step.",
        "service": "power-bi-data-analytics",
    },
    {
        "slug": "alteryx-to-fabric-pyspark-migration",
        "kw": "Alteryx to Microsoft Fabric Migration",
        "date": "2026-12-28",
        "title": "Alteryx to Microsoft Fabric Migration Consultant | SR-ONE",
        "desc": ("Alteryx to Microsoft Fabric migration case study: workflows converted to "
                 "ready-to-run PySpark with Claude-powered AI, reviewed and reconciled."),
        "h1": "Alteryx to Microsoft Fabric and PySpark, Powered by Claude",
        "intro": (
            "Alteryx workflows often hold years of business rules that nobody has written "
            "down. We used Claude-powered AI to read that logic and rebuild it as PySpark "
            "on Microsoft Fabric, then reconciled the new output against the old."),
        "facts": [("From", "Alteryx"), ("To", "Fabric / PySpark"), ("AI used", "Claude"),
                  ("Checked by", "Data engineer")],
        "overview": (
            "The goal was to move Alteryx workflows to Microsoft Fabric as PySpark code, "
            "keeping every business rule and producing the same output."),
        "solution": (
            "We built a conversion process around Claude. The AI reads the workflow, "
            "explains its rules and drafts the PySpark. A data engineer then reviews the "
            "code, builds it in Fabric and reconciles it against the Alteryx output."),
        "metric": "100%",
        "metric_label": "ready-to-run PySpark code",
        "metric_note": "Measured at handover, after engineer review and reconciliation.",
        "challenge": (
            "An Alteryx workflow is a chain of visual tools, and the business rules sit "
            "inside each tool's settings. To move it, you first have to work out what every "
            "step does and why. Miss one filter or handle one join differently, and the new "
            "pipeline will run without errors while giving a different answer."),
        "steps": [
            ("Read the workflow", "Go through each tool, its settings and its order, and write the business rules down in plain language."),
            ("Convert with AI", "Claude, guided by reusable instructions called Claude Skills, drafts the PySpark for each part of the workflow."),
            ("Build in Fabric", "A data engineer reviews the code and organizes it into Fabric notebooks that can run at scale."),
            ("Reconcile", "Run old and new on the same input, then compare the outputs and trace any difference back to its step."),
        ],
        "map_head": ("In Alteryx", "In PySpark on Fabric"),
        "map": [
            ("Input Data", "Read from a Lakehouse table or file"),
            ("Filter and Formula", "filter() and withColumn()"),
            ("Join (L, J and R outputs)", "Inner join plus left and right anti joins"),
            ("Summarize", "groupBy() with agg()"),
            ("Output Data", "Write to a Delta table"),
        ],
        "result": [
            "The PySpark code is handed over 100% ready to run in Microsoft Fabric. It has "
            "already been reviewed by an engineer and reconciled with the Alteryx output, "
            "so there is no unfinished code left for your team.",
            "The logic that was held in visual workflows is now readable code that can be "
            "reviewed, version controlled and scheduled."],
        "takeaways": [
            "Writing the business rules down first makes the AI conversion far more reliable.",
            "Nulls, data types, duplicates and sort order need an engineer's decision, because Alteryx and Spark can treat them differently.",
            "Code is ready only when its output has been reconciled with the original."],
        "faqs": [
            ("Can Alteryx workflows be converted to PySpark?",
             "Yes. Most common Alteryx tools have a direct PySpark equivalent: Filter becomes "
             "filter(), Formula becomes withColumn(), and Summarize becomes groupBy() with "
             "agg(). Macros and custom tools need to be rebuilt case by case."),
            ("What does 100% ready-to-run code mean?",
             "It describes the code at handover, not the first AI draft. By then a data "
             "engineer has reviewed it, built it in Fabric and reconciled its output with the "
             "original Alteryx workflow."),
            ("What does an Alteryx to Fabric migration consultant do?",
             "A consultant documents the rules inside your Alteryx workflows, converts them to "
             "PySpark, sets them up in Microsoft Fabric and proves the output matches. SR-ONE "
             "does this remotely for clients in India and abroad."),
        ],
        "cta_h2": "Want to see an Alteryx workflow become PySpark?",
        "cta_p": "Ask for a demo and we will walk you through the conversion step by step.",
        "service": "ai-automation-consulting",
    },
]

# ---------------------------------------------------------------------------------------
# TEMPLATE
# ---------------------------------------------------------------------------------------
def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))


def jstr(s):
    """A JSON string body: escape the two characters that can break a JSON-LD block."""
    return s.replace("\\", "\\\\").replace('"', '\\"')


# Service pages that link to the case studies: the ones a migration buyer would land on.
CASE_LINKED = {"power-bi-data-analytics", "ai-automation-consulting",
               "technology-consulting"}


def service_links(current):
    """Cross-links to the other three services. Internal linking is how a new site tells
    Google these four pages belong to one topic, and it is the single cheapest ranking
    signal available to a site with no backlinks yet."""
    out = []
    for s in NAV_ORDER:
        if s == current:
            continue
        p = SLUGS[s]
        out.append('<li><a href="../%s/">%s</a></li>' % (s, esc(p["kw"])))
    return "\n          ".join(out)


def render(p):
    url = "%s/%s/" % (SITE, p["slug"])
    body_sections = []
    for h2, paras in p["sections"]:
        ps = "\n        ".join("<p>%s</p>" % esc(t) for t in paras)
        body_sections.append(
            '      <div class="svc-block">\n        <h2>%s</h2>\n        %s\n      </div>'
            % (esc(h2), ps))
    if p["slug"] in CASE_LINKED:
        body_sections.append(
            '      <div class="svc-block">\n        <h2>Case studies</h2>\n'
            '        <ul class="svc-crosslinks">\n          %s\n        </ul>\n      </div>'
            % "\n          ".join('<li><a href="../%s/">%s</a></li>'
                                  % (c["slug"], esc(c["kw"])) for c in CASES))
    sections_html = "\n".join(body_sections)

    includes_html = "\n        ".join(
        '<div class="why-card"><h3>%s</h3><p>%s</p></div>' % (esc(a), esc(b))
        for a, b in p["includes"])

    faq_html = "\n        ".join(
        '<details class="faq-item"><summary>%s</summary><p>%s</p></details>'
        % (esc(q), esc(a)) for q, a in p["faqs"])

    faq_ld = ",\n      ".join(
        '{"@type":"Question","name":"%s","acceptedAnswer":{"@type":"Answer","text":"%s"}}'
        % (jstr(q), jstr(a)) for q, a in p["faqs"])

    area_ld = ",".join('{"@type":"Country","name":"%s"}' % c for c in COUNTRIES)

    offers_ld = ",".join(
        '{"@type":"Offer","itemOffered":{"@type":"Service","name":"%s","description":"%s"}}'
        % (jstr(a), jstr(b)) for a, b in p["includes"])

    return TEMPLATE % {
        "title": esc(p["title"]),
        "desc": esc(p["desc"]),
        "url": url,
        "slug": p["slug"],
        "kw": esc(p["kw"]),
        "kw_json": jstr(p["kw"]),
        "h1": esc(p["h1"]),
        "eyebrow": esc(p["eyebrow"]),
        "intro": esc(p["intro"]),
        "sections": sections_html,
        "includes": includes_html,
        "faq": faq_html,
        "faq_ld": faq_ld,
        "area_ld": area_ld,
        "offers_ld": offers_ld,
        "desc_json": jstr(p["desc"]),
        "title_json": jstr(p["title"]),
        "other_services": service_links(p["slug"]),
        "countries": esc(COUNTRY_PROSE),
        "email": EMAIL,
        "phone": PHONE,
        "phone_human": PHONE_HUMAN,
        "site": SITE,
        "today": TODAY,
    }


TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<!-- GENERATED BY build_seo_pages.py -- DO NOT EDIT THIS FILE BY HAND.
     Edit the PAGES data in build_seo_pages.py and re-run it, or the next run
     will silently discard whatever you changed here. -->

<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="%(url)s">

<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:type" content="website">
<meta property="og:url" content="%(url)s">
<meta property="og:site_name" content="SR-ONE Consultancy">
<meta property="og:image" content="%(site)s/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(title)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="%(site)s/og-image.png">

<meta name="theme-color" content="#0B1B2B">
<link rel="icon" type="image/svg+xml" href="../srone-icon.svg">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../style.css?v=6">

<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
  {"@type":"BreadcrumbList","itemListElement":[
    {"@type":"ListItem","position":1,"name":"Home","item":"%(site)s/"},
    {"@type":"ListItem","position":2,"name":"%(kw_json)s","item":"%(url)s"}]},
  {"@type":"Service",
   "name":"%(kw_json)s",
   "serviceType":"%(kw_json)s",
   "description":"%(desc_json)s",
   "url":"%(url)s",
   "provider":{"@type":"ProfessionalService","name":"SR-ONE Consultancy","url":"%(site)s/","email":"%(email)s","telephone":"%(phone)s"},
   "areaServed":[%(area_ld)s],
   "hasOfferCatalog":{"@type":"OfferCatalog","name":"%(kw_json)s","itemListElement":[%(offers_ld)s]}},
  {"@type":"FAQPage","mainEntity":[
      %(faq_ld)s]}
]}
</script>
</head>
<body>

<div class="nav-backdrop" id="navBackdrop"></div>
<header class="navbar" id="navbar">
  <div class="container">
    <a href="../" class="nav-logo" aria-label="SR-ONE Consultancy home">
      <img class="logo-dark" src="../srone-logo-dark.svg" alt="SR-ONE Consultancy logo">
      <img class="logo-light" src="../srone-logo.svg" alt="SR-ONE Consultancy logo">
    </a>
    <nav class="nav-links" id="navLinks">
      <!-- Short labels on purpose: six full service names wrap the bar on a laptop.
           The keyword-rich anchor text Google reads lives in the footer and in the
           cross-links at the foot of every page, where there is room for it. -->
      <!-- Home is the logo; Technology is in the footer and cross-links. Both left the
           bar on 11 December to make room for Power BI and AI without wrapping. -->
      <a href="../power-bi-data-analytics/">Power BI</a>
      <a href="../ai-automation-consulting/">AI</a>
      <a href="../digital-marketing/">Marketing</a>
      <a href="../it-staffing/">Staffing</a>
      <a href="../hotel-revenue-management/">Hotels</a>
      <a href="../#contact">Contact</a>
    </nav>
    <div class="nav-actions" id="navActions">
      <a href="../#contact" class="btn btn-outline">Let's Talk</a>
    </div>
    <button class="nav-toggle" id="navToggle" aria-label="Toggle menu" aria-expanded="false">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>

<section class="svc-hero">
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="../">Home</a> <span aria-hidden="true">/</span> <span>%(kw)s</span>
    </nav>
    <span class="pill">%(eyebrow)s</span>
    <h1>%(h1)s</h1>
    <p class="svc-lead">%(intro)s</p>
    <div class="hero-actions">
      <a href="../#contact" class="btn btn-primary">Talk to SR-ONE</a>
      <a href="#included" class="btn btn-outline">What's Included</a>
    </div>
  </div>
  <div class="hero-divider" aria-hidden="true">
    <svg viewBox="0 0 1440 64" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
      <polygon points="0,64 1440,64 1440,0 0,64" fill="#F7F6F3"></polygon>
    </svg>
  </div>
</section>

<section>
  <div class="container svc-body">
%(sections)s
  </div>
</section>

<section class="section-alt" id="included">
  <div class="container">
    <div class="section-head">
      <span class="section-eyebrow">Scope</span>
      <h2>What a %(kw)s engagement covers</h2>
      <p>Not every engagement uses all of this. The scope is agreed before any work starts.</p>
    </div>
    <div class="why-grid">
        %(includes)s
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head">
      <span class="section-eyebrow">Coverage</span>
      <h2>Where we work</h2>
      <p>SR-ONE is based in India and delivers %(kw)s engagements for clients in %(countries)s. Work runs remotely, with hours aligned to your timezone.</p>
    </div>
  </div>
</section>

<section class="section-alt">
  <div class="container svc-body">
    <div class="section-head">
      <span class="section-eyebrow">FAQ</span>
      <h2>Common questions</h2>
    </div>
    <div class="faq-list">
        %(faq)s
    </div>
  </div>
</section>

<section>
  <div class="container">
    <div class="section-head">
      <span class="section-eyebrow">More from SR-ONE</span>
      <h2>Other services</h2>
    </div>
    <ul class="svc-crosslinks">
          %(other_services)s
    </ul>
  </div>
</section>

<section class="svc-cta">
  <div class="container">
    <h2>Tell us what you are trying to build</h2>
    <p>A short conversation is usually enough to tell whether SR-ONE is the right fit. If it is not, we will say so.</p>
    <div class="hero-actions">
      <a href="../#contact" class="btn btn-primary">Start a Conversation</a>
      <a href="mailto:%(email)s" class="btn btn-outline">%(email)s</a>
    </div>
  </div>
</section>

<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <img src="../srone-logo-dark.svg" alt="SR-ONE Consultancy logo">
        <p>Digital. Technology. Talent.</p>
      </div>
      <div class="footer-col">
        <h4>Navigation</h4>
        <ul>
          <li><a href="../">Home</a></li>
          <li><a href="../#approach">Approach</a></li>
          <li><a href="../#about">About</a></li>
          <li><a href="../#contact">Contact</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Services</h4>
        <ul>
          <li><a href="../power-bi-data-analytics/">Power BI &amp; Data Analytics</a></li>
          <li><a href="../ai-automation-consulting/">AI Consulting &amp; Automation</a></li>
          <li><a href="../digital-marketing/">Digital Marketing</a></li>
          <li><a href="../technology-consulting/">Technology Solutions</a></li>
          <li><a href="../it-staffing/">IT Staffing &amp; Recruitment</a></li>
          <li><a href="../hotel-revenue-management/">Hotel Revenue Management</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>Contact</h4>
        <ul>
          <li><a href="mailto:%(email)s">%(email)s</a></li>
          <li><a href="tel:%(phone)s">%(phone_human)s</a></li>
          <li><a href="#" id="footerLinkedIn">LinkedIn</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 SR-ONE Consultancy. All rights reserved.</span>
    </div>
  </div>
</footer>

<script src="../script.js?v=4"></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------------------
# CASE STUDY TEMPLATE. Header and footer are cut from TEMPLATE, so they cannot drift.
# ---------------------------------------------------------------------------------------
_HEAD, _REST = TEMPLATE.split('<script type="application/ld+json">', 1)
_NAV = _REST.split("</script>", 1)[1].split('<section class="svc-hero">', 1)[0]
_FOOT = '<footer class="footer">' + TEMPLATE.split('<footer class="footer">', 1)[1]

CASE_TEMPLATE = _HEAD.replace('content="website"', 'content="article"').replace(
    "Edit the PAGES data", "Edit the CASES data") + """<script type="application/ld+json">
{"@context":"https://schema.org","@graph":[
  {"@type":"BreadcrumbList","itemListElement":[
    {"@type":"ListItem","position":1,"name":"Home","item":"%(site)s/"},
    {"@type":"ListItem","position":2,"name":"%(kw_json)s","item":"%(url)s"}]},
  {"@type":"Article",
   "headline":"%(h1_json)s",
   "description":"%(desc_json)s",
   "url":"%(url)s",
   "image":"%(site)s/og-image.png",
   "datePublished":"%(date)s",
   "author":{"@type":"Organization","name":"SR-ONE Consultancy","url":"%(site)s/"},
   "publisher":{"@type":"Organization","name":"SR-ONE Consultancy","url":"%(site)s/"}},
  {"@type":"FAQPage","mainEntity":[
      %(faq_ld)s]}
]}
</script>""" + _NAV + """<section class="svc-hero">
  <div class="container">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="../">Home</a> <span aria-hidden="true">/</span> <a href="../#proof">Work</a> <span aria-hidden="true">/</span> <span>%(kw)s</span>
    </nav>
    <span class="pill">Case Study</span>
    <h1>%(h1)s</h1>
    <p class="svc-lead">%(intro)s</p>
    <div class="hero-actions">
      <a href="../#contact" class="btn btn-primary cs-demo">Get a Demo</a>
      <a href="#how" class="btn btn-outline">See How It Works</a>
    </div>
  </div>
  <div class="hero-divider" aria-hidden="true">
    <svg viewBox="0 0 1440 64" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">
      <polygon points="0,64 1440,64 1440,0 0,64" fill="#F7F6F3"></polygon>
    </svg>
  </div>
</section>

<section>
  <div class="container svc-body">
    <dl class="cs-facts">
      %(facts)s
    </dl>
    <div class="svc-block">
      <h2>Overview</h2>
      <p>%(overview)s</p>
    </div>
    <div class="svc-block">
      <h2>The challenge</h2>
      <p>%(challenge)s</p>
    </div>
    <div class="svc-block">
      <h2>The solution</h2>
      <p>%(solution)s</p>
    </div>
  </div>
</section>

<section class="section-alt" id="how">
  <div class="container svc-body">
    <div class="svc-block">
      <h2>The process</h2>
      <ol class="cs-steps">
        %(steps)s
      </ol>
    </div>
    <div class="svc-block">
      <h2>What becomes what</h2>
      <table class="cs-map">
        <thead><tr><th scope="col">%(map_a)s</th><th scope="col">%(map_b)s</th></tr></thead>
        <tbody>
        %(map)s
        </tbody>
      </table>
    </div>
  </div>
</section>

<section>
  <div class="container svc-body">
    <div class="svc-block">
      <h2>The results</h2>
      <div class="cs-stat">
        <span class="cs-num">%(metric)s</span>
        <div><strong>%(metric_label)s</strong><span>%(metric_note)s</span></div>
      </div>
      %(result)s
    </div>
    <div class="svc-block">
      <h2>Key takeaways</h2>
      <ul class="cs-points">
        %(takeaways)s
      </ul>
    </div>
    <div class="svc-block">
      <h2>Common questions</h2>
      <div class="faq-list">
        %(faq)s
      </div>
    </div>
    <ul class="svc-crosslinks">
      %(links)s
    </ul>
  </div>
</section>

<section class="svc-cta" id="demo">
  <div class="container">
    <h2>%(cta_h2)s</h2>
    <p>%(cta_p)s</p>
    <div class="hero-actions">
      <a href="../#contact" class="btn btn-primary cs-demo">Get a Demo</a>
    </div>
  </div>
</section>

""" + _FOOT


def render_case(c):
    links = [(o["slug"], "Case study: " + o["kw"]) for o in CASES if o is not c]
    links.append((c["service"], "Service: " + SLUGS[c["service"]]["kw"]))
    return CASE_TEMPLATE % {
        "title": esc(c["title"]), "desc": esc(c["desc"]), "desc_json": jstr(c["desc"]),
        "url": "%s/%s/" % (SITE, c["slug"]), "site": SITE, "date": c["date"],
        "kw": esc(c["kw"]), "kw_json": jstr(c["kw"]),
        "h1": esc(c["h1"]), "h1_json": jstr(c["h1"]), "intro": esc(c["intro"]),
        "facts": "\n      ".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(a), esc(b))
                                 for a, b in c["facts"]),
        "overview": esc(c["overview"]), "challenge": esc(c["challenge"]),
        "solution": esc(c["solution"]), "metric": esc(c["metric"]),
        "metric_label": esc(c["metric_label"][0].upper() + c["metric_label"][1:]),
        "metric_note": esc(c["metric_note"]),
        "takeaways": "\n        ".join("<li>%s</li>" % esc(t) for t in c["takeaways"]),
        "steps": "\n        ".join("<li><h3>%s</h3><p>%s</p></li>" % (esc(a), esc(b))
                                   for a, b in c["steps"]),
        "map_a": esc(c["map_head"][0]), "map_b": esc(c["map_head"][1]),
        "map": "\n        ".join("<tr><td>%s</td><td>%s</td></tr>" % (esc(a), esc(b))
                                 for a, b in c["map"]),
        "result": "\n      ".join("<p>%s</p>" % esc(t) for t in c["result"]),
        "faq": "\n        ".join(
            '<details class="faq-item"><summary>%s</summary><p>%s</p></details>'
            % (esc(q), esc(a)) for q, a in c["faqs"]),
        "faq_ld": ",\n      ".join(
            '{"@type":"Question","name":"%s","acceptedAnswer":{"@type":"Answer","text":"%s"}}'
            % (jstr(q), jstr(a)) for q, a in c["faqs"]),
        "links": "\n      ".join('<li><a href="../%s/">%s</a></li>' % (s, esc(t))
                                 for s, t in links),
        "cta_h2": esc(c["cta_h2"]), "cta_p": esc(c["cta_p"]),
        "email": EMAIL, "phone": PHONE, "phone_human": PHONE_HUMAN,
    }


# ---------------------------------------------------------------------------------------
def main():
    written = []
    for p in PAGES + CASES:
        d = os.path.join(HERE, p["slug"])
        if not os.path.isdir(d):
            os.makedirs(d)
        path = os.path.join(d, "index.html")
        io.open(path, "w", encoding="utf-8", newline="\n").write(
            render_case(p) if p in CASES else render(p))
        written.append(p["slug"])
        print("   wrote %s/index.html" % p["slug"])

    # ---- sitemap. Every generated page plus the home page, each with a lastmod.
    urls = [(SITE + "/", "1.0", "weekly")]
    urls += [("%s/%s/" % (SITE, s), "0.9", "monthly") for s in NAV_ORDER]
    urls += [("%s/%s/" % (SITE, c["slug"]), "0.8", "monthly") for c in CASES]
    body = "\n".join(
        "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n"
        "    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>"
        % (u, TODAY, cf, pr) for u, pr, cf in urls)
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<!-- GENERATED BY build_seo_pages.py. Re-run it after adding a page. -->\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n'
          % body)
    io.open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8",
            newline="\n").write(sm)
    print("   wrote sitemap.xml  (%d urls)" % len(urls))

    print("\nTOTAL: %d service and case study pages + sitemap" % len(written))


if __name__ == "__main__":
    main()
