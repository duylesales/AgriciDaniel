import csv

data = []
header = [
    "Campaign", "Campaign Status", "Campaign Type", "Daily Budget",
    "Ad Group", "Ad Group Status",
    "Keyword", "Match Type",
    "Headline 1", "Headline 2", "Headline 3", "Headline 4", "Headline 5", "Headline 6",
    "Headline 7", "Headline 8", "Headline 9", "Headline 10", "Headline 11", "Headline 12",
    "Description 1", "Description 2", "Description 3", "Description 4",
    "Final URL"
]

# Campaigns
campaigns = {
    "LS_Search_NL-BE_Dutch": {
        "budget": "25",
        "url": "https://launchstudio.eu/",
        "ads": {
            "h": [
                "Jij bouwde het met AI", "Wij maken het Launch-Ready", "Van Prototype → Productie",
                "Live Binnen 1-3 Weken", "Vaste Prijs vanaf €800", "Geen €50K Herbouwkosten",
                "Fix Lovable & Cursor Code", "Stripe, Auth & DB Geregeld", "Gratis Offerte in 1 Werkdag",
                "20+ AI-Oprichters Geholpen", "100% Eigendom van Code", "11 Jaar Engineering Ervaring"
            ],
            "d": [
                "Je Lovable of Cursor prototype klaar maar niet launch-ready? Wij fixen db, auth & hosting.",
                "Vaste prijs, geen verrassingen. 1-3 weken live. Alle code blijft van jou. Vraag offerte aan.",
                "Een bureau vroeg €50K+ om alles te herbouwen. Wij behouden je frontend. Alleen fixen wat nodig is.",
                "Beveiliging, Stripe webhooks, database en hosting geregeld. Gratis adviesgesprek van 15 minuten."
            ]
        },
        "adgroups": {
            "AG1: AI Tool Fixes": [
                ("Lovable ontwikkelaar inhuren", "Phrase"),
                ("Cursor AI developer Nederland", "Phrase"),
                ("Bolt.new project afronden", "Phrase"),
                ("Lovable app live zetten", "Phrase"),
                ("AI prototype productieklaar", "Phrase"),
                ("v0 dev app deployen", "Phrase"),
                ("AI-gegenereerde code fixen", "Phrase"),
                ("lovable developer", "Exact"),
                ("cursor ai bureau", "Exact")
            ],
            "AG2: MVP & Prototype": [
                ("MVP laten bouwen", "Phrase"),
                ("prototype productieklaar maken", "Phrase"),
                ("app laten ontwikkelen vaste prijs", "Phrase"),
                ("SaaS MVP bouwen", "Phrase"),
                ("webapp laten bouwen goedkoop", "Phrase"),
                ("startup app bouwen Nederland", "Phrase"),
                ("webshop laten maken vaste prijs", "Phrase"),
                ("MVP ontwikkelaar", "Exact"),
                ("vaste prijs app bouwen", "Exact")
            ],
            "AG3: Integration Problems": [
                ("Stripe integratie hulp", "Phrase"),
                ("Stripe webhook probleem", "Phrase"),
                ("authenticatie instellen web app", "Phrase"),
                ("Supabase database koppelen", "Phrase"),
                ("app hosten en beveiligen", "Phrase"),
                ("Vercel deployment hulp", "Phrase")
            ],
            "AG4: Brand": [
                ("launch studio", "Exact"),
                ("launchstudio.eu", "Exact"),
                ("launch studio review", "Phrase")
            ]
        }
    },
    "LS_Search_EU_English": {
        "budget": "15",
        "url": "https://launchstudio.eu/en/",
        "ads": {
            "h": [
                "Built with AI? We Launch It", "Prototype → Production Fast", "Fixed Price from €800",
                "Live in 1-3 Weeks", "Skip the €50K Agency Quote", "Fix Lovable & Cursor Code",
                "Stripe, Auth & DB Handled", "Free Quote Within 1 Day", "20+ AI Founders Launched",
                "You Keep 100% of Your Code", "11 Years Engineering Exp.", "No Rebuild — Just Launch"
            ],
            "d": [
                "Your Lovable or Cursor prototype looks great but isn't production-ready? We fix the backend.",
                "Fixed price, no surprises. Live in 1-3 weeks. All code stays yours. Request a free quote today.",
                "An agency wanted €50K+ to rebuild everything. We keep your frontend. Fix only what's needed.",
                "Security, Stripe webhooks, database & hosting done right. Free 15-minute consultation included."
            ]
        },
        "adgroups": {
            "AG1: AI Tool Fixes": [
                ("hire Lovable developer", "Phrase"),
                ("Cursor AI dev for hire", "Phrase"),
                ("Bolt.new prototype to production", "Phrase"),
                ("deploy Lovable app", "Phrase"),
                ("fix AI generated code", "Phrase"),
                ("make AI prototype production ready", "Phrase"),
                ("v0 dev app launch", "Phrase"),
                ("lovable developer for hire", "Exact"),
                ("cursor ai agency", "Exact")
            ],
            "AG2: MVP Launch": [
                ("hire MVP developer Europe", "Phrase"),
                ("fixed price MVP development", "Phrase"),
                ("prototype to production service", "Phrase"),
                ("launch startup app fast", "Phrase"),
                ("affordable MVP developer", "Phrase"),
                ("build SaaS MVP", "Phrase"),
                ("MVP development fixed price", "Exact")
            ],
            "AG3: Integration Problems": [
                ("Stripe integration developer", "Phrase"),
                ("Stripe webhook not working production", "Phrase"),
                ("Supabase auth setup service", "Phrase"),
                ("deploy web app with payments", "Phrase"),
                ("web app security audit startup", "Phrase")
            ]
        }
    }
}

for c_name, c_data in campaigns.items():
    # Campaign Row
    data.append([c_name, "Paused", "Search", c_data["budget"], "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""])
    
    for ag_name, keywords in c_data["adgroups"].items():
        # Ad Group Row
        data.append([c_name, "", "", "", ag_name, "Active", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""])
        
        # Keyword Rows
        for kw, mt in keywords:
            data.append([c_name, "", "", "", ag_name, "", kw, mt, "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""])
            
        # Ad Row (Responsive Search Ad)
        ad_row = [c_name, "", "", "", ag_name, ""]
        ad_row += ["", ""] # Keyword, Match Type
        # Headlines
        for i in range(12):
            ad_row.append(c_data["ads"]["h"][i])
        # Descriptions
        for i in range(4):
            ad_row.append(c_data["ads"]["d"][i])
        # Final URL
        ad_row.append(c_data["url"])
        
        data.append(ad_row)

with open('launchstudio_google_ads_import.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("CSV generated successfully.")
