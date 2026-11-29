# Chapter 39 — Custom Operations

**Role:** Introduce operations, static first (the atom: recognition via math nodes, first win via a small self-made computation), then member operations. Their mechanics are taught once, on the Thing Record from ch. 38 (Patch Explorer, patch, Assign, the operation colors, the operation called as a node, gated via If region or Apply pin) - then transferred to the Process node, which adds exactly one new idea: the operation as a trigger pin on a running node (Counter). The Thing is only the vehicle for the mechanics - Records get their full treatment in chapter 40, where State Input/Output and state-as-a-flowing-value are named.

## Layout map

```
y=126     Chapter title (font 22)
y=206     Opening paragraph (full width)
y=~310    COL 1: Static Operations (+ live patch)   COL 2: Operations That Belong to a Thing (+ live patch, spans former cols 2+3, reserved colors folded in)
y=~900    Adding Member Operations to Process Nodes (full width, live patch)
y=~1400   COL 1: Stateless and Stateful   COL 2: Other Resources
```

## Text content

### H1 (font 22, x=92, y=126)
```
39. Custom Operations
```

### Opening paragraph (font 9, x=92, y=206, width ~1400)
```
After the last chapter you might expect us to dive straight into Records now, but instead let's take one step back. Custom operations are a big topic of their own, and they deserve to be understood before anything else - because every object in VL, whether Process, Record or Class, can have them. Besides, they are not entirely new: ever since the chapter about Process Nodes you have relied on the Create operation, which runs once when the Process starts, and on the Update operation, which executes every frame. They are automatically part of every Process - and since you can think of a VL document as a Process on its own, they are part of every running application in vvvv as well. 

Beyond Create and Update, there are two kinds of custom operations to get to know: static and member operations. We start with the static operation - the simplest kind, standing on its own like the math nodes you have used all along. Then we move on to member operations, those that belong to a thing and work on its state. We first add one to the Thing Record from the last chapter, to learn the mechanics, and then to a Process node, where one more question appears: how do you tell an operation inside a running Process when to run? By the end of this chapter you will be able to define both kinds and call them exactly when you want.
```

### COLUMN 1 - Static Operations

**H2 (font 15, x=92, y=310):** `Static Operations`

**Body (font 9, x=92, y=347):**
```
A static operation is a named action that takes inputs, does a specific job and produces outputs. You have been using them since the chapter about Simple Math - Add, Multiply and Sin, for instance, are all static operations. A static operation may remind you of a Process node, as both abstract some functionality into a reusable node that you can spawn from the Node Browser. 

You might ask yourself: Why bother, when the Process node has served you fine so far? The difference between the two is their weight. A Process brings capabilities you won't always need: it lives in your patch as an object, occupies memory and remembers the values in its pads from one frame to the next. A static operation does none of that - it exists on its own and keeps no state, so the same inputs always produce the same outputs. If all you need is a straight computation, with nothing to remember between frames, the static operation is the lighter tool.

Defining one of your own is quick. You create a static operation via the New entry in the Node Browser, give it a name, define its inputs and outputs, and patch the computation inside. Once defined, it appears in the Node Browser just like any other built-in node, ready to use anywhere in your patch. In the example below we define one of our own - a small computation of exactly the kind that belongs in a static operation.
```

**Live element (x=92, y=900):** TBD - a static operation created via the New entry, shown being used in the patch with IOBoxes feeding its inputs. Candidate idea: `Remap` (takes a value and two ranges, maps the value from one range to the other).

### COLUMN 2 - Member Operations on the Thing (spans former cols 2+3)

**H2 (font 15, x=592, y=310):** `Operations That Belong to a Thing`

**Body (font 9, x=592, y=347, width ~900):**
```
The second kind is the member operation. It belongs to a specific object and works on its state, the values stored in the pads inside. And you have been using these too: Create and Update, the two operations every Process runs, are member operations of your Process. You can think of a member operation as a little patch inside the object that does one specific job on its state.

The best way to understand one is to build one, and the perfect candidate is already waiting: the Thing Record from the last chapter, an object for a member operation to belong to - quite literally. So far the Thing just sits there, holding a Position and a Size. Let's teach it to grow.

Open the Thing definition and turn to the Patch Explorer in the top left corner. Where the canvas shows your patch as nodes and links, the explorer is the structural view of your document: it lists what everything is made of - patches with their properties and operations, and the definitions of your document. Right now it shows exactly what the last chapter left behind: the Thing with its two properties and its Create operation. Operations are created and managed right here, so add a new one via the explorer's menu and name it Grow.

Grow needs something to do. Patch it inside the Thing definition: take the Size, add an amount to it and write the result back to the pad. Then mark those nodes and links, right-click, choose Assign and pick Grow from the list. You know this gesture from the chapter about Update and Create, where we assigned links to run on Create.

The moment you assign, the links change their color, and that color is worth a short look. Every operation in a patch gets its own color, so you can always tell which links belong to which operation. Three colors are reserved and carry a meaning the runtime understands: white is Create, which runs once when the object comes into existence - you can see it on the property links of your Thing. Gray is Update, which runs every frame - you know it from every Process you have patched. And dark red is Dispose, which runs once when an object is destroyed. We will not need Dispose until chapter 46, but it is worth knowing the third reserved color exists. Everything you define yourself, like Grow, simply gets one of the remaining colors - no reserved meaning attached, it does whatever you patched inside.

Now for the payoff. Back in the application patch, Grow appears in the Node Browser, inside the Thing category right next to Create. Place it and it works like any other node: a Thing goes in at the top, a Thing with a bigger Size comes out at the bottom. Hover the output link and the tooltip will confirm it - still a Thing, just grown.

One question remains: when does Grow run? Like every node in your patch, it executes every frame - and for an operation that changes something, that is rarely what you want. Growing should happen on an event: a click, a Bang. For that you have two tools you already know. You can place the Grow node inside an If region, so it runs only while the condition is true and the Thing passes through unchanged otherwise. Or you use Grow's Apply pin, the same boolean gate you know from working with Spreads and Dictionaries: while Apply is false, the node passes the Thing through untouched - the frame it flips to true, the operation runs. In the patch below, a Thing lives in a pad and flows through Grow and back into the pad, with a Bang on the Apply pin. Every click grows the Thing one step.
```

**Live element (x=592, y=~750):** The Thing from chapter 38 extended with a `Grow` operation (Size + amount, written back to the pad). The definition shown open alongside: property links in Create's white, Grow's links in their own color. In the application: a Thing in a pad → Grow → back into the pad, a Bang on Grow's Apply pin, IOBox/tooltip showing Size increasing per click. Optionally the same gating shown once more with an If region for comparison.

### MID - Adding Member Operations to Process Nodes

**H2 (font 15, x=92, y=900):** `Adding Member Operations to Process Nodes`

**Body (font 9, x=92, y=937, width ~1400):**
```
Back to the Process node, then, and to familiar ground. Every Process already comes with two member operations by default: Create, which runs once when the Process starts, and Update, which runs every frame. You have been patching inside member operations all along - the runtime just called them for you, on its own schedule. Adding one of your own works exactly as it did on the Thing: create the operation in the Patch Explorer, patch what it should do, mark and Assign.

Using it is where the Process goes its own way. The Thing does not run by itself, so Grow became a node that you placed and fed a Thing through. A Process needs none of that: it already sits in your patch as a running node, holding its state inside, so there is nothing to feed through. Instead, the operation shows up on the Process node itself, as a boolean pin carrying the operation's name. That pin is a gate, working just like the Apply pin on Grow: while it is false, the operation sits idle. The frame it flips to true - a Bang from a button, a mouse click, any boolean - the operation runs, working on the state inside the Process.

In the patch below we put this to work in a Process called Counter. It holds a Count value in a pad and gets two custom operations: Increment, which bumps the Count up by one, and Reset, which sets it back to zero. Each one is wired to its own Bang. Click one and the Count goes up, click the other and it snaps back to zero - Update is not involved at all, every change is trigger-driven. One piece of state, and several named ways to change it, each running only when you say so. This is the shape of a small object: some state, and a set of named operations that act on it.

Notice who controls what here. The runtime calls Create and Update on its own schedule, but Increment and Reset wait for you. This distinction - operations that run automatically versus operations you trigger - will follow us through the rest of Part V, because it separates what happens every frame from what happens on an event. And you have now seen both ways of calling a member operation: as a node you feed, on the Record, and as a pin you trigger, on the Process. In the next chapter we return to the Record and take a closer look at what actually travels through those operation nodes - and at where a Record keeps its state, if it does not run.
```

**Live element (x=92, y=1180, width ~1400):** A `Counter` Process: Count in a pad, custom operations Increment (Bang A → +1) and Reset (Bang B → 0). Two labeled Bangs wired to the operation pins on the placed Counter node. IOBox showing Count. Annotation: Update is doing nothing - all changes are trigger-driven.

### LOWER LEFT - Stateless and Stateful

**H2 (font 15, x=92, y=1400):** `Stateless and Stateful`

**Body (font 9, x=92, y=1437):**
```
The two kinds of operations in this chapter are divided by one idea that is worth naming, because it will follow us through the rest of this tutorial: state. Something is stateful when it remembers - a Process holds values in its pads across frames, and you have used exactly this since the chapter about Pads. Something is stateless when it remembers nothing - a static operation computes and forgets, the same inputs giving the same outputs every time.

Keep this pair of words in mind. A Process is stateful, its member operations work on that state, and a static operation is stateless by design. In the next chapter we return to the Record - and find a surprising third answer to the question of where state lives: not inside a running thing, but flowing through your patch as a value.

Notes:
You would ask yourself why ever use process nodes, if:
- operations are instanly inspectable by the UI
- are the lighter tool
because many nodes inside vvvv have to remember their state from one frame to the next and do much more complex tasks, and you can not use stateful nodes inside of stateless operations
```

### LOWER RIGHT - Other Resources

**H3 (font 12, x=1092, y=1400):** `Other Resources`

**Body (font 9, y=1430):** `The Gray Book on Operations`
**Link (font 9 Link, y=1450):** `https://thegraybook.vvvv.org/reference/language/operations.html`

## Notes
- Static operations taught BEFORE member operations: the atom first (recognition via the math nodes), then the composite (state + belonging + calling).
- Member operation mechanics taught ONCE, on the Thing Record from ch. 38 - the gesture (Patch Explorer, patch, Assign) is identical everywhere, so it is shown on the simplest object there is. The Process section then adds exactly one new idea: the trigger pin.
- Order within member operations: Record first (the operation as a visible node - graspable, nothing hidden), Process second (the operation as a pin on a running node). The chapter ends on the automatic-vs-triggered distinction - the spine that carries into chapter 40.
- Reserved colors no longer an own column - folded into the explainer at the moment of the first Assign, where the reader watches a color change happen. Dispose named but deferred to chapter 46.
- Grow chosen over a setter (SetPosition etc.) so chapter 40 keeps setters/getters fresh; Grow is clearly behavior, not plumbing.
- State Input/State Output deliberately NOT named here - Grow is used purely mechanically ("Thing in, grown Thing out"). Chapter 40 names the pins and the state-as-value idea.
- Stateless vs stateful named explicitly (lower left, deliberately NOT an own chapter) - the axis that carries through 40 (state as a flowing value), 43 (how state changes) and 45 (collections). Its closing line is the bridge to the Record.
- COL 1 kept deliberately un-philosophical - no nodes-vs-links doctrine. (Technically values on links ARE instances/objects, and placed Processes are too.)
- Counter introduced in the Process section, with Increment and Reset from the start - dry placeholder, clearest possible "operation changes state on a trigger."
- RIPPLE FOR CH. 40: its opening ("In the last chapter we added operations to a Process") no longer matches, and both the "Operations as Nodes" reveal and the full-width "Apply Pin Pattern" section are partly pre-empted here (Grow as a node; pad → Grow → pad with Apply). Chapter 40 needs a review pass.
