---
name: retrieve-brand-assets
description: "Finds the right logo, icon, image or font for a specific use from your brand files. Use for \"which logo do I use,\" \"get me the logo for a dark background,\" or picking brand assets for a deck, site or print piece."
---

# Find the approved brand asset

Find the existing approved asset for the requested placement, down to its particular variant and usage rights. Creating a new logo or rebuilding a missing master is a different job.

## You'll need

- **Your asset files** or the list of what's in them.
- **Where it's going.** Website, slide, print, email.
- **The background color** and the size it'll appear at.
- **Who will see it.** Internal or public.

## Steps

1. Filter by what it is (logo, icon, image), where it's going, permission, version and light or dark.
2. Open the actual file when you can. Check its type and dimensions.
3. Make sure it's readable at the size it'll be used.
4. If it carries information, write alt text. If it's decorative, say so.
5. If two versions conflict, show the difference and ask the owner.

## Rank candidates by permitted use

Filter by owner approval, publication rights, territory and term where applicable, channel, colorway and background, format, target dimensions and effective resolution. Compare versions using the released manifest or owner decision. A newer filename or more recent download does not establish approval. Verify that an SVG is a true vector at the needed placement or discloses embedded rasters. A slide font installed locally does not establish embedding or redistribution rights.

Return one selected master or an explicit “no approved match.” Record the exact supplied path or link, asset ID/release if available, rights evidence and locator, actual checks, and reason for eliminating the closest alternative. Separate files opened and rendered from manifest-only candidates. If access fails, give the exact file or permission required and a labeled temporary fallback appropriate to the channel. Never recolor, invent or redistribute a substitute as the approved original.

For a portable print or vendor handoff, inspect the selected original with its dependencies disconnected. A valid SVG may contain an external image, a symbol from another file or text that changes when a font is missing. Read the actual file, identify linked artwork or fonts, and compare the rendered result against the approved variant at the final size. Check one defining feature, such as the two knockouts in an approved monogram. A visible wordmark can hide a missing emblem. If the printer needs a self-contained master and only the logo is licensed, ask the release owner for a flattened or outlined approved export. Do not give the vendor separately licensed dependencies. Record the inspected file, the defining feature and the exact release condition.

## What you get back

A short list: exact file path or link, version, where it's for, any usage limits, and a fallback.

## The trap

The request is "logo for the one-sheet." The obvious pick is `logo-white.svg` because it's used on the website. The website is dark. The one-sheet is white. The logo disappears. Check the background.

## Check it

- For files you opened, confirm the exact variant and path. For a manifest-only selection, give the listed path, say what remains unverified, and identify who can supply it.
- Check visibility on the target background when the actual file is available.
- Nothing internal-only goes into a public piece.

Check a print-use request against [the manifest-only booth-sign case](examples/practice.md).

## Try it on your work

The intended placement, background and available asset folder or file inventory, including usage notes if known.

> Find the approved asset for this use. Give me the exact file and version, the evidence for using it and any missing permission or specification.

**Get the download.** On GitHub, keep the branch or commit shown for this file. Open `CATALOG.md` in the repository’s file tree and download `retrieve-brand-assets.zip`. If someone sent you the ZIP, open its `SETUP.md` for the first run. For a company release, use `company/DEPLOY.md` in your private repository.
