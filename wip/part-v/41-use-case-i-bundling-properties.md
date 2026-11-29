# Chapter 41 — Use Case I: Bundling Properties

**Role:** First applied chapter, organizational case for Records. Build the same field of shapes twice - first with parallel spreads, then with a single Spread of a Record ("Particle"). The side-by-side comparison IS the argument. No new mechanics. Short chapter.

## Layout map

```
y=126     Chapter title (font 22)
y=206     Opening paragraph (full width)
y=~310    The Old Way (full width, live patch: parallel spreads + ForEach)
y=~900    The New Way (full width, live patch: one Spread of Records)
y=~1400   COL 1: Why This Is Better   COL 2: When to Bundle   COL 3: Other Resources
```

## Text content

### H1 (font 22, x=92, y=126)
```
41. Use Case I: Bundling Properties
```

### Opening paragraph (font 9, x=92, y=206, width ~1400)
```
Now that we know how to define a Record and give it properties, let's look at the first real reason you would reach for one. The case is simple but important - bundling related properties together so they travel as one thing through your patch.

In this chapter we will build the same small application twice. First the way you might build it with what you already knew before chapter 40 - using parallel spreads, one for each property. Then we will rebuild it with a single spread of Records. The patches do exactly the same thing, but the second version is dramatically simpler to read, modify and extend.
```

### TOP - The Old Way

**H2 (font 15, x=92, y=310):** `The Old Way: Parallel Spreads`

**Body (font 9, x=92, y=347):**
```
Imagine we want to draw a field of circles. Each circle has its own position, its own radius and its own color. There are twenty of them, arranged in a spread.

Without a Record, you would do this with three separate spreads - one for positions, one for radii, one for colors. Each spread has twenty values. You would generate these spreads with the techniques from the chapter about Spread Generators, then iterate over all three at once with ForEach.

The patch below shows this approach. Notice how three separate spreads have to be generated, fed in parallel into a ForEach region, and then drawn together. The Position, Radius and Color of each circle live in three completely different parts of the patch, even though they belong together.
```

**Live element (x=92, y=720, width ~1400):** Three Spread Generator chains (Spread<Vector2> positions via grid, Spread<Float> radii, Spread<Color> colors via HSV range), all feeding one ForEach. Inside: Circle drawn at position with radius and color. SkiaRenderer showing twenty circles. Point: visual congestion of three parallel paths.

### MID - The New Way

**H2 (font 15, x=92, y=900):** `The New Way: A Spread of Records`

**Body (font 9, x=92, y=937):**
```
Now let's rebuild the same field using a single Record that bundles Position, Radius and Color together. We define a Record called Particle with these three properties. Then we generate a Spread<Particle> with twenty Particles in it. The ForEach iterates over the spread, and inside it we use Split to read each Particle's three properties at once.

The result on screen is identical. But look at the patch. We have one data stream instead of three. The ForEach takes one input. The relationship between Position, Radius and Color is now structural - they live inside the same Record, so the patch literally cannot mix them up. If you ever need to add a fourth property, like Rotation, you add it to the Record once and every Particle has it.

This is what bundling buys you. Related data stays related, in the patch as much as in your head.
```

**Live element (x=92, y=1220, width ~1400):** A Particle Record (Position, Radius, Color). A generator producing Spread<Particle>. One ForEach. Inside: Split Particle → Circle. Same SkiaRenderer, identical output. The new patch is visibly narrower with fewer crossing lines.

### LOWER LEFT - Why This Is Better

**H2 (font 15, x=92, y=1400):** `Why This Is Better`

**Body (font 9, x=92, y=1437):**
```
The bundled version wins in three ways you can feel directly.

First, the patch is smaller. One data stream instead of three. Fewer links crossing the canvas, fewer parallel structures to keep aligned in your head.

Second, the structure mirrors the meaning. A Particle is one thing, and the patch treats it as one thing. When you read the patch, you do not have to mentally reassemble three parallel spreads into the concept of a "field of particles." The Record does that work for you.

Third, the patch is easier to change. If you want every Particle to also have a Rotation, you add Rotation to the Record once. Every existing patch that uses Particles immediately has access to it. With the parallel-spread version, adding a Rotation means adding a fourth spread, threading it into the ForEach, and making sure its length matches the other three.
```

### LOWER MIDDLE - When to Bundle

**H2 (font 15, x=592, y=1400):** `When to Bundle`

**Body (font 9, x=592, y=1437):**
```
The honest answer is - almost always, if the values belong together.

A good Record bundles properties that conceptually describe one thing. A Particle has a Position, a Radius and a Color because every single particle has its own. A character in a game has Health, Position and Inventory because each character has its own.

The test is simple. If you find yourself maintaining several parallel spreads where the values at each index belong to the same conceptual thing, those values want to be a Record. Bundle them and the parallel structure disappears.

The opposite case - where you should not bundle - is when the values do not belong to one thing. The current time, the mouse position and the application's frame count are all values, but they do not describe one entity. They describe the global state of the world. Bundling them into a Record would be artificial and would make the patch harder to read, not easier.
```

### LOWER RIGHT - Other Resources

**H3 (font 12, x=1092, y=1400):** `Other Resources`

**Body (font 9, y=1430):** `The Gray Book on Types`
**Link (font 9 Link, y=1450):** `https://thegraybook.vvvv.org/reference/language/types.html`

## Notes
- Uses Particle (Position, Radius, Color) - same name as chapter 42 but static/organizational here. Chapter 42 introduces Update and the dynamic version.
- The side-by-side construction IS the argument. No abstract claims about clean code.
- No new mechanics - purely applied use of chapters 38–40. Matches ch. 28 (Collision) as applied use of ch. 27.
