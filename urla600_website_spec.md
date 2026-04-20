# Urla 600 — Website Specification

## Overview

A premium, cinematic, editorial-quality website for Urla 600 olive oil brand. Built Turkish-first with structural support for EN/ES expansion.

**Live URL:** https://urla600.com (pending deploy)
**Repo:** urla600/ (sibling to urla600-ai/)
**Stack:** Next.js 14 · TypeScript · Tailwind CSS · Framer Motion · next-intl

---

## Brand Anchors Used

| Element | Value |
|---------|-------|
| Primary slogan | "Toprak hatırlar." |
| English equivalent | "The Earth Remembers" |
| Heritage claim | MÖ 600, Klazomenai, Urla, İzmir |
| Differentiator | "Zeytinyağının bilinen en eski merkezlerinden biri" |
| Brand voice | Sakin · özgüvenli · şiirsel · minimal |

---

## Design System

### Colors
| Token | Hex | Usage |
|-------|-----|-------|
| `terracotta` | #1A1208 | Dark section backgrounds |
| `gold` | #C9A84C | Primary accent, rules, eyebrows |
| `clay` | #E8DCC8 | Light section backgrounds, dark-bg text |
| `earth` | #5C4A2A | Light-bg body text |
| `text.dim` | #6B5C42 | Secondary text on light |

### Typography
| Role | Font | Size |
|------|------|------|
| Hero slogan | EB Garamond serif | display-2xl: clamp(3.2rem, 8vw, 7rem) |
| Section headings | EB Garamond serif | display-xl: clamp(2.2rem, 5vw, 4.5rem) |
| Eyebrows / labels | Inter sans | label: 0.72rem, tracking 0.16em |
| Body | Inter sans | body-lg: 1.125rem / body-md: 1rem |

### Section Alternation
Dark (terracotta) and light (clay) sections alternate throughout, with ArcDivider SVG curves as transitions.

---

## Page Structure

| # | Section | Background | Key Animation |
|---|---------|-----------|---------------|
| 1 | Hero | Dark | Word-stagger reveal on mount |
| 2 | Brand Story | Light | Paragraph fade-up on scroll |
| 3 | Heritage | Dark | SVG map path-draw + timeline stagger |
| 4 | Product | Light | Bottle parallax + spec list stagger |
| 5 | Quality | Dark | Display-type attribute reveals |
| 6 | Why Urla 600 | Light | Card scale-in stagger |
| 7 | Traceability | Dark | SVG chain path-draw |
| 8 | Journal | Light | Article card stagger |
| 9 | Contact | Dark | Button fade-up |
| — | Footer | Darkest | — |

---

## Animation System

All Framer Motion variants in `src/lib/motion.ts`:
- `wordReveal` — hero slogan character-by-character
- `fadeUp` — universal scroll reveal
- `fadeLeft` — timeline items
- `scaleIn` — cards, bottle
- `pathDraw` — SVG line animations
- `botanicalFloat` — perpetual ambient drift
- `lineGrow` — gold rule scale from left

Easing signature: `[0.16, 1, 0.3, 1]` throughout.

---

## i18n

| Locale | Status | Notes |
|--------|--------|-------|
| Turkish (`tr`) | Complete | All copy in messages/tr.json |
| English (`en`) | Stub | messages/en.json has all keys + translated values |
| Spanish (`es`) | Stub | messages/es.json has all keys + translated values |

Activate EN/ES by enabling the locale buttons in `LocaleSwitcher.tsx`.

---

## Key Files

| File | Purpose |
|------|---------|
| `messages/tr.json` | All Turkish copy — single source of truth |
| `src/lib/motion.ts` | All animation variants |
| `tailwind.config.ts` | Design tokens |
| `src/components/sections/` | 9 section components |
| `src/components/ui/` | BotanicalShape, GoldLine, ScrollReveal, etc. |
| `middleware.ts` | Locale detection |

---

## Deploy Checklist

1. `npm install && npm run build` — must pass
2. Set env vars in Vercel: WHATSAPP_NUMBER, INSTAGRAM_HANDLE, SITE_URL
3. Push to GitHub → connect to Vercel
4. Add custom domain `urla600.com`
5. Verify: `/tr` renders correctly, mobile layout at 375px

---

*Generated: March 2025 · Urla 600 Brand Project*
