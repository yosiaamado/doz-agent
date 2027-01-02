# App screens with character

Read this before building a **product or service screen**: a list or file manager, a detail or tracking screen, a mobile task screen. `SKILL.md` keeps it correct and calm; this adds what makes it look designed for its subject instead of like a clean wireframe. The `DESIGN.md` or existing system still wins.

## 1. Choose the accent from the subject

Framework blue (`#2563EB` and neighbours) on white is the look of a screen nobody decided on. Take the accent from the brand, the subject or the mood in the thesis, then tint the neutrals slightly toward it. Blue is fine when that reasoning leads to blue.

## 2. Draw the things the screen is about

Text in rows is the fallback. Give each kind of object a form the eye finds before reading:

- **Files and folders:** a folder icon that differs open and closed; a file icon whose color and shape follow the type (sheet, document, image, PDF). The extension as grey text is not an icon.
- **People:** photo or initials avatar; a group as overlapping avatars with `+3`.
- **Places and things:** a map with depth (buildings, water, road names, a route with an outline and the travelled part muted), a product photo, a small drawing of the vehicle. Icons come from one set; no emoji.

The object the screen is about gets the most area and the most detail. Everything around it gets quieter to pay for that.

## 3. Mobile task screen

One sheet over the main object, read from top to bottom:

1. **The answer**, the largest text on the screen, in words that follow the state: "3 min away" → "Almost there" → "Rizky is outside".
2. **What confirms it:** who, which vehicle, the plate.
3. **One wide primary action in thumb reach**, with at most one icon-sized companion beside it. Three equal buttons in a row mean nobody chose.

Everything else (share, cancel, help) moves to the top bar or a `⋯` menu, and cancel keeps its distance from the primary. The primary changes with the state: Message on the way, "I'm coming down" at the door. At most three type sizes in the sheet.

## 4. Lists, trees and selection

- **Tree:** a thin connector line runs from an open folder to its children and turns a corner at each one, ending at its icon also where a child has no arrow. The current folder gets the tint; its open parents get stronger text.
- **Selection:** ticked checkbox, tinted row **and** an accent bar on its left edge (`aria-selected`). A dark action bar rises at the bottom of the list with the count, the actions, and Clear; `Escape` clears too.
- **Hover** lifts the one thing a click will do ("Open"), and the same control is there on focus and on touch.

## 5. Let the control answer

- **Name a button after the next step:** Start → Mark ready → Serve. The item then moves visibly to where it now belongs.
- **The clicked button confirms first:** "Send to kitchen" becomes a green "Sent" with its tick, and the follow-up ("Track order") appears beside it. A toast is for results that land somewhere else on screen.

## 6. Look at it

Take a screenshot of the first state and of one with something selected or open. Fix what is visibly off: lines that stop short, headers not above their values, text sitting higher than its row, a card that grows. Then squint. One thing stands out, you can tell what the product is about with the text blurred, and the accent appears in two or three places. If it could be any product, go back to §1 and §2.

## Sources

Observed 2027-01-01 in reels by [ux.kia](https://www.instagram.com/ux.kia/reel/Dhh0LMgA34a/) (tracking screen), [tusher_66](https://www.instagram.com/tusher_66/reel/Dhn3VKSBAyx/) (tree, selection, feedback) and [asib469632](https://www.instagram.com/asib469632/reel/Dhkk1hiz7uL/) (buttons that confirm). Patterns only, nothing copied.
