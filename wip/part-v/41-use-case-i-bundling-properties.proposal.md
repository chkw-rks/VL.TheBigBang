# Chapter 41 — Use Case I: Bundling Properties

**Role:** First applied chapter, organizational case for Records. Build the same field of shapes twice - first with parallel spreads, then with a single Spread of a Record ("Particle"). The side-by-side comparison IS the argument. No new mechanics. Short chapter. No Intro: opens on the hook from ch. 40 ("collect hundreds of them in a Spread").

## Parallel Spreads

In the last chapter you have seen that a Record is a value just like any other, so you can collect as many of them as you like in a Spread - and that is exactly where the first real reason to reach for one lies: bundling properties that belong together, so they travel as one thing through your patch.

Imagine we want to draw a field of circles. Each circle has its own position, its own radius and its own color. There are twenty of them, arranged in a spread.

Without a Record, you would do this with three separate spreads - one for positions, one for radii, one for colors. Each spread has twenty values. You would generate these spreads with the techniques from the chapter about Spread Generators, then iterate over all three at once with ForEach.

The patch below shows this approach. Notice how three separate spreads have to be generated, fed in parallel into a ForEach region, and then drawn together. The Position, Radius and Color of each circle live in three completely different parts of the patch, even though they belong together.

**Patch:** Three Spread Generator chains (Spread<Vector2> positions via grid, Spread<Float> radii, Spread<Color> colors via HSV range), all feeding one ForEach. Inside: Circle drawn at position with radius and color. SkiaRenderer showing twenty circles. Point: visual congestion of three parallel paths.

## A Spread of Records

Now let's rebuild the same field using a single Record that bundles Position, Radius and Color together. We define a Record called Particle with these three properties and generate the twenty positions, radii and colors just like before, but this time they meet only once: a ForEach with Create Particle inside bundles them into twenty Particles, right where they are created. From there on, a single Spread of Particles travels through the patch, and inside the ForEach that draws them, Split hands you each Particle's three properties back.

The result on screen is identical. But look at the patch: from the moment the Particles are created, there is one data stream instead of three, with fewer links crossing the canvas and fewer parallel structures to keep aligned in your head. The relationship between Position, Radius and Color is now structural - they live inside the same Record, so the patch literally cannot mix them up, and when you read it, you don't have to mentally reassemble three parallel spreads into a field of particles.

And if you ever need to add a fourth property, like Rotation, you add it to the Record once and every Particle has it. In the parallel version, that would mean a fourth spread, threaded into the ForEach, with its length matching the other three.

This is what bundling buys you. Related data stays related, in the patch as much as in your head.

**Patch:** A Particle Record (Position, Radius, Color). The same three generators feeding one ForEach with Create Particle inside → Spread<Particle>. A second ForEach: Split Particle → Circle. Same SkiaRenderer, identical output. After creation, one stream instead of three.

## When to Bundle

The honest answer is - almost always, if the values belong together.

A good Record bundles properties that conceptually describe one thing. A Particle has a Position, a Radius and a Color because every single particle has its own. A character in a game has Health, Position and Inventory because each character has its own.

The test is simple. If you find yourself maintaining several parallel spreads where the values at each index belong to the same conceptual thing, those values want to be a Record. Bundle them and the parallel structure disappears.

The opposite case - where you should not bundle - is when the values do not belong to one thing. The current time, the mouse position and the application's frame count are all values, but they do not describe one entity. They describe the global state of the world. Bundling them into a Record would be artificial and would make the patch harder to read, not easier.

## Other Resources

- [The Gray Book on Types](https://thegraybook.vvvv.org/reference/language/types.html)

## Notes
- Uses Particle (Position, Radius, Color) - same name as chapter 42 but static/organizational here. Chapter 42 introduces Update and the dynamic version.
- The side-by-side construction IS the argument. No abstract claims about clean code.
- No new mechanics - purely applied use of chapters 38–40. Matches ch. 28 (Collision) as applied use of ch. 27.
- Proposal: Intro dropped (roadmap, "before chapter 40"); the opening hook picks up ch. 40 "Where a Record Lives". "Why This Is Better" merged into "A Spread of Records" (it repeated one stream / structure / Rotation). The rebuild now shows where the bundling happens: once, at creation, via Create Particle in the generating ForEach.
- Wording ("The honest answer", "Spread<Particle>" in prose etc.) left for the section passes.
