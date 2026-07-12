# 🚀 Google Ads Strategy & Research Report
# 📋 Google Ads Strategie & Onderzoeksrapport

**Client / Klant:** Launch Studio — [launchstudio.eu](https://launchstudio.eu/)
**Date / Datum:** 11 July 2026
**Prepared by / Opgesteld door:** Claude Ads AI Audit System

---

## Table of Contents / Inhoudsopgave

1. [Business Analysis / Bedrijfsanalyse](#1-business-analysis--bedrijfsanalyse)
2. [Campaign Architecture / Campagnearchitectuur](#2-campaign-architecture--campagnearchitectuur)
3. [Keyword Strategy / Zoekwoordenstrategie](#3-keyword-strategy--zoekwoordenstrategie)
4. [Ad Copy Templates / Advertentieteksten](#4-ad-copy-templates--advertentieteksten)
5. [Negative Keywords / Uitsluitingszoekwoorden](#5-negative-keywords--uitsluitingszoekwoorden)
6. [Conversion Tracking / Conversiemeting](#6-conversion-tracking--conversiemeting)
7. [Bidding Strategy / Biedstrategie](#7-bidding-strategy--biedstrategie)
8. [Budget Model & ROI Forecast / Budgetmodel & ROI-prognose](#8-budget-model--roi-forecast--budgetmodel--roi-prognose)
9. [Ad Extensions / Advertentie-extensies](#9-ad-extensions--advertentie-extensies)
10. [Landing Page Audit / Landing Page Audit](#10-landing-page-audit--landing-page-audit)
11. [30-Day Launch Plan / 30-Dagen Lanceringsplan](#11-30-day-launch-plan--30-dagen-lanceringsplan)

---

## 1. Business Analysis / Bedrijfsanalyse

### English

| Dimension | Finding |
|-----------|---------|
| **Business Name** | Launch Studio |
| **Domain** | launchstudio.eu (`.eu` TLD — European focus) |
| **Industry** | B2B SaaS / Tech Services |
| **Business Type** | Niche Software Services — "Prototype-to-Production" for AI-native founders |
| **Languages** | Dutch (primary, `nl-NL`) + English (`en-US`) |
| **Target Customer** | Solo founders, indie hackers, and small startup teams who built prototypes with AI coding tools (Lovable, Bolt.new, Cursor, v0) but need professional help with security, payments (Stripe), authentication, database setup, hosting, and deployment |
| **Key Value Prop** | "You built it with AI. We get it launch-ready." — Keep existing frontend, fix only what's needed for production |
| **Pricing** | Fixed-price projects: €800 – €7,500 (vs. traditional agencies €20K–€500K+) |
| **Packages** | 1️⃣ **Launch Ready** (€800–€3,500) — Security, accounts, API, testing, deploy. 2️⃣ **Launch & Grow** (€2,500–€7,500 + €49/mo) — Plus payments, hosting, monitoring, backups, priority support |
| **Timeline** | 1–3 weeks to launch |
| **Trust Signals** | 20+ AI founders served, 11+ years engineering experience (Vodafone, TNO, CFLW clients), Vietnamese engineering team |
| **Lead Magnet** | Free "Launch Readiness Checklist" (20 checks) |
| **Conversion Goals** | 1. Contact form submission (custom quote) 2. Checklist download 3. Calculator completion |
| **Competitors** | Traditional dev agencies (€20K+), freelance developers, no-code agency studios |

### Nederlands

| Dimensie | Bevinding |
|----------|-----------|
| **Bedrijfsnaam** | Launch Studio |
| **Domein** | launchstudio.eu (`.eu` TLD — Europese focus) |
| **Branche** | B2B SaaS / Tech-dienstverlening |
| **Bedrijfstype** | Niche-softwarediensten — "Van prototype naar productie" voor AI-native oprichters |
| **Talen** | Nederlands (primair, `nl-NL`) + Engels (`en-US`) |
| **Doelklant** | Solo-oprichters, indie hackers en kleine startupteams die prototypes hebben gebouwd met AI-coderingstools (Lovable, Bolt.new, Cursor, v0) maar professionele hulp nodig hebben met beveiliging, betalingen (Stripe), authenticatie, database, hosting en implementatie |
| **Waardepropositie** | "Jij bouwde het met AI. Wij maken het launch-ready." — Bestaande frontend behouden, alleen fixen wat nodig is voor productie |
| **Prijzen** | Vaste-prijsprojecten: €800 – €7.500 (vs. traditionele bureaus €20K–€500K+) |
| **Pakketten** | 1️⃣ **Klaar voor lancering** (€800–€3.500) — Beveiliging, accounts, API, testen, deploy. 2️⃣ **Lancering & Groei** (€2.500–€7.500 + €49/mnd) — Plus betalingen, hosting, monitoring, backups, prioriteitssupport |
| **Tijdlijn** | 1–3 weken naar lancering |
| **Vertrouwenssignalen** | 20+ AI-oprichters bediend, 11+ jaar engineeringervaring (Vodafone, TNO, CFLW), Vietnamees engineeringteam |
| **Lead Magnet** | Gratis "Checklist voor lanceringsgereedheid" (20 controles) |
| **Conversiedoelen** | 1. Contactformulier (offerte op maat) 2. Checklist download 3. Calculator voltooiing |
| **Concurrenten** | Traditionele bureaus (€20K+), freelance ontwikkelaars, no-code bureaus |

---

## 2. Campaign Architecture / Campagnearchitectuur

```mermaid
graph TD
    A["Google Ads Account<br/>Launch Studio"] --> B["Campaign 1<br/>🇳🇱 Search NL/BE<br/>(Dutch)"]
    A --> C["Campaign 2<br/>🇬🇧 Search EU<br/>(English)"]
    A --> D["Campaign 3<br/>🎯 PMax<br/>(Remarketing + Discovery)"]
    
    B --> B1["AG1: AI Tool Fixes<br/>Lovable/Cursor/Bolt"]
    B --> B2["AG2: MVP & Prototype<br/>Van prototype naar productie"]
    B --> B3["AG3: Integration Problems<br/>Stripe/Auth/Database"]
    B --> B4["AG4: Brand<br/>Launch Studio"]
    
    C --> C1["AG1: AI Tool Fixes<br/>Lovable/Cursor/Bolt developer"]
    C --> C2["AG2: MVP Launch<br/>Prototype to production"]
    C --> C3["AG3: Integration Problems<br/>Stripe webhook/Auth setup"]
    C --> C4["AG4: Brand<br/>Launch Studio"]
    
    D --> D1["Asset Group 1:<br/>Site Visitors Remarketing"]
    D --> D2["Asset Group 2:<br/>Custom Audience<br/>(AI tool users)"]
```

### Campaign Details / Campagnedetails

| # | Campaign Name | Language | Geo Targeting | Location Setting | Budget Split |
|---|---------------|----------|---------------|------------------|--------------|
| 1 | `LS_Search_NL-BE_Dutch` | Dutch | Netherlands, Belgium (Flanders) | **Presence only** (not "Presence or interest") | 50% |
| 2 | `LS_Search_EU_English` | English | Netherlands, Germany, UK, Ireland, Denmark, Sweden, Finland | **Presence only** | 35% |
| 3 | `LS_PMax_Remarketing` | Both | Same as campaigns 1+2 combined | N/A (PMax) | 15% |

> [!IMPORTANT]
> **Location targeting must use "Presence: People in your targeted locations"** — NOT the default "Presence or interest". This prevents showing ads to offshore developers in Asia or Eastern Europe who search for European startup clients.
>
> **Locatietargeting moet ingesteld worden op "Aanwezigheid: Mensen in uw getargete locaties"** — NIET de standaard "Aanwezigheid of interesse". Dit voorkomt dat advertenties worden getoond aan offshore-ontwikkelaars die zoeken naar Europese startupklanten.

---

## 3. Keyword Strategy / Zoekwoordenstrategie

### Campaign 1: Dutch Keywords (NL/BE)

#### Ad Group 1: AI Tool Fixes — "Lovable / Cursor / Bolt Oplossingen"

| Match Type | Keyword | Est. CPC | Intent Level |
|------------|---------|----------|--------------|
| Phrase | `"Lovable ontwikkelaar inhuren"` | €3–5 | 🔴 High |
| Phrase | `"Cursor AI developer Nederland"` | €3–5 | 🔴 High |
| Phrase | `"Bolt.new project afronden"` | €2–4 | 🔴 High |
| Phrase | `"Lovable app live zetten"` | €2–4 | 🔴 High |
| Phrase | `"AI prototype productieklaar"` | €3–5 | 🔴 High |
| Phrase | `"v0 dev app deployen"` | €2–3 | 🟡 Medium |
| Phrase | `"AI-gegenereerde code fixen"` | €2–4 | 🟡 Medium |
| Exact | `[lovable developer]` | €4–6 | 🔴 High |
| Exact | `[cursor ai bureau]` | €3–5 | 🔴 High |

#### Ad Group 2: MVP & Prototype — "Van Prototype naar Productie"

| Match Type | Keyword | Est. CPC | Intent Level |
|------------|---------|----------|--------------|
| Phrase | `"MVP laten bouwen"` | €4–7 | 🔴 High |
| Phrase | `"prototype productieklaar maken"` | €3–5 | 🔴 High |
| Phrase | `"app laten ontwikkelen vaste prijs"` | €5–8 | 🔴 High |
| Phrase | `"SaaS MVP bouwen"` | €4–7 | 🔴 High |
| Phrase | `"webapp laten bouwen goedkoop"` | €3–5 | 🟡 Medium |
| Phrase | `"startup app bouwen Nederland"` | €4–6 | 🟡 Medium |
| Phrase | `"webshop laten maken vaste prijs"` | €3–6 | 🟡 Medium |
| Exact | `[MVP ontwikkelaar]` | €5–8 | 🔴 High |
| Exact | `[vaste prijs app bouwen]` | €4–7 | 🔴 High |

#### Ad Group 3: Integration Problems — "Stripe / Auth / Database Problemen"

| Match Type | Keyword | Est. CPC | Intent Level |
|------------|---------|----------|--------------|
| Phrase | `"Stripe integratie hulp"` | €2–4 | 🔴 High |
| Phrase | `"Stripe webhook probleem"` | €1–3 | 🟡 Medium |
| Phrase | `"authenticatie instellen web app"` | €2–4 | 🟡 Medium |
| Phrase | `"Supabase database koppelen"` | €1–3 | 🟡 Medium |
| Phrase | `"app hosten en beveiligen"` | €2–4 | 🟡 Medium |
| Phrase | `"Vercel deployment hulp"` | €1–3 | 🟡 Medium |

#### Ad Group 4: Brand — "Launch Studio"

| Match Type | Keyword | Est. CPC | Intent Level |
|------------|---------|----------|--------------|
| Exact | `[launch studio]` | €0.50–1 | 🔴 High |
| Exact | `[launchstudio.eu]` | €0.50–1 | 🔴 High |
| Phrase | `"launch studio review"` | €0.50–1 | 🟡 Medium |

---

### Campaign 2: English Keywords (EU-Wide)

#### Ad Group 1: AI Tool Fixes

| Match Type | Keyword | Est. CPC | Intent Level |
|------------|---------|----------|--------------|
| Phrase | `"hire Lovable developer"` | €4–7 | 🔴 High |
| Phrase | `"Cursor AI dev for hire"` | €4–6 | 🔴 High |
| Phrase | `"Bolt.new prototype to production"` | €3–5 | 🔴 High |
| Phrase | `"deploy Lovable app"` | €3–5 | 🔴 High |
| Phrase | `"fix AI generated code"` | €2–4 | 🟡 Medium |
| Phrase | `"make AI prototype production ready"` | €3–5 | 🔴 High |
| Phrase | `"v0 dev app launch"` | €2–4 | 🟡 Medium |
| Exact | `[lovable developer for hire]` | €5–8 | 🔴 High |
| Exact | `[cursor ai agency]` | €4–6 | 🔴 High |

#### Ad Group 2: MVP Launch

| Match Type | Keyword | Est. CPC | Intent Level |
|------------|---------|----------|--------------|
| Phrase | `"hire MVP developer Europe"` | €5–9 | 🔴 High |
| Phrase | `"fixed price MVP development"` | €5–8 | 🔴 High |
| Phrase | `"prototype to production service"` | €4–7 | 🔴 High |
| Phrase | `"launch startup app fast"` | €3–5 | 🟡 Medium |
| Phrase | `"affordable MVP developer"` | €4–7 | 🟡 Medium |
| Phrase | `"build SaaS MVP"` | €5–8 | 🟡 Medium |
| Exact | `[MVP development fixed price]` | €5–9 | 🔴 High |

#### Ad Group 3: Integration Problems

| Match Type | Keyword | Est. CPC | Intent Level |
|------------|---------|----------|--------------|
| Phrase | `"Stripe integration developer"` | €3–5 | 🔴 High |
| Phrase | `"Stripe webhook not working production"` | €1–3 | 🟡 Medium |
| Phrase | `"Supabase auth setup service"` | €2–4 | 🟡 Medium |
| Phrase | `"deploy web app with payments"` | €3–5 | 🟡 Medium |
| Phrase | `"web app security audit startup"` | €3–5 | 🟡 Medium |

---

## 4. Ad Copy Templates / Advertentieteksten

### Dutch RSA (Responsive Search Ad) — Campaign 1

> [!TIP]
> Google RSA vereist **minimaal 8 unieke koppen en 3 beschrijvingen** voor maximale Ad Strength. Hieronder bieden we 12 koppen en 4 beschrijvingen aan.

| # | Headline (max 30 chars) | Pinning |
|---|-------------------------|---------|
| H1 | `Jij bouwde het met AI` | Pin 1 (optioneel) |
| H2 | `Wij maken het Launch-Ready` | Pin 2 (optioneel) |
| H3 | `Van Prototype → Productie` | — |
| H4 | `Live Binnen 1-3 Weken` | — |
| H5 | `Vaste Prijs vanaf €800` | — |
| H6 | `Geen €50K Herbouwkosten` | — |
| H7 | `Fix Lovable & Cursor Code` | — |
| H8 | `Stripe, Auth & DB Geregeld` | — |
| H9 | `Gratis Offerte in 1 Werkdag` | — |
| H10 | `20+ AI-Oprichters Geholpen` | — |
| H11 | `100% Eigendom van Code` | — |
| H12 | `11 Jaar Engineering Ervaring` | — |

| # | Description (max 90 chars) |
|---|---------------------------|
| D1 | `Je Lovable of Cursor prototype klaar maar niet launch-ready? Wij fixen db, auth & hosting.` |
| D2 | `Vaste prijs, geen verrassingen. 1-3 weken live. Alle code blijft van jou. Vraag offerte aan.` |
| D3 | `Een bureau vroeg €50K+ om alles te herbouwen. Wij behouden je frontend. Alleen fixen wat nodig is.` |
| D4 | `Beveiliging, Stripe webhooks, database en hosting geregeld. Gratis adviesgesprek van 15 minuten.` |

---

### English RSA — Campaign 2

| # | Headline (max 30 chars) | Pinning |
|---|-------------------------|---------|
| H1 | `Built with AI? We Launch It` | Pin 1 (optioneel) |
| H2 | `Prototype → Production Fast` | Pin 2 (optioneel) |
| H3 | `Fixed Price from €800` | — |
| H4 | `Live in 1-3 Weeks` | — |
| H5 | `Skip the €50K Agency Quote` | — |
| H6 | `Fix Lovable & Cursor Code` | — |
| H7 | `Stripe, Auth & DB Handled` | — |
| H8 | `Free Quote Within 1 Day` | — |
| H9 | `20+ AI Founders Launched` | — |
| H10 | `You Keep 100% of Your Code` | — |
| H11 | `11 Years Engineering Exp.` | — |
| H12 | `No Rebuild — Just Launch` | — |

| # | Description (max 90 chars) |
|---|---------------------------|
| D1 | `Your Lovable or Cursor prototype looks great but isn't production-ready? We fix the backend.` |
| D2 | `Fixed price, no surprises. Live in 1-3 weeks. All code stays yours. Request a free quote today.` |
| D3 | `An agency wanted €50K+ to rebuild everything. We keep your frontend. Fix only what's needed.` |
| D4 | `Security, Stripe webhooks, database & hosting done right. Free 15-minute consultation included.` |

---

## 5. Negative Keywords / Uitsluitingszoekwoorden

> [!WARNING]
> **This section is CRITICAL.** Without strong negative keyword lists, B2B SaaS search campaigns can waste 20-40% of budget on irrelevant clicks. Create **Shared Negative Lists** at the account level.
>
> **Dit gedeelte is CRUCIAAL.** Zonder sterke uitsluitingslijsten kunnen B2B SaaS-campagnes 20-40% van het budget verspillen aan irrelevante klikken. Maak **Gedeelde uitsluitingslijsten** aan op accountniveau.

### List 1: Informational / Informatief
```
-gratis        -free          -tutorial      -handleiding
-cursus        -course        -how to        -hoe gebruik je
-what is       -wat is        -leren         -learn
-youtube       -video         -blog          -uitleg
```

### List 2: Job Seekers / Werkzoekenden
```
-vacature      -job           -vacancy       -baan
-salary        -salaris       -hiring        -carrière
-stage         -internship    -werkervaring
```

### List 3: Enterprise & Irrelevant / Enterprise & Irrelevant
```
-enterprise    -SAP           -Oracle        -Salesforce
-WordPress theme              -Wix           -Squarespace
-template      -sjabloon      -open source
-React Native tutorial        -Flutter course
```

### List 4: Tool Downloads / Tool Downloads
```
-download      -installeren   -install
-Cursor AI downloaden         -Lovable gratis
-Bolt.new gratis              -crack          -torrent
```

### List 5: DIY & Competitor Products / DIY & Concurrentproducten
```
-zelf bouwen   -build yourself   -DIY
-no-code       -Bubble.io        -Webflow
-Flutterflow   -Adalo            -Glide
```

---

## 6. Conversion Tracking / Conversiemeting

### Implementation Plan / Implementatieplan

```mermaid
graph LR
    A["Google Tag<br/>(gtag.js or GTM)"] --> B["Primary:<br/>Contact Form Submit"]
    A --> C["Secondary:<br/>Checklist Download"]
    A --> D["Secondary:<br/>Calculator Quote Click"]
    B --> E["Enhanced Conversions<br/>(hashed email)"]
    E --> F["Smart Bidding<br/>Optimization"]
```

| # | Conversion Action | Type | Value | Counting | Priority |
|---|-------------------|------|-------|----------|----------|
| 1 | **Contact Form Submission** | Primary | €200 (estimated lead value) | One per click | 🔴 Critical |
| 2 | **Checklist Download** | Secondary | €15 | One per click | 🟡 Medium |
| 3 | **Calculator → Get Quote Click** | Secondary | €30 | One per click | 🟡 Medium |
| 4 | **Email Button Click** | Secondary | €50 | One per click | 🟡 Medium |

### Technical Setup / Technische Setup

#### English
1. **Google Tag (gtag.js)**: Already detected (`googletagmanager.com` DNS prefetch present in source). Verify it fires on ALL pages including `/en/` pages.
2. **Enhanced Conversions**: Enable in Google Ads settings → send hashed email from `contact-form-7` submissions. This recovers ~10% of lost conversions and is a **5-minute Quick Win**.
3. **Consent Mode v2**: Since the site targets EU users, implement Advanced Consent Mode v2. Required for EEA/UK since July 2025. Recovers 15-25% of lost signal data.
4. **GA4 Linking**: Link GA4 property to Google Ads for cross-channel attribution.
5. **Attribution Model**: Use **Data-Driven Attribution (DDA)** — the mandatory default since September 2025.

#### Nederlands
1. **Google Tag (gtag.js)**: Al gedetecteerd (`googletagmanager.com` DNS prefetch in de broncode). Controleer dat deze werkt op ALLE pagina's inclusief `/en/` pagina's.
2. **Chuyển đổi nâng cao (Enhanced Conversions)**: Activeer in Google Ads-instellingen → stuur gehashte e-mail van `contact-form-7` inzendingen. Dit herstelt ~10% van verloren conversies en is een **5-minuten Quick Win**.
3. **Consent Mode v2**: Aangezien de site gericht is op EU-gebruikers, implementeer Advanced Consent Mode v2. Verplicht voor EER/VK sinds juli 2025. Herstelt 15-25% van verloren signaaldata.
4. **GA4 Koppeling**: Koppel GA4-eigendom aan Google Ads voor cross-channel attributie.
5. **Attributiemodel**: Gebruik **Data-driven Attribution (DDA)** — de verplichte standaard sinds september 2025.

---

## 7. Bidding Strategy / Biedstrategie

### Decision Tree / Beslisboom

```
MONTH 1 (Cold start — < 15 conversions):
  → Maximize Clicks
  → Set Max CPC cap = €8 (for NL/BE), €10 (for EU-EN)
  → Goal: Collect data, validate keywords, get 15+ conversions

MONTH 2 (15-29 conversions achieved):
  → Switch to Maximize Conversions (no cap)
  → Learning period: 7-14 days
  → Do NOT edit campaigns during learning phase

MONTH 3+ (30+ conversions, stable CPA):
  → Switch to Target CPA
  → Set tCPA = 1.1x-1.2x of actual historical CPA
  → Adjust max 10% every 14 days
  → Never lower tCPA by more than 15% at once

BRAND CAMPAIGN (at all times):
  → Target Impression Share
  → Target: 95-100% on brand keywords
  → Very low budget (€2-5/day)
```

> [!CAUTION]
> **NEVER use Broad Match without Smart Bidding.** In the early months with Maximize Clicks or Manual CPC, stick to Phrase Match and Exact Match only. Broad Match should only be introduced once the account has 30+ conversions/month AND Smart Bidding (tCPA/tROAS) is active.
>
> **NOOIT Breed zoeken (Broad Match) gebruiken zonder Smart Bidding.** In de eerste maanden met Klikken maximaliseren of Handmatige CPC, gebruik alleen Woordgroep (Phrase) en Exact zoeken. Breed zoeken mag alleen worden geïntroduceerd als het account 30+ conversies/maand heeft EN Smart Bidding (tCPA/tROAS) actief is.

---

## 8. Budget Model & ROI Forecast / Budgetmodel & ROI-prognose

### Industry Benchmarks Used / Gebruikte Branchebenchmarks

| Metric | B2B SaaS Benchmark (2026) | Our Estimate for Launch Studio |
|--------|---------------------------|-------------------------------|
| CPC (Search) | €4.50 – €8.00 | €3.50 – €6.00 (niche = lower competition) |
| CTR (Search) | 4.28% | 5.0 – 7.0% (specific pain-point ads) |
| CVR (Landing Page) | 1.65% | 3.0 – 5.0% (strong value prop + calculator) |
| CPL (Cost Per Lead) | €100 – €200 | €70 – €140 |
| Minimum Monthly Budget | €1,000+ | €1,500 recommended |

### Budget Scenarios / Budgetscenario's

#### Scenario A: Conservative Start / Conservatieve Start — €1,500/month

| Item | Value |
|------|-------|
| Monthly Budget | €1,500 |
| Est. CPC | €4.50 |
| Est. Clicks/month | ~333 |
| Est. CTR | 5.5% |
| Est. CVR (form submit) | 3.5% |
| **Est. Leads/month** | **~12** |
| Est. CPL | **~€125** |
| If 25% close rate → projects/month | ~3 |
| Revenue at avg €2,500/project | **€7,500** |
| **ROAS** | **5.0x** |

#### Scenario B: Aggressive Growth / Agressieve Groei — €3,000/month

| Item | Value |
|------|-------|
| Monthly Budget | €3,000 |
| Est. CPC | €4.00 (more data → better optimization) |
| Est. Clicks/month | ~750 |
| Est. CTR | 6.0% |
| Est. CVR (form submit) | 4.0% |
| **Est. Leads/month** | **~30** |
| Est. CPL | **~€100** |
| If 25% close rate → projects/month | ~7-8 |
| Revenue at avg €2,500/project | **€18,750** |
| **ROAS** | **6.25x** |

> [!NOTE]
> These projections are estimates based on B2B SaaS benchmarks (WordStream/LocaliQ 2025, 16K campaigns). Actual performance depends on ad quality, landing page optimization, and market competition. Launch Studio's strong value proposition (fixed price, 1-3 weeks, keep your code) should drive above-average CTR and CVR.
>
> Deze prognoses zijn schattingen op basis van B2B SaaS-benchmarks (WordStream/LocaliQ 2025, 16K campagnes). Werkelijke prestaties hangen af van advertentiekwaliteit, landing page-optimalisatie en marktconcurrentie.

---

## 9. Ad Extensions / Advertentie-extensies

### Sitelinks (minimum 4 required / minimaal 4 vereist)

| # | Dutch Sitelink | Dutch URL | English Sitelink | English URL |
|---|----------------|-----------|------------------|-------------|
| 1 | Bekijk Pakketten | `/` → #packages | View Packages | `/en/` → #packages |
| 2 | Bereken Je Prijs | `/` → #calculator | Calculate Your Price | `/en/` → #calculator |
| 3 | Gratis Offerte Aanvragen | `/` → #contact | Get a Free Quote | `/en/` → #contact |
| 4 | Download Checklist | `/` → checklist popup | Download Checklist | `/en/` → checklist popup |

### Callout Extensions / Chú thích-extensies (minimum 4)

| Dutch | English |
|-------|---------|
| ✅ Vaste Prijs – Geen Verrassingen | ✅ Fixed Price – No Surprises |
| ✅ 1-3 Weken naar Lancering | ✅ 1-3 Weeks to Launch |
| ✅ 100% Eigendom van Code | ✅ 100% Code Ownership |
| ✅ 11+ Jaar Engineering Ervaring | ✅ 11+ Years Engineering Experience |
| ✅ Gratis 15-Minuten Adviesgesprek | ✅ Free 15-Minute Consultation |

### Structured Snippets / Gestructureerde Fragmenten

| Header | Dutch Values | English Values |
|--------|-------------|----------------|
| Services / Diensten | Beveiliging, Stripe Betalingen, Authenticatie, Database, Hosting, API-koppelingen | Security, Stripe Payments, Authentication, Database, Hosting, API Integrations |
| Types / Typen | Website, Webshop, SaaS Platform, Mobiele App, Dashboard, Tool | Website, Webshop, SaaS Platform, Mobile App, Dashboard, Tool |

### Price Extension / Prijsextensie

| Dutch | Price | English | Price |
|-------|-------|---------|-------|
| Klaar voor Lancering | Vanaf €800 | Launch Ready | From €800 |
| Lancering & Groei | Vanaf €2.500 | Launch & Grow | From €2,500 |
| Hosting & Beheer | €49/mnd | Hosting & Management | €49/mo |

---

## 10. Landing Page Audit / Landing Page Audit

### Strengths / Sterke punten ✅

| # | Finding / Bevinding |
|---|---------------------|
| 1 | **Bilingual hreflang tags correct** — `nl` → `/`, `en` → `/en/`. Google can serve the right language ad to the right page. |
| 2 | **Strong H1** — "You built it with AI. We get it launch-ready." Immediately communicates value. |
| 3 | **Interactive calculator** — Engages visitors, provides personalized pricing. |
| 4 | **Social proof** — Testimonials with specific results (MVP in 10 days, specific pain points). |
| 5 | **Competitive comparison** — Side-by-side vs. traditional agency (€20K-500K+) and freelancers. |
| 6 | **Schema markup (Yoast)** — WebSite + BreadcrumbList schema present. |
| 7 | **Lead magnet** — "Launch Readiness Checklist" drives email captures for remarketing. |
| 8 | **Contact-Form-7** — Built-in form solution, easy to track. |

### Issues to Fix / Te verbeteren ⚠️

| # | Issue | Impact | Fix |
|---|-------|--------|-----|
| 1 | **Meta description is generic** — "LaunchStudio helps AI-native founders..." Same on both languages, not keyword-optimized for ads | 🟡 Medium | Write unique, keyword-rich meta descriptions per language with CTA |
| 2 | **No phone number / click-to-call** visible | 🟡 Medium | Add phone number for call extensions in Google Ads |
| 3 | **Missing FAQ schema** | 🟡 Medium | Add FAQ structured data for the existing FAQ section → rich snippets in search |
| 4 | **OG URL mismatch** — Homepage og:url points to a blog post URL instead of `/` | 🟡 Medium | Fix og:url to canonical homepage URL |
| 5 | **No dedicated landing page for ads** | 🟡 Medium | Consider creating `/ads/` or `/offerte/` page stripped of blog content, focused solely on conversion |

---

## 11. 30-Day Launch Plan / 30-Dagen Lanceringsplan

### Week 1: Foundation / Fundering 🔧

| Day | Task (EN) | Taak (NL) |
|-----|-----------|-----------|
| 1-2 | Set up Google Ads account, link GA4, install conversion tracking (gtag.js + Enhanced Conversions) | Google Ads-account instellen, GA4 koppelen, conversiemeting installeren (gtag.js + Enhanced Conversions) |
| 2-3 | Implement Consent Mode v2 (required for EU) | Consent Mode v2 implementeren (verplicht voor EU) |
| 3-4 | Create Shared Negative Keyword Lists (all 5 lists from Section 5) | Gedeelde Uitsluitingslijsten aanmaken (alle 5 lijsten uit Sectie 5) |
| 4-5 | Build Campaign 1 (NL/BE Dutch) — all 4 ad groups, keywords, RSA ads | Campagne 1 bouwen (NL/BE Nederlands) — alle 4 advertentiegroepen, zoekwoorden, RSA-advertenties |

### Week 2: Launch / Lancering 🚀

| Day | Task (EN) | Taak (NL) |
|-----|-----------|-----------|
| 6-7 | Build Campaign 2 (EU English) — all 4 ad groups | Campagne 2 bouwen (EU Engels) — alle 4 advertentiegroepen |
| 7-8 | Set up all ad extensions (sitelinks, callouts, structured snippets, price) | Alle advertentie-extensies instellen (sitelinks, bijschriften, fragmenten, prijzen) |
| 8-9 | Build Campaign 3 (PMax) — upload image assets, video if available, configure audience signals | Campagne 3 bouwen (PMax) — afbeeldingen uploaden, video indien beschikbaar, doelgroepsignalen configureren |
| 9-10 | **LAUNCH all campaigns** — Set bidding to Maximize Clicks with CPC caps | **ALLE campagnes LANCEREN** — Biedstrategie instellen op Klikken maximaliseren met CPC-limieten |

### Week 3: Optimize / Optimaliseren 📊

| Day | Task (EN) | Taak (NL) |
|-----|-----------|-----------|
| 11-14 | Review Search Terms Report daily — add new negatives | Zoektermrapport dagelijks controleren — nieuwe uitsluitingen toevoegen |
| 14 | Pause zero-click keywords (>100 impressions, 0 clicks) | Zoekwoorden zonder klikken pauzeren (>100 vertoningen, 0 klikken) |
| 15-17 | Analyze ad copy performance — pause worst-performing headlines | Advertentieteksten analyseren — slechtst presterende koppen pauzeren |
| 17-21 | Adjust CPC caps based on performance data | CPC-limieten aanpassen op basis van prestatiedata |

### Week 4: Scale / Opschalen 📈

| Day | Task (EN) | Taak (NL) |
|-----|-----------|-----------|
| 22-25 | If 15+ conversions achieved → switch to Maximize Conversions | Als 15+ conversies behaald → overstappen op Conversies maximaliseren |
| 25-28 | Add high-performing keywords from Search Terms Report | Goed presterende zoekwoorden toevoegen vanuit Zoektermrapport |
| 28-30 | Generate Month 1 Performance Report — compare to benchmark targets | Maand 1 Prestatierapport genereren — vergelijken met benchmarkdoelen |

---

## Quick Reference: Key Settings Checklist / Snelle Referentie: Checklist Instellingen

| Setting | ✅ Correct | ❌ Wrong |
|---------|-----------|---------|
| Location targeting | Presence only | Presence or interest |
| Networks | Search only (Display OFF) | Display ON for Search |
| Broad Match | Only with Smart Bidding (month 3+) | Broad Match + Manual CPC |
| Attribution model | Data-Driven (DDA) | Last Click / Rule-based |
| Enhanced Conversions | Enabled + verified | Disabled |
| Consent Mode | v2 Advanced | Not implemented |
| Primary conversions | Contact form only | Calculator clicks as primary |
| Ad rotation | Optimize (default) | Rotate indefinitely |
| Language targeting (C1) | Dutch | All languages |
| Language targeting (C2) | English | All languages |

---

> [!IMPORTANT]
> **Next Steps / Volgende stappen:**
> 1. Confirm monthly budget (€1,500 or €3,000 scenario?)
> 2. Verify Google Tag Manager / gtag.js is correctly installed
> 3. Set up Enhanced Conversions on the contact form
> 4. Create the campaigns following this blueprint
>
> This report is ready to be handed to any Google Ads specialist or implemented directly in the Google Ads interface.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Built by agricidaniel — Join the AI Marketing Hub community
🆓 Free  → https://www.skool.com/ai-marketing-hub
⚡ Pro   → https://www.skool.com/ai-marketing-hub-pro
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
