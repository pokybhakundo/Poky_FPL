# Poky FPL redesign experiments

Recommended direction: **Royal Broadcast**. It extends the purple-and-gold award reference into navigation, standings, competition cards, the champions wall, rulebook and dialogs. Royal Broadcast is now the default production theme in `docs/index.html`, with its styles in `docs/royal-broadcast.css`. The other concepts remain available in the Design Lab.

## Try the designs

Run `python3 tools/preview_designs.py` from the repository root, then open <http://127.0.0.1:8765/design-lab.html>.

Use the three concept buttons to change the entire preview without resetting the current page. Desktop uses the available width; Tablet and Mobile constrain the preview to 768px and 390px. A narrow browser window can constrain it further.

| Concept | Direction | Main tradeoff |
| --- | --- | --- |
| Royal Broadcast | Pale lavender canvas, purple award banner, gold accents, strong numeric hierarchy | Most aligned with the supplied award reference; needs careful restraint around decoration |
| Matchday Dark | Charcoal and mint, desktop side navigation, compact scores | Best for frequent standings checks; less celebratory |
| Clubhouse Light | Ivory and forest green, editorial headings, open tables | Most relaxed for reading; less like a sports broadcast |

## Recommended whole-site structure

For the chosen design, the next implementation should group navigation into Home, Rankings, Competitions, Champions and Rules. Put weekly/monthly awards, King of the Ring, knockout and Captain's Crown beneath Competitions. Keep the same five groups in the mobile navigation.

Use one token system for colors, type, spacing and borders; keep readable table text at 13–15px; preserve tabular score numerals; keep long standings in a contained scroll area. Reserve gold for winners and achievements. Keep motion limited to navigation feedback and state changes, with a reduced-motion fallback.

## Browser checks performed

- Opened all nine main pages in all three concepts: 27 checks, each populated or showing its intended empty state, with no horizontal overflow in the active desktop panel.
- Checked Home for each concept at tablet (766px content), mobile (388px content) and narrow (310px content) widths. No body or Home overflow was observed.
- Confirmed rankings sort: the first row changed from GW-points leader Subigya Shah to rank-one Samir Gyawali after selecting Rank.
- Opened the Captain's Crown manager dialog and verified the saved per-gameweek captain details.
- Opened mobile navigation, selected Rankings, and verified the menu closed and the rankings panel became active.
- Inspected screenshots of all three desktop concepts and the mobile layout.
- Corrected a Bootstrap row-gutter overflow and improved the Matchday live badge contrast during testing.
- No JavaScript warnings or errors were returned by the browser console check. This is not a full accessibility or performance certification.

The saved local standings and manager-insights feeds cover different gameweeks. The preview uses those snapshots as-is. No populated knockout bracket snapshot exists locally, so only its navigation and empty state could be checked. Existing poster image artwork and charts remain supplied by the current site.

Detailed observations: `browser-checks.json`. Screenshots: `royal-broadcast-preview.jpg`, `matchday-dark-preview.jpg`, `clubhouse-light-preview.jpg`.

## Skills and optional plugins

Already available: `redesign-existing-projects` for the audit and incremental styling, `frontend-ui-engineering` for implementation, and `web-design-guidelines` for accessibility and interaction review. The installed `design-taste-frontend` explicitly excludes dense dashboards and data tables, so it should only guide suitable editorial surfaces here.

Optional connections: Mobbin for reference screens and flows; Figma for a shared editable design and review process. These previews run without either connection.

## Applied-theme verification

Royal Broadcast is applied to the project, independently of the Design Lab. Nine main pages rendered without horizontal panel overflow on desktop. Home was checked at 320px, 768px, 1024px and 1440px. Rankings use a contained horizontal scroll area on narrow screens.

Verified keyboard tab navigation, ranking sorting, Classic/H2H switching, manager profiles, captaincy details, mobile menu navigation, captain-picks pie charts and ownership bar charts. Chart labels now read the theme colors; the narrow chart sizing was corrected so the 320px dialog has equal client and scroll widths. The browser console check returned no warnings or errors.

Applied screenshots and observations: `royal-broadcast-applied.jpg`, `royal-broadcast-mobile-applied.jpg`, `royal-broadcast-mobile-chart-applied.jpg` and `royal-broadcast-applied-checks.json`. The populated knockout bracket remains unverified because no corresponding local snapshot exists.
