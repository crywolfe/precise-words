# Design

## Layout

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Bento grid | Cards of different sizes packed into one rectangular grid. | Make the features look modern | Lay out these five features as a bento grid. Give the largest cell to the one customers ask about most. |
| Hero section | The first screen of a page: headline, one supporting line, main action. | Make the top of the page better | Rebuild the hero section so a first time visitor knows what we do and what to click. One action only. |
| Progressive disclosure | Showing the basics first and the rest on request. | There are too many options | This form scares people off. Use progressive disclosure: open with name and email, and ask for the rest once they have started. |
| Breakpoint | A screen width at which the layout changes. | Make it work on phones | Set breakpoints where the content stops fitting. Show me the layout at 360, 768 and 1280 pixels wide. |
| Sticky header | A header that stays in view while the page scrolls. | Keep the menu visible | Add a sticky header that keeps search in reach. It must not cover content on a phone. |

## Spacing and emphasis

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Vertical rhythm | Consistent spacing between stacked elements. | The spacing feels off | Fix the vertical rhythm with one spacing scale. Leave more space above each heading than below it. |
| Focal point | The element the eye reaches first. | Nothing stands out | Give this page one focal point: the price. Quiet everything that competes with it. |
| Proximity | Placing related items close together so they read as a group. | It looks disorganized | Use proximity to group these settings: related fields close together, groups clearly apart. |
| Information density | How much content fits in a given area. | Fit more on the screen | Raise the information density of this table for people who use it all day. Keep every row readable. |
| Optical alignment | Positioning by how things look instead of by their measured edges. | The icon looks off center | Use optical alignment on the play icon so it looks centered in its circle. |

## Type

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Type scale | A fixed set of related font sizes. | The text sizes are random | Define a type scale of five sizes and apply it everywhere. List where each size is used. |
| Line length | The number of characters in a line of text. | It's tiring to read | Limit the line length to about 65 characters and keep the column centered on wide screens. |
| Font pairing | Two typefaces chosen to work together, each with its own role. | Use nicer fonts | Suggest three font pairings for a law firm: one face for headings, one for body text. Free licenses only. |
| Tabular figures | Digits of equal width, so columns of numbers align. | The numbers don't line up | Use tabular figures in the price column and align it to the right. |
| Leading | The space between lines of text, also called line height. | The text looks squashed | Increase the leading on the body text until the lines are easy to follow. Keep the headings tighter. |

## Color and surface

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Contrast ratio | The difference in brightness between text and its background. | The text is hard to see | Check every contrast ratio against WCAG AA, which is 4.5 to 1 for body text. Fix what fails and keep our brand blue. |
| Hairline border | A very thin line that separates areas. | It looks heavy | Replace the boxes and shadows with hairline borders. Keep the groups easy to tell apart. |
| Elevation | Shadow and layering that show which surface sits above another. | Make it pop | Use elevation only for things that float above the page: menus, dialogs and messages. |
| Design tokens | The shared set of style settings, such as brand red or small gap, that every screen draws from. | Make the pages match | Extract design tokens from these three pages. List near duplicates and suggest which to merge. |
| Semantic color | Colors assigned by meaning, such as success, warning and error. | Use better colors for the messages | Define semantic colors for success, warning and error. Add an icon to each so color isn't the only signal. |

## States and motion

| Term | Meaning | Instead of | Try this |
| --- | --- | --- | --- |
| Empty state | The version of a screen that a new or cleared account sees. | The page looks blank at first | New accounts open to a blank dashboard. Design an empty state that gets someone to import their first file. |
| Skeleton screen | Gray placeholder shapes shown while content loads. | It feels slow to load | Add a skeleton screen that matches the final layout, so nothing jumps when the content arrives. |
| Focus state | A visible mark on the control the keyboard has reached. | Make it usable without a mouse | Give every link, button and field a visible focus state. Check the order when I press Tab. |
| Staggered entrance | Items appear one after another with short delays. | Animate the cards | Use a staggered entrance for the cards, played once. Turn it off for people who prefer reduced motion. |
| Microinteraction | A small response to a single action. | Make it feel alive | Add a microinteraction when a task is checked off. Keep it short enough that it never delays the next one. |

## Skip it when

| Term | Skip it when |
| --- | --- |
| Bento grid | The items are equally important or must be read in order. Use a plain grid or a list. |
| Progressive disclosure | The people using it are experts who work with every option daily. |
| Sticky header | The screen is short and the header would take space from the content. |
| Skeleton screen | The content loads almost instantly. The flash is more distracting than the wait. |
| Staggered entrance | People open the page many times a day and would wait for it each time. |
