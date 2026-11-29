# Chapter 40 — Records

**Role:** Introduce the Record as the first custom data type, by recognizing it has the same operations the reader just learned on a Process - but used differently. On a Process, operations run inside the running Process. On a Record, the same operations become nodes you place and drive yourself, because a Record does not run on its own. State Input/State Output introduced as the mechanism. This recognition is the chapter's opening move and central lesson.

## Layout map

```
y=126     Chapter title (font 22)
y=206     Opening paragraph (full width)
y=~310    COL 1: A Process You Can Hold   COL 2: Defining a Record   COL 3: Operations as Nodes (+ live patch)
y=~900    State Input and State Output (full width, live patch)
y=~1400   COL 1: Create and Split   COL 2: Setters and Getters   COL 3: Other Resources
y=~1700   The Apply Pin Pattern (full width)
```

## Text content

### H1 (font 22, x=92, y=126)
```
40. Records
```

### Opening paragraph (font 9, x=92, y=206, width ~1400)
```
In the last chapter we added operations to a Process - Increment, Reset, operations that run when you trigger them. The Process held some state, and its operations changed that state from inside the running Process. The operations lived in the Process, and you triggered them, but you never had to handle the state yourself. The Process kept it.

A Record is a different kind of thing. It bundles properties together into a custom data type, the way a Vector2 bundles an X and a Y, but with as many properties as you want and a name of your own choosing. And here is the key difference from a Process: a Record does not run on its own. It is data. It just sits there. To do anything with it, you place its operations as nodes in your patch and drive them yourself. The same operations you would add to a Process become, on a Record, nodes you wire up by hand.

This chapter is about defining your first Record, and about how its operations work as nodes - which is where a small but important new idea appears: the State Input and State Output.
```

### COLUMN 1 - A Process You Can Hold

**H2 (font 15, x=92, y=310):** `A Process You Can Hold`

**Body (font 9, x=92, y=347):**
```
Think back to the Counter from the last chapter. It was a Process. It held a Count, and it had operations - Increment, Reset - that changed that Count. The Counter ran by itself in the patch, and you triggered its operations from outside.

A Record is like a Counter you can pick up and hold. It has the same shape - properties bundled together, operations that act on them - but it does not run on its own. You cannot just place a Record and have it tick. Instead, you hold the Record as a value, pass it through its operations as nodes, and get a result back. The Record is data flowing through your patch, and its operations are the nodes that transform it.

This is the difference between a Process and a Record in one sentence - well, two. A Process runs and holds its own state. A Record is held by you, and its state flows through the patch as a value.
```

### COLUMN 2 - Defining a Record

**H2 (font 15, x=592, y=310):** `Defining a Record`

**Body (font 9, x=592, y=347):**
```
To define a Record, open the Node Browser on the Definitions side of your document - the conventional home for definitions - type the name you want and choose "Record". Then give it properties - named values of any type. A property can be a Float, a String, a Vector2, even another Record.

In the example below we define a Record called Thing with two properties - a Position (Vector2) and a Size (Float). You may recognize Thing from chapter 38, where it already appeared as a finished result. This time we build it from scratch, so you can see exactly what each step means. That is the whole definition. Thing is now a data type you can use anywhere in your patch, just like Circle or Rectangle, except you defined it yourself.

Each property you define can be set through an input pin on the Create operation, so a new Thing starts with the values you give it. This is the same Create you know from Processes - it makes a new instance - but on a Record it appears as a node you place in the patch.
```

### COLUMN 3 - Operations as Nodes

**H2 (font 15, x=1092, y=310):** `Operations as Nodes`

**Body (font 9, x=1092, y=347):**
```
Here is where the Process and the Record diverge in practice. On a Process, you added an operation and triggered it from outside, but the operation ran inside the Process and changed the Process's own state. On a Record, the operation becomes a node you place in the patch. You feed the Record into it, the operation does its work, and a Record comes out the other side.

This is not optional. A Record does not run on its own, so there is no "inside" for the operation to run in. The only way to use a Record's operation is to place it as a node and pass the Record through it. Every operation on a Record - Create and every one you define yourself - is a node in your patch.

This changes how state is handled. On a Process, the Process kept the state for you. On a Record, you hold the state, because the Record is a value flowing through your patch. To make this work, every Record operation other than Create has two special pins - a State Input and a State Output.
```

**Live element (x=1092, y=820):** The Thing Record referenced in the Patch Explorer. A Create Thing node with two input IOBoxes (Position, Size) and one output carrying a Thing, carried downstream for inspection.

### MID - State Input and State Output

**H2 (font 15, x=92, y=900):** `State Input and State Output`

**Body (font 9, x=92, y=937, width ~1400):**
```
Open an operation that changes the Record - a setter like SetPosition - and you will see two pins that were not there on the Process operations: a State Input among the inputs on top and a State Output among the outputs at the bottom. The State Input is the Record coming in: the Thing as it exists right now. The State Output is the Record going out: the Thing after the operation has done its work. The operation takes a Record in, and hands a Record back.

This is why a Record's state flows through the patch. The Process kept its state internally and you never touched it. A Record's state is the Record itself, and it travels along the wires - into an operation through State Input, out through State Output, on to the next operation. If you want to change a Thing's Position, you define a SetPosition operation: it takes a Thing on State Input, a new Position from above, and outputs a Thing with the new Position on State Output.

Look closely at the operation and you will notice something. Inside a SetPosition operation, the State Input and the State Output are not visually connected to each other. That is intentional, and it is a detail we will return to in chapter 43. For now it tells you this: the Thing coming out is a fresh copy with the change applied, and the Thing that went in is unchanged. Each operation produces a new Thing and leaves the old one alone.
```

**Live element (x=92, y=1180, width ~1400):** A SetPosition operation on Thing shown opened, State Input/Output annotated. In the application: Create Thing → SetPosition → SetPosition, with IOBoxes feeding new positions and a downstream Split reading the result. Annotation: hovering any link shows "Thing" - each step produces a new Thing.

### LOWER LEFT - Create and Split

**H2 (font 15, x=92, y=1400):** `Create and Split`

**Body (font 9, x=92, y=1437):**
```
Every Record comes with one operation automatically - Create. It makes a new instance: its input pins set the starting properties, and the new Record comes out at the bottom. There is no State Input on Create, because there is no existing Record to take in - Create is where a Record begins. This is the same Create you used on Processes, now as a node.

The first operation worth adding yourself is the opposite of Create, and by convention it is called Split. Give it a Record, and it hands you back all the properties as separate outputs - it is how you read what is inside a Record at any point. Split only reads, it never modifies.

Between Create to bring a Record into being and Split to read it back out, you can already do a lot. The further operations you define fill in everything between.
```

### LOWER MIDDLE - Setters and Getters

**H2 (font 15, x=592, y=1400):** `Setters and Getters`

**Body (font 9, x=592, y=1437):**
```
The custom operations you define on a Record usually fall into two kinds. A setter changes one property and returns the modified Record - SetPosition, SetSize, SetColor. It takes the Record on State Input, a new value from above, and outputs the changed Record on State Output. A getter reads one property without changing anything - GetPosition, GetSize. It takes the Record on State Input and outputs the property value on its own pin. Reading takes nothing away - the same Record link can branch to as many readers as you need.

A getter does something Split also does - it reads a property. The difference is convenience. Split gives you everything at once. A getter gives you just one value with a clear name, useful when you only need one or when the calculation is more involved than a plain read.

Define a setter and a getter for each property you want to work with, and your Record has a full set of named operations - each one a node you place in the patch that takes the Record in.
```

### LOWER RIGHT - Other Resources

**H3 (font 12, x=1092, y=1400):** `Other Resources`

**Body (font 9, y=1430):** `The Gray Book on Types`
**Link (font 9 Link, y=1450):** `https://thegraybook.vvvv.org/reference/language/types.html`

**Body (font 9, y=1490):** `The Gray Book on Operations`
**Link (font 9 Link, y=1510):** `https://thegraybook.vvvv.org/reference/language/operations.html`

### FULL WIDTH - The Apply Pin Pattern

**H2 (font 15, x=92, y=1700):** `The Apply Pin Pattern`

**Body (font 9, x=92, y=1737, width ~1400):**
```
There is a refinement worth naming now that you have seen the full read-modify-store pattern in action. The loop - read the Record from the pad, pass it through the operation, store the result back - stays wired permanently, so left alone the operation would run every frame. That is what the Apply pin is for. You have used it on built-in types since chapter 23 - Spread in chapter 25, Dictionary in chapter 26. Apply is a boolean gate: while it is false, the node passes the incoming value through unchanged. The frame it flips to true, the operation runs.

The same Apply pin is available on your own Record operations. A SetPosition node sits in the loop passing the Thing through untouched until a Bang on its Apply pin fires - that frame it produces a Thing with the new Position, and the pad stores the result. Whether the value in the pad is a Spread, a Dictionary, or your own Thing, the pattern is identical. Now that you are defining your own data types, you can use it with them too.
```

**Live element (x=92, y=1830, width ~1400):** A Thing in a pad wired through a SetPosition node and back - the read-modify-store loop. A Bang connected to SetPosition's Apply pin. While Apply is false, the Thing passes through unchanged - on the Bang, the new Position is applied and stored. Annotation marking which pin is the Apply pin.

## Notes
- Opens on the Process→Record recognition - the payoff of splitting operations into its own chapter. The contrast IS the lesson.
- State In/Out introduced as the answer to "where does a Record's state live if it doesn't run?"
- "A Process You Can Hold" is the framing metaphor, tying back to ch. 39's Counter.
- The "not visually connected" cue planted here, pointed forward to chapter 43.
- Thing built out here (from the placeholder in chapter 38). Still not the Particle (chapter 42).
- Reserved colors and static/member NOT repeated - taught in chapter 39.
