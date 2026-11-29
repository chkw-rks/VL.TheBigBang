# Chapter 46 — Objects as Process Nodes

**Role:** The synthesis closer. The "Enable as Process" toggle. Process/Record/Class revealed as one family. The Counter example (Process-enabled Record running by itself). Dispose finally demonstrated visibly (Logger). Closes with a look back across Part V. Dry placeholder examples.

## Layout map

```
y=126     Chapter title (font 22)
y=206     Opening paragraph (full width)
y=~310    COL 1: A Mode We Have Not Used   COL 2: Enabling Process   COL 3: The Counter Example (+ live)
y=~900    COL 1: Dispose, Properly Demonstrated (+ live)   COL 2: When Dispose Fires   COL 3: When to Reach For It
y=~1500   COL 1: The Family Revealed   COL 2: Looking Back at Part V   COL 3: Other Resources
```

## Text content

### H1 (font 22, x=92, y=126)
```
46. Objects as Process Nodes
```

### Opening paragraph (font 9, x=92, y=206, width ~1400)
```
We have come a long way in Part V. We started with the recognition that our Process nodes were already objects - we just had not called them that. We then learned to define our own - Records first, then Classes - and built complete applications with both. We also learned when to choose each, and how to think about collections separately.

In this final chapter of Part V we close the circle. Records and Classes can themselves become Process nodes, with a single setting in the Patch Explorer. When you flip it, your type can be placed directly in the patch, its Create runs on placement, its Update runs each frame, and its Dispose runs when removed. This was always available - we just did not use it, because the rest of Part V was about types as data, managed by hand.

This is also where Dispose finally makes full sense. We mentioned it in chapter 42 as the third reserved-color operation. Here we will see it fire visibly.
```

### COLUMN 1 - A Mode We Have Not Used

**H2 (font 15, x=92, y=310):** `A Mode We Have Not Used`

**Body (font 9, x=92, y=347):**
```
Throughout Part V we have used Records and Classes as data. We created instances by calling Create, modified them by calling other operations, drew them by calling Draw, and stored them in pads or spreads to keep them around between frames. Every operation we used, we called by hand - placing nodes in the patch, wiring inputs, deciding when each one would run.

There is another way to use a Record or Class. You can place the type itself directly into your patch, like a Process node. When you do, the type behaves as a Process - its Create operation runs once, the moment the node is placed. Its Update operation runs every frame, automatically. Its Dispose operation runs when the node is removed.

This was available the whole time. We did not use it because Part V's use cases were about types as data being manipulated by hand. The Process behavior is the other mode of the same type. It is useful when you want one specific instance of a type to live in your patch and run by itself.
```

### COLUMN 2 - Enabling Process Behavior

**H2 (font 15, x=592, y=310):** `Enabling Process Behavior`

**Body (font 9, x=592, y=347):**
```
The setting is a single toggle in the Patch Explorer. Right-click your Record or Class definition, find "Enable as Process" in the menu, and turn it on. Nothing about the type changes - its properties stay, its operations stay, the existing places in your patch where you create instances by hand keep working.

What changes is that you can now also place the type itself as a node, by typing its name in the Node Browser. The node has no State Input pin - it does not need one, it is the instance. Its Create runs when the node is placed. Its Update runs on every frame the patch is running. Its Dispose runs when the node is removed.

Having worked through Part V, you can now recognize that this is exactly how Process nodes have always worked. The "Enable as Process" toggle is the bridge that reveals it.
```

### COLUMN 3 - The Counter Example

**H2 (font 15, x=1092, y=310):** `The Counter Example`

**Body (font 9, x=1092, y=347):**
```
Remember the Counter from chapter 39? Back then it was a Process that held a Count and incremented it on a trigger. Here we define a Counter as a Record, with a single property Count, and an Update operation that increments Count by one each frame. With "Enable as Process" turned on, we place the Counter directly in the patch.

The Counter starts at zero on placement. Every frame, Update fires, incrementing Count. An IOBox connected to the Counter shows the count climbing. There is no spread, no pad, no manual call to Update - the type is running by itself.

This is a singleton pattern at its simplest. One Counter, placed once, running for as long as the patch is open. The Counter is a Process node in everything but origin - it just happens to also be a Record, which means it could also be used as data elsewhere if you wanted.
```

**Live element (x=1092, y=820):** A Counter Record (Process enabled) placed directly in the patch. IOBox showing Count climbing. Second IOBox showing "frames since placement" to make per-frame Update visible.

### MID-LEFT - Dispose, Properly Demonstrated

**H2 (font 15, x=92, y=900):** `Dispose, Properly Demonstrated`

**Body (font 9, x=92, y=937):**
```
We mentioned Dispose in chapter 42 as the third reserved-color operation - the dark-red one - that runs when an instance is destroyed. Until now we did not have a clear, demonstrable moment for it to fire. With Process-enabled types, we do.

The patch on the right shows a Record called Logger, with a Create operation that prints "Logger started" to the console and a Dispose operation that prints "Logger stopped." With Process enabled, we place the Logger in the patch and watch its messages appear.

When the patch loads, Create fires and the console reads "Logger started." When you delete the Logger node from the patch - or close the patch entirely - Dispose fires, and the console reads "Logger stopped."

This is Dispose in its purest form. A clear moment for it to fire, a clear behavior to observe.
```

**Live element (x=92, y=1300):** A Logger Record (Process enabled) with Create and Dispose only. Create logs "Logger started", Dispose logs "Logger stopped". Console region showing output. Annotation: "Delete the Logger node and watch the console."

### MID-MIDDLE - When Dispose Fires

**H2 (font 15, x=592, y=900):** `When Dispose Fires`

**Body (font 9, x=592, y=937):**
```
Dispose fires when the type leaves the patch - when you delete the node, when the patch closes, or when the application stops. This is true for both Records and Classes used as Process nodes.

You can rely on it for any cleanup that should happen at the end of a type's life: closing a file, stopping a sound, logging a final message. Dispose is the right place for that logic. If a type does not need cleanup, leave Dispose out entirely.
```

### MID-RIGHT - When to Reach For It

**H2 (font 15, x=1092, y=900):** `When to Reach For It`

**Body (font 9, x=1092, y=937):**
```
"Enable as Process" is for the place-and-forget case. When you want one specific instance of a type to exist in your patch and run autonomously, this is the mode for it.

Singletons. A global audio engine that initializes once and runs for the life of the application. A debug overlay that draws each frame. A configuration manager that loads settings on Create and saves them on Dispose. These are all single, persistent instances - not collections that grow and shrink.

When you do not want this mode is when you have many instances created and destroyed at runtime - the patterns from chapter 42. There, you want types used as data, with spreads and pads doing the management. Mixing the two - a Process-enabled type used in a spread - generally does not work the way you would expect.

The decision is straightforward: one of these in your patch, or many of these in a spread? If one, Enable as Process. If many, leave it off and use the patterns from earlier in Part V.
```

### BOTTOM-LEFT - The Family Revealed

**H2 (font 15, x=92, y=1500):** `The Family Revealed`

**Body (font 9, x=92, y=1537):**
```
Looking at all of this together, Process, Record and Class come into focus as a single family of choices about how to define and use objects.

The classic Process node is essentially a type with Process behavior enabled by default. You place it, it runs by itself, and that is all - your program's logic never creates or destroys one.

A Record is the default object type. You can use it as data - passed through operations as values - or you can enable Process behavior and place it directly in your patch as a self-running unit. Both modes work - the type itself does not change.

A Class is the mutable counterpart. Same flexibility - usable as data via reference, or with Process behavior enabled - but with reference semantics and in-place modification.

The three names that seemed like three different things at the start of Part V are different settings on the same underlying machinery. The unity was always there. This chapter just made it visible.
```

### BOTTOM-MIDDLE - Looking Back at Part V

**H2 (font 15, x=592, y=1500):** `Looking Back at Part V`

**Body (font 9, x=592, y=1537):**
```
Part V started with the recognition that you had been using objects almost from the beginning and defining them since your first Process node. It ends with the recognition that Process, Record and Class are one family.

In between you learned to define your own data types from the ground up. You gave them properties and custom operations. You used them to bundle related data into clean spreads. You created and destroyed instances at runtime in response to user input. You met the mutability fork and learned to choose between Records and Classes deliberately. You met the collection question and learned to separate it from the object question.

That is a lot. If you absorbed even half of it, you have moved from being a patcher who uses what vvvv provides to being one who extends vvvv with your own building blocks. The next part of the tutorial picks up from here and looks at how your applications begin to interact with everything outside themselves.
```

### BOTTOM-RIGHT - Other Resources

**H3 (font 12, x=1092, y=1500):** `Other Resources`

**Body (font 9, y=1530):** `The Gray Book on Operations and Lifecycle`
**Link (font 9 Link, y=1550):** `https://thegraybook.vvvv.org/reference/language/operations.html`

**Body (font 9, y=1590):** `Mutability - Architecture and Design Patterns by TobyK`
**Link (font 9 Link, y=1610):** `https://youtu.be/zGufG64WSF4`

## Notes
- Three jobs in sequence: teach the toggle (Counter), demonstrate Dispose (Logger), reveal the family + look back.
- Counter deliberately threads back to chapter 39's Counter - "remember the Counter... here it is as a Record with Process enabled."
- "Two reasons Dispose fires" is the most nuanced moment - kept brief. OPEN: could simplify to "fires when the type leaves the patch."
- The Create/Update/Dispose life arc quietly honors the "Origin of Life" theme.
- Gentle forward pointer to Part VI (The Emergent Mind) without naming it.
- Longest chapter apart from 42 - a closer should be substantial.
