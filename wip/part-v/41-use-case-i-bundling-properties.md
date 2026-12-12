# Chapter 41 — Use Case I: Bundling Properties

**Role:** First applied chapter, organizational case for Records. Build the same field of shapes twice - first with one parallel spread per property, then with a Record ("Particle") that bundles them into one value, so from its creation on each Particle's properties travel as one. The side-by-side comparison IS the argument. No new mechanics. Short chapter. No Intro: opens directly on the field of circles.

## Parallel Spreads

Imagine we want to draw a field of twenty circles, each with its own position, its own radius and its own color.

Without a Record, you would do this with three separate spreads - one for positions, one for radii, one for colors. Each spread has twenty values. You would generate these spreads with the techniques from the chapter about Spread Generators, then iterate over all three at once with ForEach.

The patch below shows this approach. Notice how three separate spreads have to be generated, fed in parallel into a ForEach region, and then drawn together. The Position, Radius and Color of each circle live in three completely different parts of the patch, even though they belong together.

**Patch:** Three Spread Generator chains (Spread<Vector2> positions via grid, Spread<Float> radii, Spread<Color> colors via HSV range), all feeding one ForEach. Inside: Circle drawn at position with radius and color. SkiaRenderer showing twenty circles. Point: visual congestion of three parallel paths.

## One Particle

Now let's rebuild the same field with a Record called Particle, which bundles Position, Radius and Color into one value. The twenty positions, radii and colors are generated just like before, but this time they meet only once: a ForEach with Create Particle inside bundles them into twenty Particles, right where they are created. From there on, each Particle carries its own Position, Radius and Color wherever it goes, and inside the ForEach that draws them, Split hands you the three back.

The result on screen is identical. But look at the patch: from the moment a Particle is created, its Position, Radius and Color travel together as one, with fewer links crossing the canvas and nothing left to keep aligned in your head. The relationship between them is now structural, since they live inside the same Record, so the patch literally cannot mix them up, and when you read it, you see Particles instead of three lists of values you have to put back together.

And if you ever need to add a fourth property, like Rotation, you add it to the Record once and every Particle has it. In the parallel version, that would mean a fourth spread, threaded into the ForEach, with its length matching the other three.

This is what bundling buys you. Related data stays related, in the patch as much as in your head.

**Patch:** A Particle Record (Position, Radius, Color). The same three generators feeding one ForEach with Create Particle inside, collecting the Particles. A second ForEach: Split Particle → Circle. Same SkiaRenderer, identical output. Point: from creation on, Position, Radius and Color travel as one Particle.

## When to Bundle

The honest answer is - almost always, if the values belong together.

A good Record bundles properties that conceptually describe one thing. A Particle has a Position, a Radius and a Color because every single particle has its own. A character in a game has Health, Position and Inventory because each character has its own.

The test is simple. If you find yourself maintaining several parallel spreads where the values at each index belong to the same conceptual thing, those values want to be a Record. Bundle them and the parallel structure disappears.

The opposite case - where you should not bundle - is when the values do not belong to one thing. The current time, the mouse position and the application's frame count are all values, but they do not describe one entity. They describe the global state of the world. Bundling them into a Record would be artificial and would make the patch harder to read, not easier.

## Other Resources

- [The Gray Book on Types](https://thegraybook.vvvv.org/reference/language/types.html)

## Notes
- Framing (chk): the payoff is that the values travel as one entity, the Particle. Collecting Particles in a Spread is only the next step, never the argument ("one Spread instead of three" dropped).
- Opens directly on the example, no hook: the ch. 40 Intro already names this use case ("bundling values that belong together, so they travel through your patch as one"), and the old hook tied bundling to "collect them in a Spread".
- Structure: no Intro (roadmap, "before chapter 40"); "Why This Is Better" merged into "One Particle" (it repeated structure / Rotation). The rebuild shows where the bundling happens: once, at creation, via Create Particle in the generating ForEach.
- Uses Particle (Position, Radius, Color) - same name as chapter 42 but static/organizational here. Chapter 42 introduces Update and the dynamic version.
- The side-by-side construction IS the argument. No abstract claims about clean code.
- No new mechanics - purely applied use of chapters 38–40. Matches ch. 28 (Collision) as applied use of ch. 27.
- Wording ("The honest answer", dashes etc.) left for the section passes.
