# Making a pop illustrated logo

**English** | [日本語](pop-logo.ja.md)

For a colourful character or sticker-style logo, have an image model draw it. SVG written by an LLM is fine for simple line marks, but characters come out as stacked circles and look machine-made.

This walkthrough uses the free tier of Google Flow and makes a logo for this repo. The Flow steps come from its official help pages ([images](https://support.google.com/flow/answer/16729550?hl=en), [projects](https://support.google.com/flow/answer/16935308?hl=en), [watermark](https://support.google.com/flow/answer/16353333?hl=en)), read on 2026-12-24. I haven't run them signed in, so button positions may differ.

## 1. Pick an odd subject

"A smiling cat" gives you the same logo as everyone else. Use one character doing one specific, slightly strange thing that says what the project does.

For this repo: **a grumpy pigeon with a crayon in its beak, whose tail is an unplugged power cord**. The service is unplugged and it's drawing anyway.

## 2. Set up Flow

1. Open [flow.google.com](https://flow.google.com/) and sign in with a Google account.
2. Open the menu under your profile picture and turn **Visible watermarking** off. The invisible SynthID always stays.
3. Select **+ New project**.
4. In the prompt box, select the model name, then **Image**. Choose **Nano Banana 2.1**, a square ratio if offered, and several outputs per prompt.

Explore with 2.1, which allows 400 images a day without a plan. Save Nano Banana 3, limited to 20 a day, for the final and for background removal.

## 3. Draft

If you have two or three pictures whose line and colour you like, such as old packaging, matchbox labels or your own doodles, drag them into the prompt box. They steer the style better than words do. Don't use a living artist's work or someone else's character.

Paste this. Prompts work best in English.

```text
A logo illustration of a grumpy, slightly overweight pigeon in side view, holding one short fat crayon crosswise in its beak. Its tail is a power cord that curls once and ends in an unplugged two-pin plug.

Style: 1980s Japanese candy sticker, screen printed. Uneven brush-pen outline that swells and thins. Flat colour only, with the colour slightly out of register with the outline.
Colours: outline #1F1B3A, body #5BB8E8, crayon #F2452D, plug #FFC21A. No other colours.
Composition: the whole character, one bold silhouette, a bit lopsided, centred with a wide margin on a plain white background. Must still read at 32 px, so few details.
Expression: one small half-closed eye, unimpressed.

Avoid: gradients, glow, highlights, shading, 3D, perfect symmetry, big sparkling eyes, blush, smile, floating stars or dots, circular badge, text.
```

Then swap the `Style:` line and run it again, so that you compare directions and not just variations:

```text
Style: worn Showa-era matchbox label, two-pass letterpress, thick wobbly outline, ink slightly uneven inside the flat areas.
```

```text
Style: cut-paper collage, shapes cut by hand with scissors, slightly crooked edges, no outline, flat colour.
```

Aim for 20 to 40 drafts and pick one. Reject anything that needs explaining, or that would look the same with the project name changed.

## 4. Refine

1. Hover over the chosen draft and select **More > Add to prompt**.
2. Switch the model to **Nano Banana 3**.
3. Ask for one change at a time:

```text
Keep the drawing exactly as it is. Only make the crayon 30% thicker.
```

```text
Keep the drawing exactly as it is. Remove the small feather lines on the wing.
```

To fix a colour, open the image, select the area, choose **Color** and enter the hex code. Earlier versions stay in the **History** panel.

## 5. Export with a transparent background

1. Open the final image and select the character.
2. Choose **Extract > Remove background > Done**. This uses one Nano Banana 3 image.
3. Hover over the result and select **More > Download**. The free plan offers upscaling to 2K.

## 6. Check it and make the sizes

```bash
scripts/finish_logo.sh ~/Downloads/pigeon.png out/logo
open out/logo-preview.png
```

The script needs ImageMagick. It stops if the background isn't really transparent, which catches a drawn checkerboard. It then trims the image and writes 1024, 512, 256, 64 and 32 px files, plus a preview on white and on GitHub's dark background.

Look at the 32 px version. If you can't tell what it is, go back to step 4 and remove detail. If the outline disappears on dark, ask for this in step 4:

```text
Keep the drawing exactly as it is. Add an even, thick white sticker border around the whole silhouette, on a plain light grey background.
```

## Before you use it

- Run the finished logo through a reverse image search to check that it doesn't resemble an existing one.
- For a logo that has to carry a brand for years, use this result as a brief and pay an illustrator to redraw it.
