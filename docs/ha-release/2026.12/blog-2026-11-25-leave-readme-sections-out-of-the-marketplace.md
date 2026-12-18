# Leave part of your README out of the Marketplace

Fetched from https://contributors.home-assistant.io/blog/2026/11/25/leave-readme-sections-out-of-the-marketplace/
Copyright (c) Home Assistant contributors. home-assistant/contributors.home-assistant.io publishes no licence; this copy is kept for reference and attribution only.
Modified: converted from HTML to plain text by `scripts/fetch_ha_sources.py`. It keeps the article body and loses everything the markup carried — navigation and chrome, link targets, image alt text, table and list structure, and code formatting. No wording has been changed, added or reordered.

Blog

Leave part of your README out of the Marketplace

Aidan TimsonNovember 25, 2026·1 min read

Marketplace

Your README does two jobs. On GitHub, it's where people find your repository, so it tells them how to install it, often with a My link badge or an install badge. In the Marketplace, it's shown on the page of your repository, right below an install button. There, those installation steps are in the way.

From Home Assistant 2026.12, one README can do both. Put the parts that are only for GitHub between two HTML comments, and the Marketplace leaves them out:

README.mdMarkdown

# 3D printer dashboard

Keep an eye on every print: progress, temperatures, and the camera...

<!-- ha-marketplace:exclude-start -->
## Installation

Add this repository in the Marketplace, or install it through HACS.
<!-- ha-marketplace:exclude-end -->

...

## Configuration

...

GitHub doesn't show HTML comments, so there your README reads as before.

The details

A section runs from the start marker to the next end marker. Without an end marker, it runs to the end of the README.

The spaces inside the markers are optional, so <!--ha-marketplace:exclude-start--> works too.

Markers inside a code block or inline code are text, not markers. That way, a template README can show them as an example.

You can mark as many sections as you like.

When it works

Starting with Home Assistant 2026.12 and its beta, the Marketplace leaves the marked sections out. Older versions show the whole README, as they do today, so you can add the markers now.

Read more

Leave part of your README out of the Marketplace: the reference, next to everything else your repository needs.

The change in the frontend: how the Marketplace finds the markers.
