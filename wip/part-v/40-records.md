# Chapter 40 — Records

**Role:** Explain how a Record behaves. A Process does a lot for you (runs, keeps its state, calls its operations); a Record doesn't run, so every operation is a node and you take all of that over yourself, gaining state as a free value and freedom in architecture. A setter (SetPosition) introduces State Input/State Output and chaining, then getters. Closes with the pad as the place where a Record's state is kept between frames - the read-modify-store loop with Apply, recognized from Spreads and Dictionaries.

## Layout map

```
y=126     Chapter title (font 22)
y=~196    COL 1: A Record Doesn't Run (+ live patch)
y=~900    State Input and State Output (full width, live patch)
y=~1400   COL 1: Setters and Getters   COL 3: Other Resources
y=~1700   Where a Record Keeps Its State (full width, live patch)
```

## Text content

### H1 (font 22, x=92, y=126)
```
40. Records
```

### COLUMN 1 - A Record Doesn't Run

**H2 (font 15, x=92, y=310):** `A Record Doesn't Run`

**Body (font 9, x=92, y=347):**
```
As you know from the chapter about Object-Oriented Patching, a Record is the default way to define your own data type in VL. Unlike a Process, which runs automatically, keeps its state and calls its operations conveniently via input pins, it only bundles properties and operations - nothing else. That is why each of its operations, Create included, is a node of its own that you pass the Record through.

So with Records you start doing yourself what a Process has been doing for you all along: deciding where the state is kept, which operation is called when, and feeding whatever you change back to where it came from. That might sound like more work, and it is.

But in return, the state is no longer locked inside a node: it becomes a value that can be copied, stored away, compared or sent anywhere in your patch. You are completely free in how you design the architecture of your application, and you unlock a whole range of features that were not possible before.
```

**Live element (x=92, y=~820):** Side by side: a placed ColoredCircle node with a Bang on its Randomize pin (the operation is a pin on the running node) and Create Thing → Split with IOBoxes (the operation is a node of its own).

### MID - State Input and State Output

**H2 (font 15, x=92, y=900):** `State Input and State Output`

**Body (font 9, x=92, y=937, width ~1400):**
```
Split only reads. To change a Thing, the Record from the last two chapters, you need a so-called setter: an operation that changes one property and hands you the modified Thing, like SetPosition or SetSize. In the example below, SetPosition writes a new Position into the Position pad.

Note its pins: there are two that the operations of a Process don't have. The Thing goes in at the top through the State Input, as it exists right now, and comes out at the bottom through the State Output, after the operation has done its work. Create is the only operation without a State Input, as Create is where a Thing begins.

And since what comes out is a Thing again, you can pass it straight on to the next operation. In the example, the Thing travels from Create through two SetPosition nodes on to Split, each node taking the Thing from the one before.

Inside SetPosition, the State Input and the State Output are not connected to each other. That is intentional, and we will come back to it in the chapter about Classes. For now it tells you this: the Thing coming out is a fresh copy with the change applied, and the Thing that went in stays unchanged.
```

**Live element (x=92, y=1180, width ~1400):** The complete Thing definition opened, so a reader landing directly on this chapter sees the whole Record in one place: the Position and Size pads, Create (white links), Split and SetPosition each in their own color, State Input/Output of SetPosition annotated. In the application: Create Thing → SetPosition → SetPosition → Split, with IOBoxes feeding the new Positions and IOBoxes on Split showing the result.

### LOWER LEFT - Setters and Getters

**H2 (font 15, x=92, y=1400):** `Setters and Getters`

**Body (font 9, x=92, y=1437):**
```
The counterpart of a setter is the getter, which reads a single property without changing anything, like GetPosition or GetSize. Basically, it is a Split that hands you just one value with a clear name. But a getter doesn't have to be a plain read: it can just as well calculate something from the properties and hand you the result. And since reading takes nothing away, the same Thing can branch to as many getters as you need.
```

### LOWER RIGHT - Other Resources

**H3 (font 12, x=1092, y=1400):** `Other Resources`

**Body (font 9, y=1430):** `The Gray Book on Types`
**Link (font 9 Link, y=1450):** `https://thegraybook.vvvv.org/reference/language/types.html`

**Body (font 9, y=1490):** `The Gray Book on Operations`
**Link (font 9 Link, y=1510):** `https://thegraybook.vvvv.org/reference/language/operations.html`

### FULL WIDTH - Where a Record Keeps Its State

**H2 (font 15, x=92, y=1700):** `Where a Record Keeps Its State`

**Body (font 9, x=92, y=1737, width ~1400):**
```
Since every operation hands you a new Thing, the Record itself holds on to nothing. If a changed Thing should still be there in the next frame, something has to keep it, and as you know from the chapter about Pads, that is exactly what pads are for. In the example below, the Thing is read from a pad, passed through SetPosition and stored back.

Wired like that, SetPosition would run every frame. That is what the Apply pin is for, as you know from the chapters about Managing Spreads and Dictionaries: the operation only runs when Apply is true, otherwise the Thing passes through untouched. Whether the pad holds a Spread, a Dictionary or your own Thing, the pattern is the same, and the next two chapters are built on it.
```

**Live element (x=92, y=1830, width ~1400):** A Thing in a pad wired through a SetPosition node and back - the read-modify-store loop. A Bang connected to SetPosition's Apply pin. Annotation marking the pad as "the Thing lives here" and which pin is the Apply pin.

## Notes
- No full-width opening (convention): "A Record Doesn't Run" opens with a one-sentence back-reference to ch. 38 (what a Record is), then the Process only as a contrast in one clause, then what the reader takes over.
- Column 1 promises three things the rest of the chapter delivers: feeding changes back (State Input/Output), where state is kept (pad) and which operation runs when (Apply).
- The Process-vs-Record contrast is made once, in column 1. Its side-by-side live element (Randomize pin vs. Split node) shows the node-vs-pin result from ch. 39.
- Records are not re-taught here: ch. 38 defines the Thing, ch. 39 builds Split. For readers landing directly on this chapter: the back-reference in column 1, "the Record from the last two chapters" where the Thing first appears in the text, and the complete Thing definition in the State Input/Output live element.
- The "not visually connected" cue planted here, pointed forward to chapter 43.
- The Apply pin named as the general read-modify-store pattern here. Chapters 41-42 apply it.
- VERIFY (chk): Record operations placed in the patch offer an Apply pin, and pass the Record through untouched while it is false.
- Reserved colors and static/member NOT repeated - taught in chapter 39.
