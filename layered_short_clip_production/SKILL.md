# Layered Short Clip Production

## Name the exact layer before revising

- Treat a short removal or change request as ambiguous until you can name the exact element it targets. Words such as commentary, caption and credit can each point at several different layers in the same clip.

- Separate these layers in your own reply before you render anything.
  - The burned-in subtitle text that follows the spoken words
  - The spoken commentary voice over itself
  - The original creator voice and game or scene audio
  - The source credit line shown inside the video
  - Any commentator label line shown under or beside the source credit
  - The large keyword text and effects at the peak moment
  - The post caption or description that sits outside the video file

- Restate the change as one layer removed or changed and the other layers kept. Ask one short question when two layers still fit the request, and wait for the answer before rendering a batch.

- Render one sample clip or one sample frame first when the layout changes or the target layer was ambiguous. Render the rest of the batch only after the sample settles caption position, credit wording, mix balance and effect strength.

- Treat a requested overlay effect as a spec to settle before the full render, not as a style to improvise. Name the exact asset, its size as a share of the frame, its anchor corner or position relative to the subject or facecam, its opacity, how it enters and leaves and over how long, the spoken word or timestamp that triggers it, and its sound effect. When the user supplies a reference image, use that asset with its background removed rather than a lookalike.

- Show a still or a two to three second sample at the effect moment first when size, position or motion was described in words only. An overlay that reads as too big, too small or in the wrong corner is cheap to fix in a sample and expensive after a full render and a correction round.

## Keep every layer separate

- Save the clean footage strip without burned-in text or effects beside the finished clip. A finished composite alone cannot support a clean revision.

- Save the original audio and any SFX/music as separate stems, and a commentary voice over as its own stem when one is requested for a specific draft. Keep stems at the same start offset as the footage so they can be remixed without resyncing by ear.

- Save caption text with its timings, the keyword text with its peak timestamp, the credit wording and the post caption as separate text files. Keep the render script or recipe that combines them.

- Record the mix levels, crop, safe zone positions, effect timings and loudness target in the recipe. A later session should be able to rebuild the same clip from the layers and change one layer only.

- Say plainly before rebuilding when only a composite survives. Name what will degrade, such as effects already burned into the footage, audio that can no longer be ducked separately, or animated text that would return as static text.

## Format and mix for vertical platforms

- Build vertical clips at 1080 by 1920 unless the user asks for another size. Keep captions and credits inside the safe zone, clear of the top title area and the bottom and side controls of Shorts and Reels.

- Joe's default subtitle model, set on 2026-12-15, is white all-caps Poppins ExtraBold at 84 px on a 1080 by 1920 canvas, in two-line phrase blocks targeting 6 to 8 words, with no punctuation, no per-word karaoke or highlight, and no background box. Place the block just below landscape footage in the dark area around 65 to 70 percent of frame height, using top anchor `pos(540,1308)` in the verified example. Keep the source credit as a separate lower layer in the format `yt: Creator Name`. Do not burn hook/title text into the video. The hook sentence belongs only in the post caption. The reusable template, font, and cue-to-ASS generator live in the `autoclip_video` skill.

- Joe's default since 2026-12-15 is no added commentary voice at all. The original creator and game or scene audio carries the whole clip and stays dominant and clear, unless Joe explicitly asks for a voice over on a specific draft.

- Time subtitle cues per word or phrase from the transcript and the audio itself, including the final cues, rather than spacing them evenly across the clip.

- At each verified expression/punchline, add proportionate supporting video effects (punch-in, light shake, brief flash, and/or keyword pop as needed) plus synthesized/royalty-free interlude SFX (whoosh, boom, sting, pop) below the creator's voice. Time effects from the verified moment in the footage, not loudness alone. Keep effects and SFX from covering subtitles or the credit, and do not add slow motion where it would break audio/subtitle sync.

- Build every effect with a ramp, because instant changes are what viewers report as glitches. Ease zoom and punch-in scale over several frames in and out instead of jumping in one frame, fade a flash up and down instead of switching it on and off, and give shake a small amplitude with a smooth in and out envelope instead of raw per-frame offsets.

- Keep scale headroom under any shake or zoom so the frame edges stay covered, with no blur strip or exposed border at any edge. Anchor the zoom so the facecam and the subject stay inside the frame at maximum scale, and check the background for colour pumping behind the effect.

- Recompute every later subtitle cue and effect timestamp after any segment that changes time, such as a slow motion echo, a repeated frame or a trimmed pause. Cues carried over from the source timing drift late by the length of the inserted segment, and the final cues are where the drift shows most.

- Keep transition and countdown cards static and full frame, with no pan, zoom or crop applied to the card layer. Auto fit card text inside a safe margin, and inspect the last frame of every card as well as its first, because a drifting card clips its text at the screen edge only near the end.

- Never send a draft for approval with a placeholder voice standing in for the agreed intro or announcer voice without labelling it as a placeholder in the delivery message. When the real voice needs a generation approval or credits, ask for that approval before the draft goes out, and check the spliced intro phrases for natural gaps, matched levels and an unclipped final word.

- Normalize loudness to about minus 15 LUFS unless a platform or user target says otherwise, and confirm it with a loudness measurement pass before delivery.

## Plan generated scenes against the credit budget

- Check that the chosen video generator can actually generate on the account and plan available before promising scenes from it. A connected generator on a free plan, or a built-in generator unavailable in the account's region, produces nothing no matter how good the prompt is, so confirm the working route first and name the fallback route in the same message.

- Count the scenes against the generator's credit budget and refresh time before starting. Generate the scenes the story cannot lose first, schedule the rest after the next credit refresh when the budget runs out mid episode, and keep every prompt and the narration script saved so a scene can be regenerated or finished later without rewriting the episode.

- Count a generated scene as done only when the downloaded file exists and plays. A download confirmation message on a phone does not prove the file landed where it can be found, so verify the file itself, its duration and its aspect ratio before assembling, and say plainly which scenes are still missing rather than presenting a partial set as complete.

## Rights and attribution

- Produce publishable clips only from footage the user owns, has licensed or has permission to use, with original commentary or another clear basis for the use. Research and cut plans for other footage stay separate from a publishable file.

- Keep the source credit inside the video when that is the agreed attribution. Treat the post caption as a separate layer, so a request about source wording there never silently removes the in-video credit.

- Never remove a credit or label in order to disguise where footage came from. When a label line is removed at the user's request, keep the source credit itself visible.

## Deliver a batch without surprises

- Give each batch and each revision its own folder or versioned filenames. Never overwrite the version the user last approved, so a wrong revision can be rolled back at once.

- For Joe's Facebook clipping automation, the default posting slots are **09:00 and 17:00 WIB**. Post an approved draft at the next 09:00 or 17:00 slot according to the queue and Joe's approval. Drafting-first still applies, so never schedule or post an unapproved draft.

- Report progress during a long batch with how many clips are done out of how many. Do not wait for the user to ask where the report is.

- Run a full decode pass over the finished file and confirm it completes without errors, then check resolution, duration and that the audio and video stream durations match. A file that only probes correctly can still stutter or fail to play.

- Inspect extracted frames from before, during and after every effect and transition, plus the first and last seconds. Look specifically for stepped or jumping zoom, a cropped facecam, an exposed or blurred frame edge, an oversized overlay, subtitle flicker at cue changes, and text overlapping the credit. Checking only the start, the peak and the credit frame misses the frames where effects actually break.

- Check subtitle timing against the spoken words at the first cue, at the peak and at the final cue. The final cue should start with its words and clear shortly after the last word, not linger seconds past it or arrive seconds late.

- Send a lightweight preview for correction, around 720p and encoded with faststart so playback can begin before the whole file downloads, and keep the full resolution master for posting. Label which file is which. A master in the tens of megabytes can stall in chat preview even when the file itself is fine, so do not make the user discover that.

- Call a draft clean, verified or glitch free only when the decode pass, the effect frames and the subtitle checks above were actually done, and name the moments checked. When the user still reports a glitch, pin down its timestamp and inspect that segment frame by frame to find the cause before re-rendering, instead of smoothing everything and hoping.

- State any limitation you found, such as a credit that is still faintly visible or an effect timed from narration rather than a checked frame.

- Keep a short improvement note per batch that names the one thing that got better than the previous batch. Change one main variable at a time so the user can tell what helped.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Compare two versions of the same peak moment when effect strength or SFX level is in doubt. Seeing and hearing both is faster than describing levels in words.
