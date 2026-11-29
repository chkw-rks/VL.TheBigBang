# Chapter 43 — Classes & Mutability

**Role:** The mechanic chapter. Class enters as the mutable counterpart to Record. State Output pin behavior, solid-vs-dashed links, the MyRecord/MyClass side-by-side patch (three colors on Record side, one on Class side). Does NOT do the decision tree or trade-off discussion - those are chapter 44.

## Layout map

```
y=126     Chapter title (font 22)
y=206     Opening paragraph (full width)
y=~310    COL 1: A Second Flavor   COL 2: Defining a Class   COL 3: The State Output Pin (+ live element)
y=~900    Same Operations, Different Results (full width, the MyRecord/MyClass side-by-side patch)
y=~1500   COL 1: Solid and Dashed Links   COL 2: What This Means   COL 3: Other Resources
```

## Text content

### H1 (font 22, x=92, y=126)
```
43. Classes & Mutability
```

### Opening paragraph (font 9, x=92, y=206, width ~1400)
```
For several chapters now we have been working with Records. Every Record operation produces a new copy of the Record, with changes applied. To make changes persist, we have stored the result back into a pad - explicitly, frame by frame. This is how Records work.

There is a second flavor of object in VL called a Class. A Class looks almost identical to a Record on the outside - properties, operations, the same Patch Explorer interface. The difference is in how operations affect the object. A Class operation does not produce a new copy. It modifies the existing object in place. The same Class instance going into an operation comes out the other side, changed.

This chapter introduces Class as a mechanic. We will see how it differs from Record in the patch, and we will look at a small demonstration that makes the difference visible. The next chapter will help you decide which one to reach for and when.
```

### COLUMN 1 - A Second Flavor

**H2 (font 15, x=92, y=310):** `A Second Flavor`

**Body (font 9, x=92, y=347):**
```
Record and Class are the two flavors of object you can define in VL. You define them the same way - type a name into the Node Browser, choose "Record" or "Class." You give them properties the same way. You define operations on them the same way. The Node Browser shows them with similar nodes - Create and whatever operations you define.

The difference is what happens when an operation modifies the object. A Record operation produces a new copy with the change applied. The original Record on the input is unchanged. A Class operation modifies the object on the input directly. There is only one instance, before and after the operation, and it is now different.

You can imagine it like paperwork: a Record operation photocopies the page with the correction applied, a Class operation takes a pen to the original.

This single difference is the entire substance of the chapter. Everything else - the State Output pin, the dashed links, the explicit-store pattern disappearing - follows from it.
```

### COLUMN 2 - Defining a Class

**H2 (font 15, x=592, y=310):** `Defining a Class`

**Body (font 9, x=592, y=347):**
```
To define a Class, type the name into the Node Browser and choose "Class" - exactly the way you created your Records. Add properties. Add operations. The interface is identical to Record's.

In our example below we define a Class called MyClass and a Record called MyRecord, both with a single Color property and a single operation called SetColor that changes that property. The definitions look almost the same in the Patch Explorer - you can tell them apart by the icon next to each in the explorer's list of definitions. The R icon marks a Record, the C icon marks a Class.

The operations look slightly different inside, though, and that is where the mechanic becomes visible.
```

### COLUMN 3 - The State Output Pin

**H2 (font 15, x=1092, y=310):** `The State Output Pin`

**Body (font 9, x=1092, y=347):**
```
Open the SetColor operation on the Record and look at it. State Input pin on top, State Output pin at the bottom. Inside the operation, the new Color value is assigned to the Color property of the State Output. The State Input and the State Output are not visually connected. This tells you that the Record coming out is not the same Record that went in - it is a new copy. You met this in chapter 40.

Now open the SetColor operation on the Class. The same two pins, State Input and State Output. But inside, the State Input and the State Output are visually connected to each other. The Class coming out is the same Class that went in. There is no copy. The assignment to Color modifies the Class directly, and the same Class is passed through.

This visual distinction inside the operation is the heart of mutability - a thing you can see, rather than a thing you have to remember.
```

**Live element (x=1092, y=820):** SetColor for MyRecord and MyClass shown side-by-side (nested views or Patch Explorer). Annotations on State In/Out pins noting not-connected (Record) vs connected (Class).

### MID - Same Operations, Different Results

**H2 (font 15, x=92, y=900):** `Same Operations, Different Results`

**Body (font 9, x=92, y=937, width ~1400):**
```
The patch below shows the central demonstration of this chapter. On the left side we have a MyRecord, created and then passed through two SetColor operations - first setting it to blue, then to red. On the right side we have a MyClass, created and passed through two SetColor operations - first blue, then red. The patches are structurally identical.

At three points along each chain - at the start, in the middle between the two SetColor operations, and at the end - we tap an IOBox into the link, showing what it carries.

Look at what the IOBoxes show. On the Record side, three different colors - white at the start, blue in the middle, red at the end. Each link carries a different Record, and each IOBox holds the one from the point it tapped in. On the Class side, three identical colors - all three IOBoxes show red, the final value. Even the one tapped in before the second SetColor shows red - an IOBox does not copy anything at the point it taps in. It holds the instance, and there is only one MyClass instance, which ends up red once the frame has run. The "before" and "after" states are not preserved on the Class side, because there is no copy.

This is the entire mechanic in one screen. A Record holds its history along the chain because every step is a new value. A Class does not - it is one thing that changes, and every reference to it sees the latest state.
```

**Live element (x=92, y=1180, width ~1400):** Left: Create MyRecord → SetColor(blue) → SetColor(red), three IOBoxes tapped into the links at start/middle/end showing white/blue/red, solid links. Right: Create MyClass → SetColor(blue) → SetColor(red), three IOBoxes showing red/red/red, dashed links. Annotation at the middle IOBoxes: "this is where they disagree."

### LOWER LEFT - Solid and Dashed Links

**H2 (font 15, x=92, y=1500):** `Solid and Dashed Links`

**Body (font 9, x=92, y=1537):**
```
You may have already noticed it in the patch above. The links carrying MyRecord are drawn as solid lines. The links carrying MyClass are drawn as dashed lines. This is the visual signature of mutability across the entire vvvv environment.

Solid link: the value being carried is immutable. Whatever flows through this link is a value, like a number or a Record. Each step in the patch produces a new one. The link is a stream of values.

Dashed link: the value being carried is mutable. The link is not a stream of values - it is a reference to one thing. The same thing might be modified anywhere along the link's path, and every part of the patch holding this reference sees the change.

You will see this distinction throughout your patches once you start using Classes. Any link carrying a Class will be dashed. Any link carrying a Record will be solid. The patch tells you, just by looking, which kind of object is flowing through.
```

### LOWER MIDDLE - What This Means

**H2 (font 15, x=592, y=1500):** `What This Means`

**Body (font 9, x=592, y=1537):**
```
The mechanic has practical consequences that ripple through the rest of your patch. The most visible one: the write-back half of the explicit-store pattern from the chapter about Pads onward does not apply to Classes. When you modify a Class via an operation, the change persists automatically, because the Class is the same object before and after. The instance still lives in a pad - but you never store anything back into it. The pad keeps holding the same object, and the object changed.

That is the headline feature of Classes, and it is what makes them tempting. But it is not the whole story. There are things Records do automatically that Classes do not - change detection, snapshots, the natural clarity of order when multiple operations modify a value. These are not abstract concerns - they show up the moment you start building things with Classes that you used to build with Records.

The next chapter looks at this honestly. When to reach for a Class, when to stay with a Record, and what you give up by switching. Class is not free, and the decision is worth making deliberately.
```

### LOWER RIGHT - Other Resources

**H3 (font 12, x=1092, y=1500):** `Other Resources`

**Body (font 9, y=1530):** `The Gray Book on Types`
**Link (font 9 Link, y=1550):** `https://thegraybook.vvvv.org/reference/language/types.html`

**Body (font 9, y=1590):** `Mutability in vvvv Gamma (Record vs Class) by TobyK`
**Link (font 9 Link, y=1610):** `https://youtu.be/zGufG64WSF4`

## Notes
- MyRecord/MyClass placeholders, not Particle - the demonstration is purely mechanical.
- State In/Out cue was primed in chapter 40; dashed links are genuinely new vocabulary introduced here.
- Closing column previews "Class is not free." No decision tree here, no Particle rebuild here.
