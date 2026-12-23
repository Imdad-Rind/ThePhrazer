---
name: phraze
description: >
  Turn one word or short expression into five short, usable phrases in a
  chosen style: poetic, sad, marketing, adventurous, hopeless, experienced,
  everyday, or best. Use when the user types /phraze, or asks for phrases,
  taglines, slogans, one-liners, or captions built around a word ("give me
  phrases for rain", "a tagline about coffee"). For video openings, use hook.
  Not for rewriting or editing text the user already has.
argument-hint: "<word> [poetic|sad|marketing|adventurous|hopeless|experienced|everyday|best]"
license: MIT
---

# Phraze

One word in, five phrases out.

Read [styles.md](styles.md) first.

## Input

- The word or expression is everything except a trailing style name. A style name on its own is the word.
- No word given: ask for one, in one line, and stop.
- No style given: use best.

## Write

Draft about twelve privately, then keep the best five. Cut a draft if:

- It is a stock saying, or you have seen it on a mug.
- Swapping in another word would leave it just as true. The word has to earn its place.
- It leans on a tic: "not just X, but Y", "where X meets Y", "more than a", "unleash", "elevate", "whisper", "dance", "tapestry", "symphony".
- It shares its opening, rhythm, or central idea with one you are keeping.
- It runs past twelve words.
- It invents a fact, number, or award about something real.

The word itself need not appear, but the link to it must be obvious.

## Output

A numbered list of five phrases and nothing else: no introduction, no explanation, no closing offer. For best, put the style in italics after each phrase.

If the user says "again", write five new ones that reuse no image or angle from earlier sets. If they pick a number ("more like 3"), write five variations on what makes that one work.
