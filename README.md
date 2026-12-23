# ThePhrazer

**Give it a video idea, get five openings. Give it your own hook, get roasted. Give it a word, get five phrases.** Three small Claude skills that skip the clichés.

[Use it in the Claude app](#claude-app) · [Install in Claude Code](#claude-code) · [Just copy and paste](COPY-PASTE.md)

```
/hook why most people quit the gym
```

> **"Your gym bag's been by the door since January. Still zipped."** *poetic*
> - On screen: Day one, again
> - First shot: A packed gym bag on the floor as someone's feet step around it.

> **"If motivation worked, would there be a free treadmill right now?"** *marketing*
> - On screen: So what does work?
> - First shot: A slow walk past a row of empty treadmills.

*Two of the five it gave.*

```
/roast Hey guys, welcome back to my channel
```

> **3/10.** "Welcome back" is a bold thing to say to someone who has never been here and is already leaving.

```
/roast You won't believe what happened next
```

> **2/10.** Next after what? You've kept the second half of a story and lost the first, and you're right, I won't believe it, because I have no idea what "it" is.

*Every roast also says why, and gives you a better version unless yours is already a 9 or 10.*

## Install

There is no API key and nothing to configure.

### Claude app

Works on every plan, including Free. Code execution has to be on in Settings > Capabilities.

1. Download the ones you want: [hook.zip](https://github.com/Imdad-Rind/ThePhrazer/raw/main/downloads/hook.zip), [roast.zip](https://github.com/Imdad-Rind/ThePhrazer/raw/main/downloads/roast.zip), [phraze.zip](https://github.com/Imdad-Rind/ThePhrazer/raw/main/downloads/phraze.zip). Do not unzip them.
2. In Claude, open **Plugins**, then **Add**, then **Upload plugin**, and pick the file. If your sidebar says **Customize** instead, go to Customize > Skills > **+** > Create skill > Upload a skill.
3. Ask in plain words: "Give me hooks for a video about my first marathon", or "Roast this hook: ...".

### Any AI chat

Copy [one prompt](COPY-PASTE.md) into a new chat. Nothing to install.

### Claude Code

As two separate prompts:

```
/plugin marketplace add Imdad-Rind/ThePhrazer
```
```
/plugin install thephrazer@thephrazer
```

## Styles

Every style works with `/hook` and `/phraze`. Here is what `/phraze home` gives in each:

| Style | Sounds like |
|---|---|
| `poetic` | The third stair creaks and gives away whoever's late. |
| `sad` | The new owners painted over our height marks. |
| `marketing` | You pay for it all month. Spend tonight in it. |
| `adventurous` | Leave before the couch talks you out of it. |
| `hopeless` | The address still gets mail. The house is gone. |
| `experienced` | Fresh paint is cheap. Ask what it's covering. |
| `everyday` | Come in, ignore the mess, shoes off. |
| `best` | Writes in all of them and keeps the five strongest. The default. |

## Use

| Type | Get |
|---|---|
| `/hook <idea>` | Five short-form hooks, each with on-screen text and a first shot |
| `/hook <idea> long` | Five YouTube openings, 15 to 30 seconds, each with a title |
| `/hook <idea> short sad` | A length and a style together |
| `fix my hook: <your hook>` | Why it is weak, and five better ones |
| `/phraze <word>` | Five phrases in mixed styles |
| `/phraze <word> poetic` | Five phrases in one style |
| `again` | Five new hooks or phrases |
| `more like 3` | Five variations on number 3 |
| `/roast <your line>` | A score, an honest verdict, and a better version |

The commands above are for Claude Code. Plain requests work everywhere, and so do other languages. If another plugin uses the same command names, add the prefix, as in `/thephrazer:hook`.

## Good to know

- Hooks are told not to invent statistics or results. Where a line needs your number, you get a blank to fill in, and personal details you did not mention are marked "(only if true)".
- Claude can still get facts wrong. Check any claim before you film it.
- Results vary, and some will miss. Say `again`.
- Before using a line commercially, check that nobody else already does.

Got a bad batch? [Open an issue](https://github.com/Imdad-Rind/ThePhrazer/issues) with what you typed and what you got. That is how the skills get better.

## Changing a skill

Edit the files in `skills/`, then run `python scripts/build.py` to rebuild the zips and the copy-paste prompt. The styles live in `skills/phraze/styles.md`.

## License

[MIT](LICENSE)
