# Chapter 42 — Use Case II: Creating & Destroying Object Instances

**Role:** Second applied chapter, the capability case - the thing Process nodes can't do (create instances at runtime). The Particle arrives here as a Record. Mouse-button trio: left-click creates, right-click destroys, middle-click clears. Dispose introduced softly (forward pointer to chapter 46). The Apply pin pattern recognized. Longest chapter in Part V.

## Layout map

```
y=126     Chapter title (font 22)
y=206     Opening paragraph (full width)
y=~310    COL 1: The Particle   COL 2: A Spread of Particles   COL 3: Left Click: Create  (each + live patch)
y=~900    COL 1: Right Click: Destroy   COL 2: Middle Click: Clear   COL 3: Update Each Frame  (each + live patch)
y=~1500   COL 1: A Note on Dispose   COL 2: Other Resources
```

## Text content

### H1 (font 22, x=92, y=126)
```
42. Use Case II: Creating & Destroying Object Instances
```

### Opening paragraph (font 9, x=92, y=206, width ~1400)
```
The first use case showed that Records make patches cleaner. The second use case shows that Records make patches capable of things they could not do before. In this chapter we will build an interactive application where objects appear and disappear during runtime, in response to user input.

This is something a Process node cannot do. Placing a Process is patching - it is you changing the program, not the program acting on its own. Nothing in your patch's logic can create another Process in response to a mouse click. But a Record is data. You can create a new one any time, drop it into a spread, and it lives there until something removes it. That difference is what makes Records and Classes a different kind of tool from Process nodes.

Throughout the rest of Part V we will keep working with the Particle from chapter 41 - but now we give it real behavior. We add Update (which animates Position) and Draw, and we manage a collection of them that grows and shrinks individually at runtime. In chapter 43 we will meet Classes and see the difference mutability makes. In chapter 44 we will compare the two directly on this very Particle.
```

### COLUMN 1 - The Particle

**H2 (font 15, x=92, y=310):** `The Particle`

**Body (font 9, x=92, y=347):**
```
We define a Record called Particle. For this chapter it has two properties - a Position (Vector2) and a Radius (Float). Position is where the Particle is on screen. Radius is its size for drawing and for hit testing.

We also give it operations. Create makes a new Particle at a starting Position with a chosen Radius. Update contains an LFO fed through a Sine that animates the Position - a gentle oscillation that makes the field feel alive. Draw renders the Particle to a SkiaRenderer as a small circle.

Open the Particle definition in the Patch Explorer to see all of this in one place.
```

**Live element (x=92, y=720):** Particle definition referenced in Patch Explorer. Small inspection patch: Create Particle with two input IOBoxes (Position, Radius) and one output carrying a Particle.

### COLUMN 2 - A Spread of Particles

**H2 (font 15, x=592, y=310):** `A Spread of Particles`

**Body (font 9, x=592, y=347):**
```
A single Particle is not much of an application. We want a collection of them, where the collection can grow and shrink at runtime. We store the collection in a pad - a Spread<Particle> that persists across frames.

This pattern should feel familiar from the chapter about Managing Spreads, where we managed spreads of values that changed over time. The same approach works here, just with our own data type instead of a built-in one. The pad starts empty - Spread<Particle> with zero elements. When you click, we add a new Particle to the spread. When you click on an existing one, we remove it. The spread changes, and the next frame draws what is currently in the spread.
```

**Live element (x=592, y=620):** A pad containing Spread<Particle>, labeled. IOBox showing current count. Initial state empty.

### COLUMN 3 - Left Click: Create

**H2 (font 15, x=1092, y=310):** `Left Click: Create`

**Body (font 9, x=1092, y=347):**
```
When you left-click, we want a new Particle to appear at the mouse position. We use a Mouse node (from the chapter about Mouse Input) to get the click event and the position. On the click trigger, we call Create Particle with that position and a random Radius. Then we Add the new Particle to the spread in the pad.

The pattern is: read the current spread from the pad, add the new Particle to it, store the result back into the pad. This is the same explicit-store pattern we have been using since the chapter about Pads - read, modify, store - applied to our own data type.
```

**Live element (x=1092, y=670):** Mouse node, left button filtered to click. Create Particle fed by mouse position + randomized Radius. Spread read from pad, Particle added via Add, stored back. Counter IOBox.

### MID-LEFT - Right Click: Destroy

**H2 (font 15, x=92, y=900):** `Right Click: Destroy`

**Body (font 9, x=92, y=937):**
```
When you right-click, we want to remove the Particle under the cursor - if there is one. This requires two steps: figure out which Particle the click was inside, then remove it from the spread.

For each Particle in the spread, we check whether the mouse position falls inside it. This uses CircleContainsPoint - the same Hit Test approach from the chapter about Collision. If we find a hit, we get its index in the spread, then use RemoveSliceAt to take it out.

If the click misses all Particles, nothing happens. The spread is unchanged.
```

**Live element (x=92, y=1220):** Right click event. Per-Particle distance check vs Radius. Find index of first hit. RemoveSliceAt, store back. Spread count drops by one on a hit.

### MID-MIDDLE - Middle Click: Clear

**H2 (font 15, x=592, y=900):** `Middle Click: Clear`

**Body (font 9, x=592, y=937):**
```
The simplest of the three. On middle-click, we replace the spread in the pad with an empty spread. All Particles disappear at once.

This is a useful pattern to know: sometimes the right move is not to remove a specific item, but to discard the entire collection and start fresh. In a sketch, in a demo, in any application where you want a quick reset, replacing the spread with an empty one is the cleanest way to do it.
```

**Live element (x=592, y=1140):** Middle click event. Writes empty Spread<Particle> to pad. Count drops to zero, all Particles vanish.

### MID-RIGHT - Update Each Frame

**H2 (font 15, x=1092, y=900):** `Update Each Frame`

**Body (font 9, x=1092, y=937):**
```
The mouse input handles creation and destruction. We also need every Particle to update and draw every frame.

We read the spread from the pad, ForEach over it, and inside the ForEach we call Update Particle (the gentle oscillation from the first column) and then Draw Particle (which renders it to a SkiaRenderer). After the ForEach, we store the updated spread back into the pad. Without the store, the updates would be lost between frames - the spread in the pad would always be the original positions.

This is the explicit-store pattern again. Read, modify each item, store back. The Records have to be put back where they came from for the changes to persist.
```

**Live element (x=1092, y=1240):** Read spread from pad. ForEach: Update Particle → Draw Particle (Skia layer). Updated Particles collected to new spread, stored back. Layers grouped and rendered.

### BOTTOM-LEFT - A Note on Dispose

**H2 (font 15, x=92, y=1500):** `A Note on Dispose`

**Body (font 9, x=92, y=1537):**
```
Records and Classes can have a third reserved-color operation called Dispose. It runs automatically once vvvv determines an instance is no longer in use. In our application, that means a Particle removed from the spread via RemoveSliceAt gets its Dispose called (if defined) once nothing in the patch holds on to it anymore.

This is useful when an object owns something that needs to be cleaned up - a file handle, a network connection, a sound that should fade out. For our simple Particle there is nothing to clean up, so we leave Dispose out for now.

We will come back to Dispose in chapter 46, where we look at it more carefully - including the subtle question of when exactly it fires for Records versus Classes.
```

### BOTTOM-RIGHT - Other Resources

**H3 (font 12, x=1092, y=1500):** `Other Resources`

**Body (font 9, y=1530):** `The Gray Book on Operations`
**Link (font 9 Link, y=1550):** `https://thegraybook.vvvv.org/reference/language/operations.html`

## Notes
- The Particle arrives here as a Record - Records-first commitment holds through chapter 42.
- Mouse-button trio is the centerpiece. Particle is Position+Radius only; Update animates Position via an LFO run through a Sine (stateful node, per-iteration in ForEach).
- Dispose introduced softly, forward-pointed to chapter 46.
- The explicit-store pattern named (not labored) - primes the reader for its disappearance with Classes in chapter 43.
- Apply-pin recognition moved to chapter 40, where the pattern first applies.
