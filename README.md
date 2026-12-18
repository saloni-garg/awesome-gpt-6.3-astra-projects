# Awesome GPT-6.3 Astra Projects [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

Things people built with GPT-6.3 Astra, collected from X, Reddit, GitHub, YouTube, Instagram and Threads -- and graded by what you can actually check.

GPT-6.3 Astra launched on 2026-12-11. Within a week, thousands of demos were posted. Most lists sort by likes. This one sorts by evidence: can you open it, run it, read the code -- or are you taking a video's word for it?

Snapshot: 2026-12-17, 49 projects -- 27 you can open, 18 you can watch, 4 that are claims only so far. Build times, costs and "one prompt" claims are creator-reported unless noted. A grade describes what a reader can verify, not whether the creator's claim is true.

## How to read this list

- **Open it** -- a live demo, playable game or public code exists. You can check the artifact yourself.
- **Watch it** -- a video or post is public, but no build or code was found. You can check how it looks, not how it was made.
- **Claim only** -- a striking result with no artifact, code or method to inspect yet. Interesting, not evidence.

Creator affiliations are noted where known. Several of the most-shared demos come from OpenAI or fal staff, which does not make them fake -- it does mean they are not independent user reports.

## Contents

- [Start here](#start-here)
- [Gallery](#gallery)
- [Games you can play](#games-you-can-play)
- [3D worlds and reconstructions](#3d-worlds-and-reconstructions)
- [Tools, research and benchmarks](#tools-research-and-benchmarks)
- [Film, music and audio/video understanding](#film-music-and-audiovideo-understanding)
- [Claims to verify before believing](#claims-to-verify-before-believing)
- [Official resources](#official-resources)
- [Other lists](#other-lists)
- [Contributing](#contributing)

## Start here

Six picks, one per platform, if you only open six links:

1. **Open it -- [Crossfall](https://jinkgames.com/crossfall/)** (Reddit, r/vibecoding). A browser shooter rebuilt after Astra watched gameplay videos overnight in persistent mode. Playable, open source, and the creator wrote up what failed, not only what worked. [Reddit post](https://www.reddit.com/r/vibecoding/comments/1ymki39/) -- [Code](https://github.com/jinkgames/crossfall)
2. **Open it -- [Afterlight: Piscine des Ormes](https://afterlight-piscine-des-ormes.openai.chatgpt.site/)** (X). A first-person walk through an abandoned pool with baked global illumination, started as a clean-room GI test. Creator Thomas Ricouard works on Codex developer experience at OpenAI. [Post](https://x.com/Dimillian/status/2131676819099361417)
3. **Open it -- [SS Vedamore](https://github.com/byrohan/Vetamore)** (X + GitHub). Astra was used to reconstruct Earth's magnetic field from when a WW1 ship vanished and match it to an unidentified wreck. Creator-reported: about 2.5 hours of usage. [Post](https://x.com/byrohanphilip/status/2131592830904918460)
4. **Watch it -- [Hyderabad as a clockwork title sequence](https://aifrontierpost.com/articles/astra-blender-hyderabad-game-of-thrones-intro-video/)** (Reddit, r/ChatGPT). One minute, no video model: Astra wrote Python, ran Blender, and reduced 727,586 OpenStreetMap buildings to 5,310 miniatures. Creator-reported: 13 hours and a plan upgrade mid-run.
5. **Watch it -- [A whole city in under an hour](https://www.youtube.com/watch?v=Q-fTzc60H-g)** (YouTube). A rainy city with trains, boats and weather in one 64,697-byte HTML file, plus two more projects from the same hour.
6. **Claim only -- [Four shredded documents from one scan](https://x.com/thijs/status/2132926162313920640)** (X, discussed on Reddit). The most-shared capability claim of the week, and the least checkable: no code, no method, and the demo video itself was prompted. See [Claims](#claims-to-verify-before-believing).

## Gallery

Twelve featured projects, every one graded **open it**: each card leads with a Play, Demo or Reproduce button that goes to the real artifact, plus a Prompt button where the creator published one and a link to the original post. Preview cards are generated placeholders, not screenshots -- this list links to creator media instead of rehosting it, so click through for the real thing.

<!-- gallery:start -->
<table>
<tr>
<td width="33%" valign="top">
<a href="https://jinkgames.com/crossfall/"><img src="assets/previews/crossfall.svg" width="100%" alt="Crossfall preview card"></a><br>
<b>Crossfall</b> · r/vibecoding<br>
<sub>Browser shooter rebuilt after Astra watched gameplay videos overnight. Playable and open source.</sub><br>
[![▶ Play](https://img.shields.io/badge/%E2%96%B6%20Play-2ea44f?style=flat-square)](https://jinkgames.com/crossfall/) [![↻ Reproduce](https://img.shields.io/badge/%E2%86%BB%20Reproduce-8250df?style=flat-square)](https://github.com/jinkgames/crossfall) [![Reddit post](https://img.shields.io/badge/Reddit%20post-24292f?style=flat-square)](https://www.reddit.com/r/vibecoding/comments/1ymki39/)
</td>
<td width="33%" valign="top">
<a href="https://afterlight-piscine-des-ormes.openai.chatgpt.site/"><img src="assets/previews/afterlight.svg" width="100%" alt="Afterlight preview card"></a><br>
<b>Afterlight</b> · @Dimillian<br>
<sub>Walk an abandoned pool at golden hour. Started as a clean-room global illumination test.</sub><br>
[![▶ Demo](https://img.shields.io/badge/%E2%96%B6%20Demo-0969da?style=flat-square)](https://afterlight-piscine-des-ormes.openai.chatgpt.site/) [![✎ Prompt](https://img.shields.io/badge/%E2%9C%8E%20Prompt-bf8700?style=flat-square)](https://x.com/Dimillian/status/2131676819099361417) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/Dimillian/status/2131676819099361417)
</td>
<td width="33%" valign="top">
<a href="https://www.spawn.co/@mattshumer/aftershock"><img src="assets/previews/aftershock.svg" width="100%" alt="Aftershock preview card"></a><br>
<b>Aftershock</b> · @mattshumer_<br>
<sub>Destruction game the creator says Astra one-shotted. Cruise-ship map added the next day.</sub><br>
[![▶ Play](https://img.shields.io/badge/%E2%96%B6%20Play-2ea44f?style=flat-square)](https://www.spawn.co/@mattshumer/aftershock) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/mattshumer_/status/2131474253505573013)
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://sunwind-cycling-h7k9.tokengremlin.chatgpt.site/"><img src="assets/previews/sunwind.svg" width="100%" alt="Sunwind: Aurelia preview card"></a><br>
<b>Sunwind: Aurelia</b> · @TokenGremlin<br>
<sub>A whole 3D world in one HTML file under 15 MB. Creator-reported: 1 hour 11 minutes.</sub><br>
[![▶ Play](https://img.shields.io/badge/%E2%96%B6%20Play-2ea44f?style=flat-square)](https://sunwind-cycling-h7k9.tokengremlin.chatgpt.site/) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/TokenGremlin/status/2131553197080576035)
</td>
<td width="33%" valign="top">
<a href="https://blackrain-last-district-7gz.tokengremlin.chatgpt.site"><img src="assets/previews/black-rain.svg" width="100%" alt="BLACK RAIN: Requiem preview card"></a><br>
<b>BLACK RAIN: Requiem</b> · @TokenGremlin<br>
<sub>Storm-hit city, zombie hordes, live-synthesized thunder. 9.86 MB total.</sub><br>
[![▶ Play](https://img.shields.io/badge/%E2%96%B6%20Play-2ea44f?style=flat-square)](https://blackrain-last-district-7gz.tokengremlin.chatgpt.site) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/TokenGremlin/status/2131546330287784256)
</td>
<td width="33%" valign="top">
<a href="https://github.com/byrohan/Vetamore"><img src="assets/previews/ss-vedamore.svg" width="100%" alt="SS Vedamore preview card"></a><br>
<b>SS Vedamore</b> · @byrohanphilip<br>
<sub>A lost WW1 ship matched to a wreck by reconstructing Earth's magnetic field. Code public.</sub><br>
[![↻ Reproduce](https://img.shields.io/badge/%E2%86%BB%20Reproduce-8250df?style=flat-square)](https://github.com/byrohan/Vetamore) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/byrohanphilip/status/2131592830904918460)
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://lazyluigi.github.io/BaroviAstra/"><img src="assets/previews/baroviastra.svg" width="100%" alt="BaroviAstra preview card"></a><br>
<b>BaroviAstra</b> · @theLazyLuigi<br>
<sub>Fly a drone through a 3D Barovia from Curse of Strahd, or take the guided flight.</sub><br>
[![▶ Play](https://img.shields.io/badge/%E2%96%B6%20Play-2ea44f?style=flat-square)](https://lazyluigi.github.io/BaroviAstra/) [![↻ Reproduce](https://img.shields.io/badge/%E2%86%BB%20Reproduce-8250df?style=flat-square)](https://github.com/LazyLuigi/BaroviAstra) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/theLazyLuigi/status/2131795643161252294)
</td>
<td width="33%" valign="top">
<a href="https://github.com/felixpy/tailfin"><img src="assets/previews/tailfin.svg" width="100%" alt="Tailfin preview card"></a><br>
<b>Tailfin</b> · @gofelixpy<br>
<sub>Open-source browser flight sim: real Earth, 322 destinations, storms, photo mode.</sub><br>
[![↻ Reproduce](https://img.shields.io/badge/%E2%86%BB%20Reproduce-8250df?style=flat-square)](https://github.com/felixpy/tailfin) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/gofelixpy/status/2132500262023799267)
</td>
<td width="33%" valign="top">
<a href="https://playduskward.com"><img src="assets/previews/duskward.svg" width="100%" alt="Duskward: Cinder Warden preview card"></a><br>
<b>Duskward: Cinder Warden</b> · @MohammedAshraf<br>
<sub>Browser arena battler pushing three.js VFX. Desktop and mobile.</sub><br>
[![▶ Play](https://img.shields.io/badge/%E2%96%B6%20Play-2ea44f?style=flat-square)](https://playduskward.com) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/MohammedAshraf/status/2132580143944319407)
</td>
</tr>
<tr>
<td width="33%" valign="top">
<a href="https://github.com/petergpt/cpp-3d-styles/tree/main/films/parkour"><img src="assets/previews/parkour.svg" width="100%" alt="Parkour preview card"></a><br>
<b>Parkour</b> · @petergostev<br>
<sub>A film rendered entirely in C++, source public, so the claim can be checked.</sub><br>
[![↻ Reproduce](https://img.shields.io/badge/%E2%86%BB%20Reproduce-8250df?style=flat-square)](https://github.com/petergpt/cpp-3d-styles/tree/main/films/parkour) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/petergostev/status/2131487507871322476)
</td>
<td width="33%" valign="top">
<a href="https://github.com/ivanfioravanti/open-water-webgpu"><img src="assets/previews/open-water.svg" width="100%" alt="Open Water preview card"></a><br>
<b>Open Water</b> · @ivanfioravanti<br>
<sub>101-second real-time WebGPU film: a humpback, a reef, a shipwreck. Source included.</sub><br>
[![↻ Reproduce](https://img.shields.io/badge/%E2%86%BB%20Reproduce-8250df?style=flat-square)](https://github.com/ivanfioravanti/open-water-webgpu) [![X post](https://img.shields.io/badge/X%20post-24292f?style=flat-square)](https://x.com/ivanfioravanti/status/2132211056885788833)
</td>
<td width="33%" valign="top">
<a href="https://github.com/phuryn/bug-hunt-bench"><img src="assets/previews/bug-hunt-bench.svg" width="100%" alt="Bug Hunt Bench preview card"></a><br>
<b>Bug Hunt Bench</b> · GitHub<br>
<sub>How many known bugs Astra finds across repeated runs, and what each run costs.</sub><br>
[![↻ Reproduce](https://img.shields.io/badge/%E2%86%BB%20Reproduce-8250df?style=flat-square)](https://github.com/phuryn/bug-hunt-bench)
</td>
</tr>
</table>
<!-- gallery:end -->

## Games you can play

- **Open it -- [Aftershock](https://www.spawn.co/@mattshumer/aftershock)** by [@mattshumer_](https://x.com/mattshumer_). Destruction game the creator says Astra one-shotted; a cruise-ship map was added the next day. Note: the creator's bio lists an investment in Spawn, where the game is hosted. [Post](https://x.com/mattshumer_/status/2131474253505573013)
- **Open it -- [Sunwind: Aurelia](https://sunwind-cycling-h7k9.tokengremlin.chatgpt.site/)** by [@TokenGremlin](https://x.com/TokenGremlin). A 3D world in a single HTML file under 15 MB, no external assets. Creator-reported: 1 hour 11 minutes. [Post](https://x.com/TokenGremlin/status/2131553197080576035)
- **Open it -- [BLACK RAIN: Requiem](https://blackrain-last-district-7gz.tokengremlin.chatgpt.site)** by [@TokenGremlin](https://x.com/TokenGremlin). Storm-hit city, zombie hordes, live-synthesized thunder, 9.86 MB total. Creator-reported: 50 minutes, 2% of a $200 Pro quota, 80 Blender meshes generated by Python scripts Astra wrote. [Post](https://x.com/TokenGremlin/status/2131546330287784256)
- **Open it -- [Slopwater](https://games.tslop.org/slopwater/)** by [@theo](https://x.com/theo). Underwater browser game, built as a step up from the creator's earlier Fishslop model test. [Post](https://x.com/theo/status/2131472985521607127)
- **Open it -- [Duskward: Cinder Warden](https://playduskward.com)** by [@MohammedAshraf](https://x.com/MohammedAshraf). Browser arena battler pushing three.js VFX; playable on desktop and mobile. [Post](https://x.com/MohammedAshraf/status/2132580143944319407)
- **Open it -- [Starglade](https://kevintngo.github.io/starglade-astra/)** by [@kevin_t_ngo](https://x.com/kevin_t_ngo). Battle arena in three.js with fal. The creator is a creative engineer at fal. [Post](https://x.com/kevin_t_ngo/status/2132577679430037902)
- **Open it -- [Crossfall](https://jinkgames.com/crossfall/)** (Reddit, r/vibecoding). See [Start here](#start-here). One 3.8 MB HTML file plus a C++ renderer compiled to WebAssembly; 150 commits in about 30 hours after the overnight run. [Reddit post](https://www.reddit.com/r/vibecoding/comments/1ymki39/) -- [Code](https://github.com/jinkgames/crossfall)
- **Open it -- [Zombie Horde](https://zombie-horde.tesana.com/)** (Reddit, r/vibecoding). Co-op first-person zombie shooter, up to 4 players, five maps, 61 guns. Shared as a playable link in the thread; prompts offered in comments.
- **Open it -- [Riviera Drive](https://riviera-drive.mesutai.chatgpt.site/)** by [@AlmarionAI](https://x.com/AlmarionAI). A cinematic Monaco drive turned into a race against the clock. [Post](https://x.com/AlmarionAI/status/2131854825424097417)
- **Watch it -- [Hollow Wake](https://www.tweaktown.com/news/115293/gpt-6-3-astra-creates-playable-dead-space-like-game-in-45-minutes-with-two-prompts/index.html)** by [@TokenGremlin](https://x.com/TokenGremlin). Dead Space-inspired survival horror in one 28.26 MB HTML file. Creator-reported: two prompts, 45 minutes, 8% of a $200 Pro quota. Coverage confirms the demo loads; the build itself was not independently reproduced.
- **Watch it -- [Steampunk FPS in 18 hours](https://aifrontierpost.com/articles/kevin-ngo-astra-unreal-steampunk-fps-18-hours-video/)** by [@kevin_t_ngo](https://x.com/kevin_t_ngo), discussed on r/singularity. Unreal, Blender and fal; 2:10 of gameplay video. No playable build, repo or prompt log was shared in the thread, so the 18-hour figure is a claim, not a finding. The creator is a creative engineer at fal.
- **Watch it -- [Night City lookalike in 12 hours](https://x.com/xikhar/status/2131710174582960467)** by [@xikhar](https://x.com/xikhar). Unreal Engine 5, Blender and fal; characters via Tripo, other assets in Blender. Creator-reported: 20% of a 20x subscription allowance at Extra High, then 30% more in persistent mode. The creator is a creative engineer at fal.

## 3D worlds and reconstructions

- **Open it -- [Afterlight: Piscine des Ormes](https://afterlight-piscine-des-ormes.openai.chatgpt.site/)** by [@Dimillian](https://x.com/Dimillian). See [Start here](#start-here). Creator-reported: a 3-hour persistent job with steering. [Post](https://x.com/Dimillian/status/2131676819099361417)
- **Open it -- [BaroviAstra](https://lazyluigi.github.io/BaroviAstra/)** by [@theLazyLuigi](https://x.com/theLazyLuigi). Fly a drone through a 3D Barovia from Curse of Strahd, or take the guided flight. Source is public. [Post](https://x.com/theLazyLuigi/status/2131795643161252294) -- [Code](https://github.com/LazyLuigi/BaroviAstra)
- **Open it -- [Koenji Station, Tokyo](https://norio.github.io/tokyo-platform/)** by [@norio](https://x.com/norio). A Tokyo station platform rebuilt in three.js. [Post](https://x.com/norio/status/2131837319884013804)
- **Open it -- [Tenochtitlan: Flight of the Eagle](https://nim442.github.io/cdmx-eagle/)** by [@eminimnim](https://x.com/eminimnim). Fly over the Aztec capital as it was. [Post](https://x.com/eminimnim/status/2132952592451829777)
- **Open it -- [Catskills Cabin in 3D](https://catskills-cabin-in-3d.marvin471512.chatgpt.site/)** by [@MSchwaibold](https://x.com/MSchwaibold). Listing photos from a rental cabin turned into an explorable 3D version of the property. [Post](https://x.com/MSchwaibold/status/2131883492782776766)
- **Watch it -- [RMS Titanic: A Shipboard Walk](https://aiworldtoday.com/news/gpt-6-3-astra-titanic-26-hours-browser)** by u/ybbster (Reddit, r/vibecoding). Ten decks and 777 passenger rooms in three.js, built from historical blueprints. Creator-reported: 26 hours, about a billion tokens, roughly a week of a $100 plan. At hour 25 a second agent reported the first was refining individual chandelier beads.
- **Watch it -- [Sutro Baths rebuilt in Blender](https://x.com/sharifshameem/status/2131470229683548483)** by [@sharifshameem](https://x.com/sharifshameem). San Francisco's burned-down bathhouse reconstructed from historic plans and hundreds of old photographs, then rendered as a fly-through. This is OpenAI's own launch demo; the creator works on OpenAI's Labs team. [Coverage](https://aifrontierpost.com/articles/gpt-6-3-astra-sutro-baths-video/)
- **Watch it -- [The Crystal Palace, rebuilt in Blender](https://x.com/Dimillian/status/2131468152685121921)** by [@Dimillian](https://x.com/Dimillian). Another lost building, same method: research first, then direct Blender. Creator works at OpenAI.
- **Watch it -- [Gaudi's never-built NYC hotel](https://www.reddit.com/r/vibecoding/comments/1yn679z/)** (Reddit, r/vibecoding). A 51-second film of the Hotel Attraction, every Blender scene written in Python by Astra, one script per shot. Creator-reported: 1,224 frames at 4,096 samples, about $74 of rented GPU compute, several rejected preview cuts. The write-up is a good example of the director loop mattering more than the prompt.

## Tools, research and benchmarks

- **Open it -- [SS Vedamore](https://github.com/byrohan/Vetamore)** by [@byrohanphilip](https://x.com/byrohanphilip). See [Start here](#start-here). [Post](https://x.com/byrohanphilip/status/2131592830904918460)
- **Open it -- [Tailfin](https://github.com/felixpy/tailfin)** by [@gofelixpy](https://x.com/gofelixpy). Open-source browser flight sim on three.js WebGPU: real Earth streamed with satellite maps and 3D cities, 322 destinations, two aircraft with real cockpits, storms and a photo mode. [Post](https://x.com/gofelixpy/status/2132500262023799267)
- **Open it -- [Tokyo Subway Simulator](https://tokyo-subway-sim-13r.virtualreality602693.chatgpt.site/)** by [@Nameiseuforico](https://x.com/Nameiseuforico). Built to try persistent mode right after launch. [Post](https://x.com/Nameiseuforico/status/2131607966805823801)
- **Open it -- [Beat It Simulated](https://natamai.com/guitar)** by [@_mnat_](https://x.com/_mnat_). Real-time physical simulation of the "Beat It" guitar solo in the browser, tone reverse-engineered from the studio recording. [Post](https://x.com/_mnat_/status/2131961432640258138)
- **Open it -- [BX3D Engine for NES](https://www.bxfoundry.com/bx3d/)** by [@benjedwards](https://x.com/benjedwards). Experimental 3D engine prototype running on original NES hardware (MMC5) with no 3D acceleration. [Post](https://x.com/benjedwards/status/2133306912720486587)
- **Open it -- [Bug Hunt Bench](https://github.com/phuryn/bug-hunt-bench)**. How many known bugs Astra finds across repeated runs, and what each run costs. Repeated runs are the point: one run is an anecdote.
- **Open it -- [Nagi Bench](https://github.com/nagi-studio/nagi-bench)**. Judge two working demos from the same prompt before checking which model made each one.
- **Open it -- [Clocktower](https://github.com/dwarkeshsp/clocktower)**. Astra on both sides of a social deduction game: finding a bluff, and keeping one going.
- **Open it -- [Astra 63 Showcase](https://github.com/nayuengin/astra63-showcase)**. Source for eight browser experiments, including a WebGL particle field and a clock that draws generative art.
- **Open it -- [Debugging a 400 ms glitch](https://flaviocopes.com/gpt-6-3-astra/)** by Flavio Copes. Can Astra spot a UI bug when the key clue is the timing of a sound? A small, checkable test of audio understanding.
- **Open it -- [Word grouping benchmark](https://github.com/lechmazur/nyt-connections)**. Astra on the latest 100 NYT Connections puzzles against its full-archive performance.
- **Watch it -- [A game inside Turing Complete](https://x.com/Angaisb_/status/2131833622932156424)** by [@Angaisb_](https://x.com/Angaisb_). Zoom out from a block game to the custom 32-bit processor running it.
- **Watch it -- [Shared storage for agents](https://x.com/davis7/status/2131669907888832810)** by [@davis7](https://x.com/davis7). Agents on different machines sharing files and web apps through a searchable home server.

## Film, music and audio/video understanding

- **Open it -- [Parkour](https://github.com/petergpt/cpp-3d-styles/tree/main/films/parkour)** by [@petergostev](https://x.com/petergostev). A film rendered entirely in C++, source public, so the "100% code" claim can be checked. [Post](https://x.com/petergostev/status/2131487507871322476)
- **Open it -- [Open Water](https://github.com/ivanfioravanti/open-water-webgpu)** by [@ivanfioravanti](https://x.com/ivanfioravanti). A 101-second real-time WebGPU film following a humpback past a reef and a shipwreck, with source. [Post](https://x.com/ivanfioravanti/status/2132211056885788833)
- **Watch it -- [Dawnbreak](https://x.com/JasonWahr/status/2131754568598114600)** by [@JasonWahr](https://x.com/JasonWahr). Creator-reported: an 11-hour Codex session from Blender renders to a 90-second sci-fi film.
- **Watch it -- [LEGO patent explainer](https://x.com/cshapiro/status/2131853995526504647)** by [@cshapiro](https://x.com/cshapiro). A patent PDF turned into a narrated animation of bricks snapping together.
- **Watch it -- [String quartet transcription](https://x.com/aug5thmusic/status/2131838663755801084)** by [@aug5thmusic](https://x.com/aug5thmusic). A Mendelssohn score next to the notes Astra transcribed from a recording. The side-by-side format is what makes this checkable.
- **Watch it -- [Little Wing, annotated for guitar](https://x.com/gakonst/status/2131513729556815971)** by [@gakonst](https://x.com/gakonst). A lesson video turned into a play-along with notes highlighted as they are played.
- **Watch it -- [Messi goal breakdown](https://x.com/TheMoustafa_/status/2131471102853722370)** by [@TheMoustafa_](https://x.com/TheMoustafa_). Match footage turned into an annotated explainer with arrows and voiceover.
- **Watch it -- [14 wild demos, posted by the people who built them](https://www.youtube.com/watch?v=GP4hzIuHsWw)** (YouTube). A launch-week compilation that credits each poster and quotes claims as claims. Good orientation, not verification.
- **Watch it -- [OpenAI's community showcase](https://www.instagram.com/p/Dg-L5bdG2z8/)** (Instagram, @openai). Sixteen slides of user creations, selected by OpenAI. Treat as a highlight reel, not a sample.
- **Watch it -- [Creators beyond static images](https://www.threads.com/@vyzual.ai/post/DhDI7voCJyg)** (Threads). A ten-slide carousel across the week's big builds: Night City, Hyderabad, Duskward, a Spider-Man-style browser game and more.

## Claims to verify before believing

These may all be true. None of them can be checked from what has been published so far. They are listed so the gap is visible, not to call anyone a liar.

- **Claim only -- [Four shredded documents from one scan](https://x.com/thijs/status/2132926162313920640)** by [@thijs](https://x.com/thijs). Creator-reported: four P-4 cross-cut shredded documents recovered in 20 minutes from one overhead scan, no prior context. The creator also said the demo video was prompted and took hours to get looking right. No prompt, code, scan details or independent rerun published. [Coverage](https://aifrontierpost.com/articles/gpt-6-3-astra-reconstructs-shredded-documents-20-minutes-dec15/)
- **Claim only -- [16 KiB demoscene demo in raw machine code](https://aifrontierpost.com/articles/gpt-6-3-astra-raw-machine-code-16kib-demoscene-video/)** by Riley Goodside, discussed on r/singularity. Creator-reported: a 16 KiB x86-64 Linux executable written byte by byte with no assembler or compiler, a 524,288-particle renderer and a stereo synth inside, about 40 minutes on Extra High. No binary, repo or hex dump published, so the size and the method rest on the creator's word and the model's self-report.
- **Claim only -- [Reading handwriting from hand and pen movement](https://x.com/skalskip92/status/2132156440534270400)** by [@skalskip92](https://x.com/skalskip92). Part of a family of side-channel demos this week: hidden notes from pen sounds, keystrokes from video, passwords from reflections. In the best-known case the note itself was never shown, so there is nothing to score against.
- **Claim only -- [Ocean simulator with 50,000 species](https://x.com/pter/status/2131511624758669562)** by [@pter](https://x.com/pter). A beautiful video and a very large number. What counts as a species in the sim, and whether 50,000 of them are simulated or listed, is not stated.
- **Watch it, carefully -- [64KiB demo in ARM assembly](https://x.com/0x00B1/status/2131492760255369600)** by [@0x00B1](https://x.com/0x00B1). A tiny-program demo with a named, credible creator. Still video-only in what we found; a published binary would move this to Open it.

What would move a claim up a grade: a playable link, a public repo, the prompt and settings, token or quota numbers, and a failure list. "It took 12 hours" with no artifact is marketing. The same sentence with a repo is a data point.

## Official resources

- [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) -- launch announcement, example tasks and benchmark results. Vendor-reported numbers; read them as such.
- [GPT-6.3 Astra model reference](https://developers.openai.com/api/docs/models/gpt-6.3-astra) -- input formats, context limits and pricing. API: `gpt-6.3-astra`, $8 per 1M input tokens, $40 per 1M output.
- [Persistent reasoning](https://developers.openai.com/api/docs/guides/persistent-reasoning) -- setting up long-running tasks in the Responses API, including criteria for the model to check its own work.
- [Audio understanding](https://developers.openai.com/api/docs/guides/audio-understanding) -- how the API handles background sounds alongside speech.
- [Video understanding](https://developers.openai.com/api/docs/guides/tools-video-understanding) -- frame sampling, and how audio helps locate events a frame can miss.

## Other lists

This list is deliberately small and cross-platform. For volume, these got there first:

- [flowith-ai/awesome-gpt-6.3-astra](https://github.com/flowith-ai/awesome-gpt-6.3-astra) -- about 2,900 things posted on X, with covers, videos and recipes. The biggest index.
- [fengyiqicoder/awesome-gpt-6.3-astra](https://github.com/fengyiqicoder/awesome-gpt-6.3-astra) -- 411 live works and 201 video demos, links checked 2026-12-17. Best for things you can open and play.
- [yamz8/awesome-astra](https://github.com/yamz8/awesome-astra) -- a short curated list with previews, prompts and guides.
- [cnych/awesome-gpt-6.3-astra](https://github.com/cnych/awesome-gpt-6.3-astra) -- bilingual list of works, prompts, tutorials and API examples.
- [JackChen-me/awesome-gpt-6.3-astra-games](https://github.com/JackChen-me/awesome-gpt-6.3-astra-games) -- 255 games, 161 playable, 21 with the creator's prompt.

Discovery credit: many X entries here were first found through the lists above. Descriptions are rewritten, grades and affiliation notes are this list's own.

## Contributing

Open an issue with the project link, or send a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md). The short version:

- Link the original post (X, Reddit, YouTube, Instagram, Threads, GitHub, a blog -- anywhere public).
- Link the artifact if one exists: playable demo, repo, prompt, write-up.
- State the grade you think it earns and why.
- Report time, cost and quota only if the creator stated them. Do not estimate.
- Note creator affiliations if known (OpenAI, fal, a hosting platform they invest in).
- One project per pull request. No rehosted video or artwork; link out.

Machine-readable index: [data/projects.json](data/projects.json). Gallery cards live in [data/gallery.json](data/gallery.json); regenerate previews and the gallery table with `python3 scripts/make_gallery.py`. Link check: `python3 scripts/check_links.py`.

## License

The list itself is [CC0-1.0](LICENSE). Linked projects, posts and videos belong to their creators. This is an independent community list, not affiliated with OpenAI.
