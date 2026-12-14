---
name: visual-parity
description: "Implement or audit an interface against a supplied Figma design, screenshot, approved prototype or existing screen. Use for pixel perfect requests and visual or interaction parity, including migration to real APIs. Skip open-ended redesign."
---

# Visual parity

Follow the supplied reference for the requested scope. Skip inspiration searches and generic redesign workflows including software-ui-design. Report-only requests stop at findings. Never edit the reference to make the diff pass.

## Establish the target

- Use $figma-web for Codex browser requests and when the connector is absent, limited or incomplete. For Figma design-to-code via MCP follow the official figma-design-to-code skill. For a live prototype inspect its actual components and exercise flows. For a still image record what cannot be inferred.
- In the existing acceptance list map each requested route, tab or component to its source version, state, frame dimensions, data and interactions. Preserve existing behavior beyond the reference unless explicitly changed. Separate exact reference sizes from additional responsive checks.
- Match project components, variants, fonts, icons and original assets first. Compare bounds, internal spacing, dividers, text wrapping, weight, line height, fills, strokes and transforms. Check chart geometry with matching values. Never use the reference screenshot as implementation or replace an unavailable icon with a lookalike and claim parity.
- For repeated layouts validate one representative slice before spreading changes. Check affected consumers of shared components. Keep the product interactive and responsive. When porting a prototype preserve approved presentation while tracing each control to real behavior and identifying fixture-only branches.

## Verify each target

1. Render the actual application with the project browser harness. Match viewport, CSS pixel scale, content, locale, clock, theme, scroll and state. Wait for fonts, images and charts to settle, disable transient motion and capture lossless PNG at 1x. Use deterministic test data for appearance, label it and verify integration separately.
2. Compare the whole frame and small critical regions. Use the existing project comparator or the bundled tool below. For independently positioned crops check placement in the full frame too. Never stretch, silently mask, recompress or refresh the expected image from the candidate. If data or scale cannot match, compare measurable properties and identify the unverified areas.
3. Inspect each diff against effective browser geometry and styles. Fix and recapture in scope. Count even a tiny missing icon. Explain verified rasterization differences separately. No global similarity score proves acceptance. Report exact pixel identity only for equal pixels on matched inputs.
4. Exercise applicable interactions including tabs, filters, overlays, validation, keyboard, scrolling, empty and error states. Verify actual requests, persisted results or downloads where required. Opening a route only proves it opened.
5. Record visual, interaction and integration results separately per requirement, size and state. Link reference, actual and diff artifacts locally. Distinguish matched, divergent and unverified. Missing required evidence blocks completion. Keep regression comparisons to previously approved application captures separate from design verification.

## PNG comparison

Run with Python 3 and Pillow in an available environment. Supply a fresh output directory outside the project or its designated artifact location.

```sh
python3 scripts/compare.py reference.png actual.png output-dir
python3 scripts/compare.py reference.png actual.png output-dir/icon --region 100 20 16 16
```

Region arguments are x, y, width and height in both PNGs. Open index.html for side-by-side crops and a difference mask. Exit 0 means identical decoded RGBA pixels, 1 means differences to inspect, 2 means invalid inputs. Inputs must share dimensions and color space. No color profile conversion is performed.
