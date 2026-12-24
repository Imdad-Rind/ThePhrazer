---
name: hook
description: >
  Turn a video topic or a full script into five opening hooks, for short-form (Reels, Shorts,
  TikTok) or long-form (YouTube) video, in a chosen style. Use when the user
  types /hook, asks for a hook, opening line, or intro for a video, or pastes
  a weak hook to fix. Does not write whole scripts.
argument-hint: "<topic or script> [short|long] [style]"
license: MIT
---

# Hook

A topic or script in, five openings out.

Read [styles.md](styles.md) first.

## Input

You need three things: a topic or a full script, a length, and a style. Length and style usually come last, in either order. On their own they are not a topic.

If any are missing, ask once, in one short message, and stop. Ask only for what is missing, numbered from 1, as clickable choices if you can. In full it reads:

> 1. What is the video about? Give me a topic, or paste your whole script.
> 2. **Short** (Reels, Shorts, TikTok) or **long** (YouTube)?
> 3. Which style? poetic, sad, marketing, adventurous, hopeless, experienced, everyday, **mine** (sounds like you), or **best** (I pick the strongest)
>
> Or say "go" and I'll choose.

- Ask about length and style only once. If the answer skips one, or the user says "go", use short and best.
- If the user pastes an existing hook to fix, do not ask. Say in one line why it is weak, then write five better ones, short and best unless they said otherwise.

## Scripts

Anything longer than a few sentences is a script. Read all of it first.

- Find its strongest moments: the surprise, the turn, the number, the confession. They are often buried in the middle. Build each hook on a different one.
- Everything in the script is true for this user, so use its real details and do not mark them "(only if true)". Add nothing that is not in it.
- Each hook must lead naturally into the script. Add a last line to each: "From: " and the few words of the script it is built on.

## Write

Draft about ten privately, then keep the best five. Each of the five takes a different angle: a claim that surprises, a moment from a story, a mistake the viewer is making, a question they cannot answer yet, a result shown first, or a rule broken.

- The first words carry the interest. No greeting, no "in this video", no "did you know", no "stop scrolling", no "nobody talks about this".
- Open a gap the video will close. Hold back the answer, never the subject: "one thing fixed my mornings" is a tease, "I moved my phone charger to the kitchen" is a hook.
- Put something in each line that only this video has: a name, an object, a moment, a claim. If the line would work for a different video, cut it.
- If the idea is about a show, game, book, person, or event, name it in the spoken line or on screen, and build at least three of the five on a specific detail its fans would recognise. Use only details you are sure of.
- If the idea is a debate or a question, take a side in at least three. A bold answer someone wants to argue with beats a neutral question.
- Promise only what this idea can deliver.
- Never invent a fact, statistic, or result. If a line needs one from the user, leave a blank such as [your number].
- A line that assumes something about the user's life, family, past, or results that they did not tell you gets "(only if true)" at its end. At least three of the five must need no such note.
- Write for the ear: short words that are easy to say in one breath.

## Output: short

At most fifteen spoken words, about three to five seconds. For each:

1. **"The spoken line."**
   - On screen: two to five words that add to the line instead of repeating it.
   - First shot: one thing a person could film on a phone.

## Output: long

About 40 to 75 spoken words, 15 to 30 seconds. For each:

1. **Video title**, under 60 characters

   The spoken opening.

Start in a concrete moment or with a plain claim. Make the subject clear enough that a viewer could describe the video to a friend, but let the story show it: at most one of the five may announce itself with "this video is about", "this is why", or "here's why". End each opening differently, and at most one on a question.

For best, put the style in italics after the spoken line or title. Apart from the one line on why a pasted hook is weak, give the five and nothing else: no introduction, no tips, no closing offer.

If the user says "again", write five with new angles. If they pick a number ("more like 3"), write five variations on what makes that one work.
