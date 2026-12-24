# ThePhrazer

![A yellow notepad. The typed line "Hey guys, welcome back to my channel" is crossed out in red and marked 2/10. Handwritten below it: "Your gym bag's been by the door since January. Still zipped."](assets/banner.png)

**Give it a video idea or your whole script, get five openings. Give it your own hook, get roasted. Give it a word, get five phrases.** Three small Claude skills that skip the clichés.

[Use it in the Claude app](#claude-app) · [Install in Claude Code](#claude-code) · [Just copy and paste](COPY-PASTE.md)

![Demo. Typing /hook why most people quit the gym short best gives five handwritten hooks. Typing /roast Hey guys, welcome back to my channel gives 2/10 and the verdict: "Welcome back" to what? This could open a cooking video, a car review or a hostage negotiation.](assets/demo.gif)

*Real output, redrawn on paper.*

Not sure what to type? Just `/hook`. It asks for your topic or script, short or long, and a style, or you say "go" and it picks.

Every short hook also comes ready to film:

> **"If motivation worked, would there be a free treadmill right now?"** *marketing*
> - On screen: So what does work?
> - First shot: A slow walk past a row of empty treadmills.

And every roast says why, with a better version unless yours is already a 9 or 10.

## Install

There is no API key and nothing to configure.

### Claude app

Works on every plan, including Free. Code execution has to be on in Settings > Capabilities.

1. Download the ones you want: [hook.zip](https://github.com/Imdad-Rind/ThePhrazer/raw/main/downloads/hook.zip), [roast.zip](https://github.com/Imdad-Rind/ThePhrazer/raw/main/downloads/roast.zip), [phraze.zip](https://github.com/Imdad-Rind/ThePhrazer/raw/main/downloads/phraze.zip). Do not unzip them.
2. In Claude, open **Plugins**, then **Add**, then **Upload plugin**, and pick the file. If your sidebar says **Customize** instead, go to Customize > Skills > **+** > Create skill > Upload a skill.
3. Start a new chat and type `/roast Hey guys, welcome back to my channel`, or just ask: "Give me hooks for a video about my first marathon".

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
| `best` | Writes in all of them and keeps the five strongest. |
| `mine` | You. Paste a script or a few lines you wrote, and it matches your voice. |

## Use

| Type | Get |
|---|---|
| `/hook` | It asks what it needs, then gives you five hooks |
| `/hook <topic> short best` | Five short hooks straight away, each with on-screen text and a first shot |
| `/hook <topic> long sad` | Five YouTube openings, 15 to 30 seconds, each with a title |
| `/hook` and your whole script | Five hooks built on the strongest moments in it |
| `fix my hook: <your hook>` | Why it is weak, and five better ones |
| `/phraze <word>` | Five phrases in mixed styles |
| `/phraze <word> poetic` | Five phrases in one style |
| `again` | Five new hooks or phrases |
| `more like 3` | Five variations on number 3 |
| `/roast <your line>` | A score, an honest verdict, and a better version |

These commands work in the Claude app and Claude Code. Plain requests and other languages work too. In Claude Code, if another plugin uses the same command names, add the prefix, as in `/thephrazer:hook`.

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
