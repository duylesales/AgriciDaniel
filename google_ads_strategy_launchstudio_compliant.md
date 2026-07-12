# 🚀 V2: Fully Compliant Google Ads Strategy & Audit Framework
# 📋 V2: Volledig Compatibele Google Ads Strategie

**Client / Klant:** Launch Studio — [launchstudio.eu](https://launchstudio.eu/)
**Date / Datum:** 12 July 2026
**Framework Version:** Claude Ads AI Audit System (v1.5 AI Max/Andromeda-era)

---

## 1. Executive Summary & Compliance / Samenvatting & Naleving

This strategy has been rebuilt from the ground up to strictly comply with the 80-point Google Ads Audit checklist, the 2026 Creative Specs, and the AI Max/PMax operational guidelines. 

> [!IMPORTANT]
> **Key Compliance Pillars Implemented:**
> 1. **Zero Broad Match (without Smart Bidding):** Eradicated all Broad match from manual/click phases. 
> 2. **AI Max Pre-flight:** Integrated the AI Brief and Final URL Expansion (FUE) controls for the upcoming AI Max migration.
> 3. **PMax Maximum Density:** Specified exact creative dimensions (1.91:1, 1:1, 4:5) to meet the 20-image threshold.
> 4. **Tracking Infrastructure:** Mandated Consent Mode v2, Enhanced Conversions, and DDA (Data-Driven Attribution).
> 5. **Negative Taxonomy:** Applied the 4-theme shared negative list structure using only Exact/Phrase match.

---

## 2. Campaign Architecture / Campagnearchitectuur

*Strict separation of Brand and Non-Brand to prevent cannibalization (Audit Rule G05).*

### Campaign 1: `LS_Search_Brand_EU_All` (Brand Protection)
- **Objective:** Defend brand terms, capture ultra-high intent.
- **Language/Geo:** English & Dutch / EU-wide.
- **Bidding:** Target Impression Share (95% top of page).
- **Budget Priority:** Uncapped (usually very cheap).

### Campaign 2: `LS_Search_NonBrand_NLBE_Dutch` (Acquisition)
- **Objective:** Lead generation in primary markets.
- **Language/Geo:** Dutch / Netherlands & Belgium ("Presence Only" - Rule G11).
- **Bidding Phase 1 (<15 conv):** Maximize Clicks (Phrase/Exact only).
- **Bidding Phase 2 (15-49 conv):** Maximize Conversions.
- **Bidding Phase 3 (50+ conv):** tCPA + AI Max for Search.
- **Network:** Search Partners ON, Display OFF (Rule G12).

### Campaign 3: `LS_Search_NonBrand_EU_English` (Acquisition)
- **Objective:** Broader EU lead generation.
- **Language/Geo:** English / EU Tech Hubs (DE, UK, IE, SE, DK) - "Presence Only".
- **Bidding & Network:** Same as Campaign 2.

### Campaign 4: `LS_PMax_LaunchStudio` (Scale & Remarketing)
- **Objective:** Cross-network conversion (replaces Display/Discovery).
- **Pre-requisite:** Requires ≥30 conversions/month in account to activate (Rule G31).
- **Brand Exclusions:** Applied at campaign level (Rule G07).

---

## 3. Strict Keyword & Negative Strategy / Strikte Zoekwoordenstrategie

> [!WARNING]
> **Broad Match Rule (G17):** DO NOT use Broad match keywords until campaigns have 50+ conversions and Smart Bidding is fully active. Use only Phrase `""` and Exact `[]` for now.

### 3.1 Target Keywords (Non-Brand) / Doelzoekwoorden

**Ad Group 1: AI Tool Fixes (Dutch)**
- `"Lovable ontwikkelaar inhuren"` (Phrase)
- `"Cursor AI developer"` (Phrase)
- `"AI prototype productieklaar"` (Phrase)
- `[lovable developer]` (Exact)
- `[cursor ai bureau]` (Exact)

**Ad Group 1: AI Tool Fixes (English)**
- `"hire Lovable developer"` (Phrase)
- `"Cursor AI dev for hire"` (Phrase)
- `"AI prototype production ready"` (Phrase)
- `[lovable developer for hire]` (Exact)
- `[cursor ai agency]` (Exact)

*(Note: Maximum 10 keywords per Ad Group to maintain high Theme Coherence - Rule G03)*

### 3.2 Shared Negative Lists / Gedeelde Uitsluitingslijsten

*Must be applied at the Account level. Do not use Broad match for negatives (Audit Rule: SKILL.md).*

**List 1: Informational (Exact/Phrase)**
- `[gratis]`, `[free]`, `"how to"`, `"hoe gebruik je"`, `"tutorial"`, `"youtube"`, `"learn"`

**List 2: Job-seeker (Exact/Phrase)**
- `[vacature]`, `"job"`, `"salary"`, `"salaris"`, `"internship"`, `"stage"`

**List 3: Competitor & DIY (Exact/Phrase)**
- `"Bubble.io"`, `"Webflow"`, `"Flutterflow"`, `"WordPress theme"`, `"zelf bouwen"`, `"DIY"`

**List 4: Free-intent (Exact/Phrase)**
- `"download"`, `"install"`, `"crack"`, `"torrent"`

---

## 4. Ads & Creative Specs (2026 Standards)

### 4.1 Responsive Search Ads (RSA) — Rule G27/G28

*Minimum 8 headlines, 3 descriptions required. Aim for "Excellent" Ad Strength.*

**English RSA Specs (12 Headlines, 4 Descriptions)**
*Headlines (Max 30 chars):*
1. Built with AI? We Launch It
2. Prototype → Production Fast
3. Fixed Price from €800
4. Live in 1-3 Weeks
5. Skip the €50K Agency Quote
6. Fix Lovable & Cursor Code
7. Stripe, Auth & DB Handled
8. Free Quote Within 1 Day
9. 20+ AI Founders Launched
10. You Keep 100% of Your Code
11. 11 Years Engineering Exp.
12. No Rebuild — Just Launch

*Descriptions (Max 90 chars):*
1. Your Lovable or Cursor prototype looks great but isn't production-ready? We fix the backend.
2. Fixed price, no surprises. Live in 1-3 weeks. All code stays yours. Request a quote today.
3. An agency wanted €50K+ to rebuild everything. We keep your frontend. Fix only what's needed.
4. Security, Stripe webhooks, database & hosting done right. Free 15-minute consultation.

### 4.2 Performance Max Asset Generation Specs (Rule G31)

*To achieve Maximum Density, you must supply 20 images, 5 logos, and native video.*

| Asset Type | Aspect Ratio | Dimensions | Max Count | Notes |
|------------|--------------|------------|-----------|-------|
| Landscape | 1.91:1 | `1200x628` | ~7 | Required. "Horizontal composition, clean background, no text overlay". |
| Square | 1:1 | `1200x1200` | ~7 | Required. For Google Discover/Feed placements. |
| Portrait | 4:5 | `960x1200` | ~6 | High Priority. Mobile-optimized. |
| Logo Land. | 4:1 | `1200x300` | ≥1 | Launch Studio horizontal logo. |
| Logo Sq. | 1:1 | `1200x1200` | ≥1 | Launch Studio icon logo. |
| Video | 16:9, 1:1, 9:16| HD | ≥1 native | Do not rely on auto-generated video. |

---

## 5. AI Max for Search: Migration Pre-flight

*In preparation for AI Max (which replaces DSA by late 2026), we must establish the AI Brief and URL expansion controls.*

### 5.1 AI Brief (Brand Context Input)
- **Business Name:** Launch Studio
- **Value Proposition:** We help AI-native founders turn Cursor, Lovable, and Bolt prototypes into production-ready web apps in 1-3 weeks for a fixed price starting at €800. We don't rebuild from scratch; we fix authentication, database, Stripe, and deployment.
- **Target Audience:** Solo-founders, indie hackers, and non-technical founders in Europe.
- **Forbidden Topics / Tone:** Do not use terms like "Enterprise", "Corporate Software", "Custom App Development from Scratch", or "Offshore Outsourcing". Tone should be modern, direct, and tech-savvy.

### 5.2 Final URL Expansion (FUE) Controls
- **Expansion Setting:** Enabled (to allow AI to send traffic to specific package sections).
- **URL Exclusions:** 
  - `https://launchstudio.eu/wp-admin/*`
  - `https://launchstudio.eu/privacy-policy/`
  - `https://launchstudio.eu/terms/`

---

## 6. Conversion Tracking & Infrastructure (Rule G42-G49)

> [!CAUTION]
> **Data Accuracy Checklist:**

1. **Consent Mode v2:** MUST be implemented (Advanced Mode). Without this, 15-25% of EU conversions will be dropped silently due to EEA privacy regulations.
2. **Enhanced Conversions:** MUST be enabled. Hashed email addresses from `contact-form-7` submissions must be passed to Google to recover cross-device conversions.
3. **Attribution Model:** Data-Driven Attribution (DDA) is the mandatory default. First-click, Linear, and Time Decay are deprecated.
4. **Primary vs Secondary Events:**
   - `Contact Form Submit (Custom Quote)` = **Primary** (Bidding optimizes for this).
   - `Checklist Download` = **Secondary** (Observation only).
   - `Calculator Interaction` = **Secondary** (Observation only).
5. **No Double Counting:** Ensure GA4 import and native Google Ads tags are not duplicating the same contact form submission (Rule G-CT1).

---

## Implementation Checklist

- [ ] Disable Display Network on Search campaigns (G12)
- [ ] Set Location Targeting to "Presence: People in your targeted locations" (G11)
- [ ] Configure Account-Level Negative Keyword lists (G15)
- [ ] Enable Enhanced Conversions in Settings (G43)
- [ ] Ensure 4+ Sitelinks and 4+ Callouts are added per campaign (G50, G51)
- [ ] Pause any Broad Match keywords if account has <50 conversions (G17)
