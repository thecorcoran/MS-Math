# The River: how a plate is made

Settled with Jon on Plate 76 (Grade 7), December 1, 2026.

## What a plate is
- One idea, asked as a plain question in the title.
- A plate is one idea, not one day. A family stays on it as long as it takes. There are no minutes, scores, or due dates on the page.
- Fewer problems, each worth doing. Extra practice lives on the practice plates, by choice.
- Real things only: the shed, the kitchen, the garden, the road. No invented disasters, no aerospace, no "laws" or "theorems" named by us.
- Standards alignment lives in a separate document and never shapes a plate.

## Front (read, see, try)
- Left column: **Today** (a few plain sentences), a **primary source** if a real one exists (quoted from a public-domain translation, cited, then said in plain words), and a **Worked example**.
- At the end of **Today**, one line in italics, *In general:*, states the plate's rule in symbols where it has one (the charter's fourth stage, the abstract invariant).
- Middle column: **Your turn**. One or two problems of the same kind as the worked example, with open space beside it, so a child can look back while working.
- Right column: a real setting (**At the shed**, **In the kitchen**, ...) with questions answered in words, then **To think about**: one question for the table, said out loud.
- Problem 5 is always a **Look back**: a short problem from 20 to 60 plates earlier, labeled with its decad and plate (the charter's cold retrieval). Decad I looks back to earlier-grade arithmetic; Decad II to Decad I.
- Each problem appears in exactly one place.

## Back (work)
- The back fits the work of the plate: a printed grid for a sieve, timelines for cycles, squared paper for tiling. When nothing special is needed, it is six boxes.
- Boxes, one per problem, each holding the whole problem at the top and open space below. No lines or grids: the space is for drawings, arcs, guesses, and notes.
- Box 10 is always **why it must be true**: a question that asks why the plate's rule holds, answered in words or a drawing. On plate 10 of a decad it asks why a rule from the whole decad holds.
- The last box is the child's own: make up a problem of the day's kind. (Plates X.1 and X.8 give that box to the child's own season record instead.)

## Type and print
- 17 x 11 landscape, two-sided. Margins: left and right at least 0.5 in, top at least 0.47 in, bottom at least 0.85 in (the charter's gripper margins); check.py fails any page with ink below 10.15 in. Palatino, nothing smaller than 12 pt, including the numbers in fractions and exponents (both set full size), headings, and labels on drawings.
- Plain headings only. Answers appear only in the answer key, which has the same layout with answers printed in the spaces; drawings in the key are true size when the problem asks for a measured drawing.

## Set aside for the puzzle shelf
- Casting out nines (the old bookkeeper's check; Fibonacci, *Liber Abaci*, 1202). Moved from Grade 6, Decad III.
- Saved for Decad VII (equations): Robert Recorde's 1557 reason for the equals sign, from *The Whetstone of Witte*.

## Changes to the old sequence
- Grade 6, Decad VIII: the old ten plates of inequalities are replaced by numbers below zero and the four-quadrant coordinate plane. Flipping an inequality when dividing by a negative moves to Grade 7, after negative numbers.

## Where the plates depart from the 2026 charter (to be written into the charter)
- Two-sided plates (front: read and try; back: work) instead of one side with no page turns.
- A plate is one idea, not one day; there is no pace on the page.
- Bordered boxes and squared paper on the back instead of unbordered dot grids; no fixed thinking field.
- Plate 10 of each decad is one real job using every tool, closed by a why-question, rather than a separate axiomatic review plate.

## Grades 9–12 (from December 2, 2026)
- Proof plates: the back carries a two-column proof panel (`\proofpanel`), "What we say" | "Why". The key fills each row. Every reason is a definition, postulate, common notion, or earlier proposition.
- On a proposition plate, the *In general* line is the proposition itself, in symbols where it has them.
- Euclid is quoted from Heath (1908), public domain; Proclus is described in our own words.

## From Grade 10, Decad VI on (Dec 3)

**History does work.** A person appears on a plate because of a problem they had. Each Today opens with the need, then the one who met it. Test: could a student ask "why is this here?" and find the answer on the page? If a name or date could be cut without loss, cut it or give it its problem.

**Every decad has four parts:**
1. An opening sheet (two sides). Front: Who was stuck, What they had, What had to be built, Where it led, Pacing, This decad (the ten plate titles), and one question to keep. Back: "The river so far", a timeline of the people met so far, each with what they handed on and a line saying why each is there, and a "You are here" box.
2. The ten plates, as before.
3. A practice sheet (two sides, 28 short problems) for the skills that need repetition. Answers in the key edition.
4. Teacher's notes (US letter): the decad's purpose, pacing, what to have on hand, common stumbles; then, for every plate, the point, what to watch for, and worked steps for all eleven problems, including what a proof answer must contain; then the practice problems worked.

**Pacing.** About twenty days a decad; heavier plates are named on the opening sheet. A family may take Grade 10 over a year and a half.

**Review.** Each decad's plates, practice sheet, opening sheet and notes are checked by a separate reviewer before release.

## Print-ready standard (December 22, 2026)

**The parent's book.** The letter-size teacher's notes hold every answer, worked, with its drawing where the problem asks for one, and end each plate with a labeled *To think about.* The 11 x 17 answer key is optional: for the screen, or for laying a true-size drawing over a student's own.

**One drawing, two places.** A key drawing on a `\gbox` goes in `\keygrid{column}{row}{code}`, one unit a square, origin at the grid's lower left. One inside an answer goes in `\kpic[cm per unit]{code}`. The same code goes in the notes in `\gfig{scale}{code}` (squared paper) or `\pfig{scale}{code}` (plain). The notes load `riverfig.sty`, which is made from `riverx.sty`.

**Drawings are computed** from the numbers in the problem, never placed by eye. An open-ended problem gets one sample.

**Layout.** Fractions keep 3.5 pt clear of the lines above and below; grid lines are dark enough for an ordinary printer; plate backs name the decad; planes with small squares number every second line.
