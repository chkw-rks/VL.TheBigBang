# Chapter 41 — Use Case I: Bundling Properties

**Role:** First applied chapter, organizational case for Records. Build the same field of shapes twice - first with one parallel spread per property, then with a Record ("Particle") that bundles them into one data type, so from its creation on each Particle's properties travel as one. The side-by-side comparison IS the argument. No new mechanics. Short chapter. No Intro: opens directly on the field of circles.

## Parallel Spreads

The example below draws a field of twenty circles, each with its own position, its own radius and its own color. It does so without a Record, with three separate spreads, one for each of them, generated with the techniques from the chapter about Spread Generators, and it works just fine.

But the position, radius and color of each circle are kept apart, even though they belong together. Three links run side by side wherever the circles go, none of them says what it carries, and nothing but the index connects them, so each spread has to be managed on its own: sort the circles or remove one, and you have to do the same to all three, or every circle silently ends up with someone else's color. And as soon as you want a fourth property, like a rotation, you need a fourth spread, threaded through the whole patch.

**Patch:** Three Spread Generator chains (Spread<Vector2> positions via grid, Spread<Float> for the Radius, Spread<Color> colors via HSV range), all feeding one ForEach. Inside: Circle drawn at position with radius and color. SkiaRenderer showing twenty circles. Point: visual congestion of three parallel paths.

## Bundled Properties

Now let's rebuild the same field with a Record called Particle, which bundles Position, Radius and Color into one data type. The three spreads are generated just like before, but this time they are bundled into twenty Particles right away. From there on, each Particle carries everything that belongs to it wherever it goes. The result on screen is identical, but look at the patch: one link runs where there were three, and when you read it, you see Particles instead of three spreads you have to put back together.

The real difference, however, is how the circles are managed: all at once, instead of three times over. Sort the Particles or remove one, and each Particle's Position, Radius and Color go along with it, since they live inside the same Record and the patch literally cannot mix them up. And if you ever need a fourth property, like Rotation, you add it to the Record once and every Particle has it. This is what bundling buys you: related data stays related, in the patch as much as in your head.

**Patch:** A Particle Record (Position, Radius, Color). The same three generators feeding one ForEach with Create Particle inside, collecting the Particles. A second ForEach: Split Particle → Circle. Same SkiaRenderer, identical output. Point: from creation on, Position, Radius and Color travel as one Particle.

## Other Resources

- [The Gray Book on Types](https://thegraybook.vvvv.org/reference/language/types.html)

## Notes
- Framing (chk): the payoff is that the values travel as one entity, the Particle. Collecting Particles in a Spread is only the next step, never the argument ("one Spread instead of three" dropped).
- Opens on the example as it is ("The example below draws..."), not "Imagine", since the example is real (chk, as in ch. 42).
- Opens directly on the example, no hook: the ch. 40 Intro already names this use case ("bundling values that belong together, so they travel through your patch as one"), and the old hook tied bundling to "collect them in a Spread".
- Structure: no Intro (roadmap, "before chapter 40"); "Why This Is Better" merged into "Bundled Properties" (it repeated structure / Rotation). The rebuild shows where the bundling happens: once, at creation, via Create Particle in the generating ForEach.
- Uses Particle (Position, Radius, Color) - same name as chapter 42 but static/organizational here. Chapter 42 introduces Update and the dynamic version.
- The side-by-side construction IS the argument. No abstract claims about clean code.
- No new mechanics - purely applied use of chapters 38–40. Matches ch. 28 (Collision) as applied use of ch. 27.
- Section pass done: repetition cut at phrase level (twenty values, generate/ForEach restated, Position/Radius/Color traveling as one said twice in "Bundled Properties", "The honest answer"), sentences and paragraphs kept.
- Text names no nodes where the patch shows them (chk): "bundled into twenty Particles right away"; Split before drawing is only in the patch. Node details stay in the Patch notes.
- Management is phrased as "all at once, instead of three times over", not "one spread instead of three", to keep the Spread out of the argument.
- "Parallel Spreads" names the problems, "Bundled Properties" only shows them gone: three links side by side (cleaner patch), unnamed (Particle names them), only the index connects them (sorting/removing must hit all three, silently wrong otherwise; removing sets up ch. 42), a fourth property means a fourth spread. Left out on purpose: ForEach running by the shortest spread (unverified), plumbing of pins/pads, behavior and reuse (ch. 42).
- The real difference is management (chk): parallel spreads each have to be managed on their own, the Particles are managed at once. "Parallel Spreads" sets up "managed on its own", "Bundled Properties" pays it off in its own paragraph after the readability gain.
- "When to Bundle" dropped (chk): an abstract claim after the comparison had made the point, and its test ("parallel spreads whose values belong together want to be a Record") restated the chapter. The chapter now ends on "related data stays related". Only new content lost: the counter-case, don't bundle global state (current time, mouse position, frame count), which could come back elsewhere if needed.
