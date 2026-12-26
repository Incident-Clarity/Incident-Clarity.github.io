---
title: "Generating SVG Backgrounds for Hugo Using Blood"
date: 2026-12-26T15:00:00+05:30
url: /blood-svg-generator/
categories:
  - Linux
  - Notes
tags:
  - Blood
  - Hugo
  - SVG
draft: false
author: aayan
showTableOfContents: true
showReadingTime: true
showWordCount: true
showSummary: true
summary: "Generating SVG images using Blood and using them as backgrounds on Incident Clarity."
---

## Blood and SVG

If you are using the dark theme, click on the sun icon at the top of this page. You should now see a drop of blood in place of the sun. Click on it :)

The background changed, right? If you already see the red drop in the background, you are on Cyber Blood.

![Cyber Blood artwork used on Incident Clarity](/art/cyber-blood.svg)

Now, right click on the image above and open it in a new tab. Save the image and open it using a text editor.

**What do you see?**

```xml
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 640 400' fill='none' stroke='#ff415e'>
<circle cx='219' cy='13' r='1' opacity='.32'/>
```

These are the first 2 lines of `cyber-blood.svg`.

**SVG** - Scalable Vector Graphics. An XML based image format.

**Blood** - A [programming language](https://blood-lang.org/) used here to generate the SVG files for Incident Clarity.

## Step 1: Creating an SVG File

Let's start with a single dot.

Create a file named `dot.svg` and add the following.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 400">
  <circle cx="320" cy="200" r="20" fill="#ff415e"/>
</svg>
```

Open `dot.svg` in your browser. You should see a red dot in the centre.

- `cx` - X coordinate of the centre of the circle.
- `cy` - Y coordinate of the centre of the circle.
- `r` - Radius of the circle.

Change the value of `cx` from 320 to 100. Save the file and refresh the page.

Which way did the dot move?

Now change `cy` from 200 to 100. The dot moves up. The origin (0, 0) is at the top left.

## Step 2: Generating Multiple Circles Using Blood

Do we have to write the same line 105 times for 105 circles? NO.

Once Blood is installed, check the version using `blood --version`.

**Sample output**

```text
blood 0.0.23 (#304e45c1, store vintage #ce5d0f30)
```

Save the following as `dots.blood`.

```text
namespace tracepoint.dots

pub fn main()
    needs { std.sys.Stdio }
    fails { std.sys.IoError }
{
    let svg = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 640 400' fill='#ff415e'>\n"
    for i in 1..=105 {
        let x = i * 859 % 640
        let y = i * i * 13 % 397
        let r: u64 = if i % 11 == 0 { 2 } else { 1 }
        svg.push("<circle cx='$x' cy='$y' r='$r'/>\n")
    }
    svg.push("</svg>\n")
    std.sys.Stdio.write_out("$svg")?
}
```

```bash
blood run dots.blood > dots.svg
head -n 4 dots.svg
```

**Sample output**

```xml
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 640 400' fill='#ff415e'>
<circle cx='219' cy='13' r='1'/>
<circle cx='438' cy='52' r='1'/>
<circle cx='17' cy='117' r='1'/>
```

### Where did 17 come from?

For the 3rd circle, `i = 3`.

```text
x = 3 * 859 % 640
  = 2577 % 640
  = 17
```

`%` gives us the remainder. This keeps the value of `x` between 0 and 639.

To check the number of circles generated:

```bash
grep -c '<circle ' dots.svg
```

**Output**

```text
105
```

## Step 3: Creating the Ripples Below the Drop

Have a look at the bottom of the image again. The ripples are ellipses with the same centre.

This is the loop used in `tools/art/backgrounds.blood`.

```text
for i in 1..=12 {
    let radius = 34 + i * 21
    let height = 3 + i * 4
    svg.push("<ellipse cx='320' cy='330' rx='$radius' ry='$height' opacity='.46' stroke-width='2'/>\n")
}
```

- `rx` - Horizontal radius.
- `ry` - Vertical radius.

For the first ellipse, `rx = 55` and `ry = 7`. For the last one, `rx = 286` and `ry = 51`.

Change `1..=12` to `1..=3` and check the difference.

## Step 4: Using the Images in Hugo

From the root of the Incident Clarity repository:

```bash
python3 tools/art/generate.py
ls -1 static/art/
```

**Sample output**

```text
cyber-blood.svg
cyber-night.svg
cyber-night2.svg
night.svg
nightfall.svg
```

Why use Python here when the images were generated using Blood?

The Blood program prints all 5 SVG documents one after the other. Redirecting the output to a single file gives us 5 opening and closing `svg` tags in the same file. The Python script checks the output and saves each image separately.

The file `static/art/cyber-blood.svg` can now be accessed at [Incident Clarity/art/cyber-blood.svg](/art/cyber-blood.svg).

To start Hugo with Cyber Blood as the default colour scheme:

```bash
HUGO_PARAMS_COLORSCHEME=cyber-blood hugo server --disableFastRender
```

Open the URL displayed in the terminal in a private window. If you've already selected a theme, your browser remembers it.

### Is Blood required on GitHub Actions?

No. Once the SVG files are generated, Hugo copies them from `static/art/` to `public/art/` during the build.

To verify this locally:

```bash
hugo
diff static/art/cyber-blood.svg public/art/cyber-blood.svg
```

No output? Both files are identical :)
