# Chapter 45 — Mutable Collections

**Role:** The collection chapter. The independence of the two axes (object mutability vs collection mutability) is the lead point. SpreadBuilder, MutableDictionary, ObservableCollection. Performance argument located at the collection level. Lands chapter 26's promise. Dry placeholder examples only.

## Layout map

```
y=126     Chapter title (font 22)
y=206     Opening paragraph (full width)
y=~310    COL 1: A Separate Axis   COL 2: SpreadBuilder (+ live)   COL 3: MutableDictionary (+ live)
y=~900    COL 1: The Four Combinations   COL 2: When to Reach For Them
y=~1500   COL 1: A Pattern to Know (Clear Each Frame)   COL 2: Other Resources
```

## Text content

### H1 (font 22, x=92, y=126)
```
45. Mutable Collections
```

### Opening paragraph (font 9, x=92, y=206, width ~1400)
```
The last two chapters were about whether your objects should be Records or Classes. This chapter is about something different but related - whether the collections holding them should be immutable or mutable. The two questions sound similar, but they are independent, and confusing them is the single most common mistake in this corner of VL.

Every collection type you have used so far in this tutorial - Spread, Dictionary - has been immutable. You add an element by producing a new collection with the element included. You remove an element by producing a new collection without it. The original collection is unchanged, and you store the new one back. This is the same pattern you have used with Records.

For most applications this works fine. But when you have many elements changing rapidly - hundreds or thousands of particles each frame, a constantly-updating set of objects in a game - the cost of producing a new collection every step starts to show. For those cases there are mutable collection types. They change in place, like Classes do.
```

### COLUMN 1 - A Separate Axis

**H2 (font 15, x=92, y=310):** `A Separate Axis`

**Body (font 9, x=92, y=347):**
```
The mutability of the collection and the mutability of its contents are two different questions. You can mix them freely. The four combinations are all valid and each makes sense for different reasons.

An immutable Spread of immutable Records - what you have been using throughout this tutorial. Values flowing through, every modification producing a new collection.

An immutable Spread of mutable Classes - useful when you want to control when the collection itself changes, but the individual objects need to be modified from multiple places.

A mutable SpreadBuilder of immutable Records - useful when you want fast modification of the collection (adding, removing, clearing) but the individual elements stay as values.

A mutable SpreadBuilder of mutable Classes - the most mutable option, useful when both axes need to change rapidly.

The choice is not Records-or-Classes - it is two independent questions. This chapter looks at the collection side.
```

### COLUMN 2 - SpreadBuilder

**H2 (font 15, x=592, y=310):** `SpreadBuilder`

**Body (font 9, x=592, y=347):**
```
SpreadBuilder is the mutable counterpart to Spread. Where a Spread is a value - adding to it produces a new Spread - a SpreadBuilder is a mutable container that you modify in place. You add elements with Add, remove them with RemoveAt, clear it all with Clear, and the SpreadBuilder itself stays the same instance throughout.

When you need to hand the contents to something that expects a regular Spread - a ForEach, a downstream operation, a renderer - you call ToSpread on the SpreadBuilder. This produces a snapshot Spread of its current state. The SpreadBuilder remains, and you can keep modifying it.

The patch on the right shows a small example. A SpreadBuilder in a pad, with Add fired by a Bang. Each click adds a number to the collection. ToSpread produces a current Spread for inspection.
```

**Live element (x=592, y=720):** SpreadBuilder<Float> in a pad. Bang feeding Add with a random Float. ToSpread → Spread<Float>. IOBox showing the Spread. Second Bang for Clear.

### COLUMN 3 - MutableDictionary

**H2 (font 15, x=1092, y=310):** `MutableDictionary`

**Body (font 9, x=1092, y=347):**
```
MutableDictionary is the mutable counterpart to Dictionary, which you met in the chapter about Dictionaries. The relationship is the same as SpreadBuilder's relationship to Spread. A Dictionary is a value - every modification produces a new one. A MutableDictionary changes in place.

You use the same operations you know - SetValue with a key, Remove, Clear - but the MutableDictionary itself remains the same instance throughout. When you need a regular Dictionary for downstream use, ToImmutable gives you a snapshot.

This is what that chapter was pointing at when it said collections become more interesting once you have your own data types. A MutableDictionary of Particles keyed by name - a lookup table you can grow, shrink and modify in place without ever copying the dictionary itself - is exactly the kind of structure many applications need.
```

**Live element (x=1092, y=750):** MutableDictionary<String, Float> in a pad. IOBoxes for key and value feeding SetValue, with a Bang. Second Bang for Remove with a key. ToImmutable → IOBox showing contents.

### MID-LEFT - The Four Combinations

**H2 (font 15, x=92, y=900):** `The Four Combinations`

**Body (font 9, x=92, y=937):**
```
Going back to where this chapter started - four combinations, each with its own niche.

Immutable Spread of Records is the default. Use it whenever you can, which is most of the time. Everything in VL is designed to flow this way, and you keep all the features Records give you automatically.

Immutable Spread of Classes is useful when the collection itself is stable but individual objects need to be modified from elsewhere. A common pattern for objects with internal state that updates each frame.

Mutable SpreadBuilder of Records is useful when you are adding or removing elements rapidly but each element is still a value. Particle systems where particles get added and removed but each is a stable record of its properties. Often the right pick when you have measured a performance problem with Spread-of-Records.

Mutable SpreadBuilder of Classes is the most mutable and the most performant for many-element, fast-changing collections. It also gives up the most of Records' features. Reach for it when you need it, not before.
```

### MID-RIGHT - When to Reach For Them

**H2 (font 15, x=592, y=900):** `When to Reach For Them`

**Body (font 9, x=592, y=937):**
```
The signal for switching to a mutable collection is the same as for switching to a Class - measure first. If your application runs at the framerate you need with an immutable Spread, you do not need a SpreadBuilder. If it does not, profile to find out where the cost actually is before assuming the answer is the collection type.

That said, there are situations where mutable collections are almost always the right call from the start.

Collections that change every frame and have hundreds or thousands of elements - particle systems, agents in a simulation, points in a constantly-updating dataset.

Collections that are accumulated incrementally - appending log entries, collecting measurements, building up a result over many frames. The accumulation pattern is what SpreadBuilder is designed for.
```

### BOTTOM-LEFT - A Pattern to Know

**H2 (font 15, x=92, y=1500):** `A Pattern to Know: Clear Each Frame`

**Body (font 9, x=92, y=1537):**
```
One pattern with SpreadBuilder is worth naming because it confuses people the first time they hit it. If you want to rebuild a SpreadBuilder's contents every frame - for example, recomputing a list from scratch each tick - the temptation is to create a new SpreadBuilder each frame.

Better: keep the same SpreadBuilder instance in a pad. At the start of each frame, call Clear on it to empty it. Then add the new contents. The SpreadBuilder is the same instance throughout - only its contents change. A fresh builder each frame is not wrong - the big win over plain Spreads is avoiding a full copy on every modification - but reusing one instance keeps per-frame allocation flat and the patch simpler.

This is the pattern that gives mutable collections their actual performance benefit. The collection persists - only the data inside changes.
```

### BOTTOM-MIDDLE - Other Resources

**H3 (font 12, x=592, y=1500):** `Other Resources`

**Body (font 9, y=1530):** `Spread vs SpreadBuilder and Performance of Immutable Collections - TobyK`
**Link (font 9 Link, y=1550):** `https://youtu.be/zGufG64WSF4`

**Body (font 9, y=1590):** `The Gray Book on Collections`
**Link (font 9 Link, y=1610):** `https://thegraybook.vvvv.org/reference/language/types.html`

## Notes
- The independence framing leads and is hammered - without it "I need performance" becomes "use Classes," which chapter 44 warned against.
- SpreadBuilder gets the most space; MutableDictionary parallels it.
- "Clear each frame" is the most common SpreadBuilder mistake - its own column.
- Lands chapter 26's promise.
