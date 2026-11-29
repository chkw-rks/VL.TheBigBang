# Chapter 39 — Custom Operations

**Role:** Introduce operations, static first (the atom: recognition via math nodes, first win via a small self-made computation), then member operations. Member operations are first recognized on the Process (Create and Update, the operation colors), then the reader builds the first one of their own: Split on the Thing from ch. 38 (Patch Explorer, patch, Assign, its own color, the operation as a node). Split is read-only on purpose - why Record operations are nodes, State Input/Output and operations that change a Record follow in chapter 40.

## Layout map

```
y=126     Chapter title (font 22)
y=~196    COL 1: Static Operations (+ live patch)   COL 2: Stateless and Stateful   COL 3: Member Operations (reserved colors folded in)
y=~800    Adding Split (full width, live patch)
y=~1300   Operations on Process Nodes (full width, live patch)
y=~1700   COL 3: Other Resources
```

## Text content

### H1 (font 22, x=92, y=126)
```
39. Custom Operations
```

### COLUMN 1 - Static Operations

**H2 (font 15, x=92, y=310):** `Static Operations`

**Body (font 9, x=92, y=347):**
```
So far you have met two operations, Create and Update, the two every vvvv document and every Process node comes with. Besides these, you can define operations of your own, and they come in two kinds: static and member operations. Let's start with the simpler one.

A static operation is a named action that takes inputs, does a specific job and produces outputs. You have been using them since the chapter about Simple Math - Add, Multiply and Sin, for instance, are all static operations. A static operation may remind you of a Process node, as both abstract some functionality into a reusable node that you can place from the Node Browser.

Defining one of your own is quick. You create a static operation via the "New" menu in the Node Browser, give it a name, define its inputs and outputs, and patch the computation inside. Once defined, it appears in the Node Browser just like any other built-in node, ready to use anywhere in your patch.
```

**Live element (x=92, y=900):** TBD - a static operation created via the "New" menu, shown being used in the patch with IOBoxes feeding its inputs. Candidate idea: `Remap` (takes a value and two ranges, maps the value from one range to the other) - note that vvvv already ships a Map node.

### COLUMN 2 - Stateful & Stateless

**H2 (font 15, x=592, y=310):** `Stateful & Stateless`

**Body (font 9, x=592, y=347):**
```
You might ask yourself: why bother with static operations, when a Process has served you fine so far? The difference is state - a Process lives in your patch as an object and remembers the values in its pads from one frame to the next. These remembered values are what we call its state, and something that remembers is called stateful. A static operation remembers nothing: it just computes, the same inputs always giving the same outputs. It is stateless, and that makes it the lighter tool. For a quick computation, that is all you need.

Still, static operations can't replace the Process everywhere, because a lot of what you patch has to remember something. An LFO needs to know where it was in the last frame, a FlipFlop whether it is on or off, a SceneWindow its current setup. These are stateful nodes, and you can easily spot them in your patch: they have a little bar at their top and bottom edge, which stateless nodes like Add don't.

Also: Since a static operation can't hold any state itself, you can't use stateful nodes inside it either - vvvv warns you if you try. So as soon as something has to be carried from one frame to the next, reach for a Process, which sets up its state for you automatically. All of that might sound a bit abstract for now, but it will come together conceptually over the next chapters.
```

### COLUMN 3 - Member Operations

**H2 (font 15, x=1092, y=310):** `Member Operations`

**Body (font 9, x=1092, y=347):**
```
The second kind is the member operation, and in fact Create and Update are already member operations of your Process nodes. A member operation belongs to an object and works on its state. You can imagine it as a little patch inside the object that does one specific job whenever it is called and tweaks values here and there.

You already know that links assigned to Create are white and those on Update gray. In fact, every member operation gets a color of its own. And if you opened the SceneWindow after the last chapter (of course you did), you have probably seen links in all kinds of colors in there - now you know what they mean.

Besides white and gray, only dark red is reserved: it belongs to Dispose, which runs when an object is destroyed and which we will meet in chapter 46. Every operation you add yourself gets one of the remaining colors - so let's add one.
```

### MID - Adding Split

**H2 (font 15, x=92, y=900):** `Adding Split`

**Body (font 9, x=92, y=937, width ~1400):**
```
In the last chapter the Thing was left with nothing but its Create operation, and we promised you its counterpart: Split, which takes a Thing apart into its Position and Size again.

In the example below, the Thing has a second operation: Split. You add an operation via the menu of the Patch Explorer in the top left corner of the definition, which lists what the patch is made of: its properties and its operations. Inside the Thing, each of the two pads is connected to an output of Split, and those links are assigned to Split - select them, right-click and choose Assign, just like with Create. That is why they show up in Split's own color.

Back in the Application, Split shows up in the Node Browser right next to Create, and together the two work just like Vector2 (Join) and Vector2 (Split): Create bundles a Position and a Size into one Thing, Split takes it apart again. Split only reads, it never changes the Thing - from now on you can look inside any Thing at any point in your patch.
```

**Live element (x=92, y=1180, width ~1400):** The Thing definition opened: two pads with their Create inputs (white links), links from the pads to Split's outputs (Split's own color, annotated). Patch Explorer listing Create and Split. In the application: Create Thing with two input IOBoxes (Position, Size) → Split → two IOBoxes showing the values again.

### LOWER - Operations on Process Nodes

**H2 (font 15, x=92, y=1300):** `Operations on Process Nodes`

**Body (font 9, x=92, y=1337, width ~1400):**
```
The same works on your Process nodes. In the example below, the ColoredCircle has an operation called Randomize, which sets a new random Position and Size on its pads. On a Process, an operation doesn't become a node of its own: it shows up right on the ColoredCircle as a boolean pin with the operation's name, and runs when that pin is true. Each of the three ColoredCircles has its own Bang on the Randomize pin, and each Bang only changes its own circle: a member operation always works on the state of the object it is called on.

Note, that besides Randomize the ColoredCircle has two more operations, Reset and Grow, each with a pin and a link color of its own - have a look at its definition to see how colorful a patch can get.
```

**Live element (x=92, y=~1550, width ~1400):** Three ColoredCircle nodes placed in the Application, each with its own Bangs wired to its operation pins, all drawn into one renderer. ColoredCircle definition shown alongside with as many link colors as possible: Create (white), Update (gray), Randomize, Reset and Grow each in their own color (operation names provisional, chk to pick). Static, like all examples: shows the final result.

### LOWER RIGHT - Other Resources

**H3 (font 12, x=1092, y=1700):** `Other Resources`

**Body (font 9, y=1430):** `The Gray Book on Operations`
**Link (font 9 Link, y=1450):** `https://thegraybook.vvvv.org/reference/language/operations.html`

## Notes
- Static operations taught BEFORE member operations: the atom first (recognition via the math nodes), then the composite (state + belonging).
- Member operations first recognized, not built, on the Process: Create and Update named as member operations, white and gray taken as known from ch. 24, the colorful links of further operations only named (SceneWindow callback). No live element in col 3: the reader's first own color is Split, and the colorful showcase is the ColoredCircle with several operations at the end of the chapter. The SceneWindow callback picks up the joke from ch. 38.
- Operations on Process Nodes closes the chapter: the gesture learned on Split transferred to the ColoredCircle (Randomize), where the operation becomes a trigger pin instead of a node. Three circles make "works on the instance it is called on" visible. The node-vs-pin contrast is the hook for chapter 40.
- Confirmed (chk): a custom operation on a Process appears on the placed node as a boolean pin named after it, and runs on the frame it is true.
- Split is the first member operation the reader builds: it keeps the promise from ch. 38, mirrors Vector2 Join/Split, gives a visible payoff (Thing in, values out) and is read-only, so State Output and changing a Record stay fresh for chapter 40.
- Reserved colors folded into the recognition paragraph. White and gray are known from ch. 24; Dispose named but deferred to chapter 46.
- Stateless and Stateful (col 2) is where the comparison static operation vs. Process happens AND where state is defined: the difference between the two IS state, and weight (lighter tool) follows from it. Also answers why static operations can't replace the Process (stateful nodes like LFO/FlipFlop can't live in them).
- The chapter ends on operations, not on state: it closes on the colorful ColoredCircle, without a forward pointer. Chapter 40 opens with the node-vs-pin contrast itself. The "state as a value you manage yourself" thought lives in chapter 40's "A Process You Can Hold".
- COL 1 kept deliberately un-philosophical - no nodes-vs-links doctrine. (Technically values on links ARE instances/objects, and placed Processes are too.)
- Confirmed (chk): links inside a static operation stay gray, only member operations get their own colors; stateful nodes can't be used inside a static operation.
