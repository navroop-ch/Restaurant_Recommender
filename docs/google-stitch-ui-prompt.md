# Google Stitch Prompt: Phase 4 UI Mockups (Next.js)

Copy-paste the prompt below into Google Stitch to generate UI screens and component visuals. The frontend framework is **Next.js**.

```text
You are a senior product designer creating high-fidelity UI mockups for a web app built with Next.js (App Router) and React. Create clean, modern, production-ready UI images (desktop + mobile) for an "AI Restaurant Recommendation System".

Brand & style
- Visual style: modern, clean, slightly premium; light mode first (optional dark mode variant if you can)
- Typography: Inter or similar
- Colors: neutral base with one primary accent (teal or indigo), accessible contrast
- Layout: responsive, 12-col grid desktop, stacked mobile
- Components: consistent spacing, subtle shadows, rounded corners, clear hierarchy

App IA (screens to design)
1) Landing / Home
   - Hero section: "Find restaurants you’ll love" + short subtitle
   - Primary CTA: "Get recommendations"
   - Secondary link: "How it works"
   - Add a small section showing example recommendation cards (3 cards)

2) Preferences Form (core flow)
   - Form fields:
     - Location (city/locality) autocomplete input
     - Budget (₹) range slider or min/max inputs
     - Cuisines multi-select chips (e.g., North Indian, Chinese, Italian, Cafe, Fast Food)
     - Minimum rating (1–5) select with star UI
     - Optional toggles: Family-friendly, Pure Veg, Outdoor seating, Quick bites (if available)
   - Submit button: "Recommend restaurants"
   - Inline validation states (required fields, invalid ranges)
   - Helper text to clarify what data is used

3) Loading State
   - After submit: show skeleton cards + friendly loading message like "Ranking the best options for you…"

4) Results List
   - Top area: summary ("Top 5 matches in Indiranagar under ₹800")
   - Filters/sort controls (e.g., sort by rating, cost, relevance)
   - Restaurant result cards with:
     - Name, locality, cuisines, avg cost, rating, open/closed badge (if present)
     - Short explanation snippet ("Why this fits you")
     - CTA: "View details"
     - Secondary: "Not for me" (feedback)
   - Include empty state (no results) with suggestion to broaden filters

5) Restaurant Details (optional but recommended)
   - Larger header with name + meta
   - "Why recommended" section with bullet reasons grounded in preferences
   - Quick facts (cuisines, cost, rating, address)
   - CTA: "Save" and "Back to results"

6) Error States
   - Backend error (retry)
   - Validation error (highlight field)

Data assumptions (use realistic example content)
- Location example: Bengaluru / Indiranagar
- Budget example: ₹400–₹900
- Cuisines example: Italian, Cafe
- Rating threshold example: 4.0+

Output requirements
- Provide separate UI images for each screen above.
- For each screen, provide BOTH:
  - Desktop (1440px width)
  - Mobile (390px width)
- Ensure designs look implementable in Next.js (clean component boundaries, reusable cards, form controls).
- Also provide a mini "design system" image: buttons, inputs, chips, cards, typography scale, color tokens.
```

