# Chapter 41 — Use Case I: Bundling Properties

**Role:** First applied chapter, organizational case for Records. Build the same field of shapes twice - first with parallel spreads, then with a single Spread of a Record ("Particle"). The side-by-side comparison IS the argument. No new mechanics. Short chapter.

## Intro

Now that we know how to define a Record and give it properties, let's look at the first real reason you would reach for one. The case is simple but important - bundling related properties together so they travel as one thing through your patch.

In this chapter we will build the same small application twice. First the way you might build it with what you already knew before chapter 40 - using parallel spreads, one for each property. Then we will rebuild it with a single spread of Records. The patches do exactly the same thing, but the second version is dramatically simpler to read, modify and extend.

## The Old Way: Parallel Spreads

Imagine we want to draw a field of circles. Each circle has its own position, its own radius and its own color. There are twenty of them, arranged in a spread.

Without a Record, you would do this with three separate spreads - one for positions, one for radii, one for colors. Each spread has twenty values. You would generate these spreads with the techniques from the chapter about Spread Generators, then iterate over all three at once with ForEach.

The patch below shows this approach. Notice how three separate spreads have to be generated, fed in parallel into a ForEach region, and then drawn together. The Position, Radius and Color of each circle live in three completely different parts of the patch, even though they belong together.

**Patch:** Three Spread Generator chains (Spread<Vector2> positions via grid, Spread<Float> radii, Spread<Color> colors via HSV range), all feeding one ForEach. Inside: Circle drawn at position with radius and color. SkiaRenderer showing twenty circles. Point: visual congestion of three parallel paths.

## The New Way: A Spread of Records

Now let's rebuild the same field using a single Record that bundles Position, Radius and Color together. We define a Record called Particle with these three properties. Then we generate a Spread<Particle> with twenty Particles in it. The ForEach iterates over the spread, and inside it we use Split to read each Particle's three properties at once.

The result on screen is identical. But look at the patch. We have one data stream instead of three. The ForEach takes one input. The relationship between Position, Radius and Color is now structural - they live inside the same Record, so the patch literally cannot mix them up. If you ever need to add a fourth property, like Rotation, you add it to the Record once and every Particle has it.

This is what bundling buys you. Related data stays related, in the patch as much as in your head.

**Patch:** A Particle Record (Position, Radius, Color). A generator producing Spread<Particle>. One ForEach. Inside: Split Particle → Circle. Same SkiaRenderer, identical output. The new patch is visibly narrower with fewer crossing lines.

## Why This Is Better

The bundled version wins in three ways you can feel directly.

First, the patch is smaller. One data stream instead of three. Fewer links crossing the canvas, fewer parallel structures to keep aligned in your head.

Second, the structure mirrors the meaning. A Particle is one thing, and the patch treats it as one thing. When you read the patch, you do not have to mentally reassemble three parallel spreads into the concept of a "field of particles." The Record does that work for you.

Third, the patch is easier to change. If you want every Particle to also have a Rotation, you add Rotation to the Record once. Every existing patch that uses Particles immediately has access to it. With the parallel-spread version, adding a Rotation means adding a fourth spread, threading it into the ForEach, and making sure its length matches the other three.

## When to Bundle

The honest answer is - almost always, if the values belong together.

A good Record bundles properties that conceptually describe one thing. A Particle has a Position, a Radius and a Color because every single particle has its own. A character in a game has Health, Position and Inventory because each character has its own.

The test is simple. If you find yourself maintaining several parallel spreads where the values at each index belong to the same conceptual thing, those values want to be a Record. Bundle them and the parallel structure disappears.

The opposite case - where you should not bundle - is when the values do not belong to one thing. The current time, the mouse position and the application's frame count are all values, but they do not describe one entity. They describe the global state of the world. Bundling them into a Record would be artificial and would make the patch harder to read, not easier.

## Other Resources

- [The Gray Book on Types](https://thegraybook.vvvv.org/reference/language/types.html)

## Notes
- Pending: structure proposal in `41-use-case-i-bundling-properties.proposal.md` (no Intro, "Why This Is Better" merged, bundling at creation shown). Not decided yet - pick up here, then delete the proposal file.
- Uses Particle (Position, Radius, Color) - same name as chapter 42 but static/organizational here. Chapter 42 introduces Update and the dynamic version.
- The side-by-side construction IS the argument. No abstract claims about clean code.
- No new mechanics - purely applied use of chapters 38–40. Matches ch. 28 (Collision) as applied use of ch. 27.
