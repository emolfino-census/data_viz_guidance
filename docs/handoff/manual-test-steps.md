# Manual test steps

These steps repeat the manual spot checks that were run on the live site (https://jjjessah.github.io/data_viz_guidance/) in November and December 2026. They do not make a full Section 508 or WCAG review. A full pass would cover all 11 page files and other screen readers, such as NVDA and VoiceOver on iOS. The steps for a full pass are at the end of this file.

Back to [HANDOFF.md](../../HANDOFF.md). Results from these checks are in [test-results.md](test-results.md).

## How to repeat the spot checks

### VoiceOver (screen reader), on a Mac

1. Open the page in Safari or Chrome.
2. Turn VoiceOver on or off with Command-F5. If that does not work, open System Settings, go to Accessibility, select VoiceOver, and turn it on.
3. Open the rotor with Control-Option-U. Move left or right to the Headings list and down the list to confirm the headings are in order. Safari's rotor lists Headings, Links, Tables, Form Controls, Window Spots, and Landmarks. It does not list Images.
4. Jump to the next graphic with Control-Option-Command-G. VoiceOver should read the chart's alternative text in full. "Image, content empty" is the usual VoiceOver phrasing when an image has no alternative text.
5. To read a data table, press Control-Option-Shift-Down Arrow to enter the table, then use Control-Option and the arrow keys to move cell by cell. Each cell should be read with its column header.
6. Move through the links and confirm each link name makes sense on its own.

### Keyboard only

1. In Chrome, press Tab to move through links, buttons, and form controls.
2. In Safari, Tab skips links unless Safari > Settings > Advanced > "Press Tab to highlight each item on a webpage" is turned on. Turn that setting on, or hold Option and press Tab. Safari was tested with the setting on.
3. Confirm every link, button, fold-out menu, Show Python code section, and the Run accessibility checks button can be reached and used, and that the focus outline stays visible.
4. Confirm the hidden "Skip to main content" link and the home link in the top bar appear when they receive focus.

### 200% zoom

1. In Safari, start at 100% zoom. Press Command-Plus five times. The steps are 115%, 125%, 150%, 175%, and 200%. Safari does not always show the zoom level on the page; Safari > Settings > Websites > Page Zoom lists it.
2. Confirm the page does not scroll sideways. The page tools pane should move below the main content. Data tables and code boxes may scroll inside their own boxes.

### Narrow width (320 and 640 pixels)

1. In Safari, choose Develop > Enter Responsive Design Mode (turn on the Develop menu first in Safari > Settings > Advanced, if needed). In Chrome, open Developer Tools and choose Toggle device toolbar.
2. Set the width to 640 pixels, then to 320 pixels.
3. Confirm the page does not scroll sideways, except for data tables and code boxes that scroll inside their own boxes.

## Banner contrast when the in-browser check flags a color-contrast item to review

axe-core cannot measure contrast for text on a CSS gradient, or for text another element overlaps. On this site that flag is the white site title, the tagline, and the home link in the top bar. A "needs review" result is not a confirmed failure. A person should check the text against the actual banner colors, as follows:

1. On the live page, right-click the site title, the tagline, or the home link in the top bar and choose Inspect (in Chrome) or use Develop > Show Web Inspector (in Safari).
2. In the Styles pane, note the text color (white, `#ffffff`) and the banner background. The banner uses the CSS gradient `linear-gradient(120deg, #155799, #0f6e45)`.
3. Open the WebAIM Contrast Checker at https://webaim.org/resources/contrastchecker/.
4. Enter `#ffffff` as the foreground and `#155799` as the background and read the ratio. Then repeat with `#0f6e45` as the background.
5. Use the lower of the two ratios. That is the lighter end of the gradient and the stricter test. WCAG Level AA requires at least 4.5:1 for normal text and 3:1 for large text (18 point, or 14 point bold). WCAG 2.1 also requires 3:1 for graphics and user interface components.
6. If the text sits over a mid-gradient mix, or if another element overlaps it (as with the home link at the top of the page), also check the lightest background color that actually appears under the text, not only the two end colors.

On November 29, 2026 this check found 7.36:1 on `#155799` and 6.29:1 on `#0f6e45`. Both meet the 4.5:1 normal-text minimum. This confirms only those banner items. It is not a full contrast review of the site.

## Steps for a full screen-reader pass

A full pass covers all 11 page files, listed in [HANDOFF.md](../../HANDOFF.md), with a screen reader on each major platform. It takes longer than the spot checks, and it is the step that comes before calling the pages Section 508 conformant. The Census Bureau's Section 508 program can confirm which assistive technologies it requires. The federal ICT Testing Baseline is at https://ictbaseline.access-board.gov/.

1. For each of the 11 page files, record the date, the browser, the screen reader and its version, and the result of each step below.
2. On Windows, install NVDA (free) and test in Chrome and Firefox. On a Mac, use VoiceOver in Safari. On an iPhone or iPad, turn on VoiceOver in Settings > Accessibility > VoiceOver and test in Safari.
3. Move through the headings and confirm they are in order and describe their sections. In NVDA, press H to move by heading; in VoiceOver on iOS, choose Headings in the rotor and swipe down.
4. Move to each chart image and confirm the screen reader reads alt text that names the chart type, the topic, and the main finding. In NVDA, press G to move by graphic.
5. Open each data table, including tables inside fold-out sections, and confirm that every cell is read with its row and column headers. In NVDA, press T to reach a table and use Control-Alt with the arrow keys to move between cells.
6. Open and close every fold-out section, every Show Python code section, and the Run accessibility checks button, and confirm the screen reader announces each control's name and whether it is open or closed.
7. On the Interactive Chart page, open each HTML dashboard and confirm that the tabs, dropdowns, and data table can be reached and are announced by name.
8. Record each failure with the page, the step, and what was heard. Fix it or open a GitHub issue, and repeat the step after the fix.
