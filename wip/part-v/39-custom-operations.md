# Chapter 39 — Custom Operations

**Role:** Introduce operations, static first (the atom: recognition via math nodes, first win via a small self-made computation), then member operations. Member operations are first recognized on the Process (Create and Update, the operation colors), then the reader builds the first one of their own: Split on the Thing from ch. 38 (Patch Explorer, patch, Assign, its own color, the operation as a node). Split is read-only on purpose - why Record operations are nodes, State Input/Output and operations that change a Record follow in chapter 40.

## Intro

A data type is a blueprint of what something is made of and what it does - and while our Thing from the last chapter already has its properties, it can't do anything yet apart from being created.

That is what operations are for - little named building blocks that do one specific job whenever they are called. You have met two of them already: Create and Update, the two every vvvv document and every Process node comes with automatically. Besides these, you can define operations of your own, and they come in two kinds: static operations, which stand on their own, and member operations, which belong to one of your types. Let's start with the simpler one.

## Static Operations

A static operation simply takes inputs and produces outputs. You have been using them since the chapter about Simple Math - Add, Multiply and Sin, for instance, are all static operations. A static operation may remind you of a Process node, as both abstract some functionality into a reusable node that you can place from the Node Browser.

Defining one of your own is quick: simply type the name you want into the Node Browser and choose "Operation", define its inputs and outputs, and patch the computation inside. Once defined, it appears in the Node Browser just like any built-in node, ready to use anywhere in your patch. In the example below, the Area operation takes a Radius and hands you the area of the circle: the Radius to the power of two, multiplied by Pi - a small addition to the standard library that you can reuse in other documents and projects as well.

**Patch:** The static operation Area opened: Radius → Pow (Exponent 2) → multiplied by Pi → Output, all links gray. In the Application: a Radius IOBox (2.00) → Area → IOBox showing 12.57. Built (chk).

## Stateful & Stateless

You might ask yourself: why bother with static operations, when a Process has served you fine so far? The difference is state - a Process lives in your patch as an object and remembers the values in its pads from one frame to the next. These remembered values are what we call its state, and something that remembers is called stateful. A static operation remembers nothing: it just computes, the same inputs always giving the same outputs. It is stateless, and that makes it the lighter tool. For a quick computation, that is all you need.

Still, static operations can't replace the Process everywhere, because a lot of what you patch has to remember something. An LFO needs to know where it was in the last frame, a FlipFlop whether it is on or off, a SceneWindow its current setup. These are stateful nodes, and you can easily spot them in your patch: they have a little bar at their top and bottom edge, which stateless nodes like Add - or your own Area operation - don't.

Also, since a static operation can't hold any state itself, you can't use stateful nodes inside it either - vvvv warns you if you try. So as soon as something has to be carried from one frame to the next, reach for a Process, which sets up its state for you automatically.

**Patch:** Two nodes side by side, no wiring: an LFO (bars at top and bottom edge) and an Add (no bars).

## Member Operations

The second kind is the member operation, and you have in fact already defined some: Create and Update of the ColoredCircle, like those of every Process node, are member operations. A member operation lives inside the type itself and works on the state of its objects - unlike Area, which only gets a Radius handed in.

Just like the links of Create are white and those of Update gray, every member operation gets a color of its own. And if you opened the SceneWindow after the last chapter (of course you did), you have probably seen links in all kinds of colors in there. Now you know what they mean.

So let's add a member operation of our own and keep the promise from the last chapter: a Split for the Thing. You add it via the Patch Explorer in the top left corner of the definition, which lists the Thing's properties and operations. Inside the Thing, each of the two pads is connected to an output of Split, and those links are assigned to Split - select them, right-click and choose Assign, just like with Create. That is why they show up in Split's own color.

Back in the Application, Split shows up in the Node Browser right next to Create, and the two work just like Vector2 (Join) and Vector2 (Split). Split only reads, it never changes the Thing - from now on you can look inside any Thing at any point in your patch.

**Patch:** The Thing definition opened: two pads with their Create inputs (white links), links from the pads to Split's outputs (Split's own color, annotated). Patch Explorer listing Create and Split. In the application: Create Thing with two input IOBoxes (Position, Size) → Split → two IOBoxes showing the values again.

## Operations on Process Nodes

Your Process nodes can have operations of their own as well, and you add them to the type the same way as Split. A Process just offers one more step: activate the operation under "Process Node" in the Patch Explorer, and it is made available right on the placed node itself, as a boolean pin named after it, which runs the operation when it is true.

In the example below, the ColoredCircle has an operation called Randomize, which sets a new random Position and Size on its pads. Each of the three ColoredCircles has its own Bang on the Randomize pin, and each Bang only changes its own circle: a member operation always works on the state of the object it is called on.

Note, that besides Randomize the ColoredCircle has two more operations, Reset and Grow, each with a pin and a link color of its own - have a look at its definition to see how colorful a patch can get.

**Patch:** Three ColoredCircle nodes placed in the Application, each with its own Bangs wired to its operation pins, all drawn into one renderer. ColoredCircle definition shown alongside with as many link colors as possible: Create (white), Update (gray), Randomize, Reset and Grow each in their own color (operation names provisional, chk to pick). Static, like all examples: shows the final result.

## Other Resources

- [The Gray Book on Operations](https://thegraybook.vvvv.org/reference/language/operations.html)

## Notes
- Area (Radius in, area out) is the first own static operation: a computation every reader knows, not shipped by vvvv. One version only; it also sets up the contrast in "Member Operations": a static operation gets values handed in, a member operation lives inside the type.
- Static operations taught BEFORE member operations: the atom first (recognition via the math nodes), then the composite (state + belonging).
- Member operations first recognized, not built, on the Process: Create and Update named as member operations, white and gray taken as known from ch. 24, the colorful links of further operations only named (SceneWindow callback). "Member Operations" and "Adding Split" merged into one section: recognition and the first own operation share one patch, and the reader's first own color is Split. The colorful showcase is the ColoredCircle with several operations at the end of the chapter. The SceneWindow callback picks up the joke from ch. 38.
- Operations on Process Nodes closes the chapter: the gesture learned on Split transferred to the ColoredCircle (Randomize), where the operation shows up as a trigger pin on the placed node. Three circles make "works on the instance it is called on" visible. The node-vs-pin contrast is the hook for chapter 40.
- The "one more step" (activating an operation under "Process Node") is the same move chapter 46 makes with a Record ("Enable as Process"): keep the wording compatible so chapter 46 can call back to it. No forward pointer in the text.
- Confirmed (chk): a custom operation on a Process appears on the placed node as a boolean pin named after it, and runs on the frame it is true - but only if it has been added via the Patch Explorer and activated under "Process Node". With a State Output, a Process's operations can also be placed as nodes of their own, so never claim an operation on a Process can't be a node.
- ColoredCircle internals: since ch. 24 (Update and Create) it has pads for Position and Size, set randomly on Create. Randomize, Reset and Grow write into these pads, so the ch. 39 version matches what the reader knows (the ch. 11 version with Update input pins would overwrite the changes every frame).
- Split is the first member operation the reader builds: it keeps the promise from ch. 38, mirrors Vector2 Join/Split, gives a visible payoff (Thing in, values out) and is read-only, so State Output and changing a Record stay fresh for chapter 40.
- White and gray are known from ch. 24. Dispose and its reserved dark red are not mentioned here; Dispose is first named in chapter 42 ("A Note on Dispose") and properly introduced in chapter 46.
- "Stateful & Stateless" is where the comparison static operation vs. Process happens AND where state is defined: the difference between the two IS state, and weight (lighter tool) follows from it. Also answers why static operations can't replace the Process (stateful nodes like LFO/FlipFlop can't live in them).
- The chapter ends on operations, not on state: it closes on the colorful ColoredCircle, without a forward pointer. Chapter 40 makes the Process-vs-Record contrast after a short recap Intro. The "state as a value you manage yourself" thought lives in chapter 40's "Where a Record Lives".
- "Static Operations" kept deliberately un-philosophical - no nodes-vs-links doctrine. (Technically values on links ARE instances/objects, and placed Processes are too.)
- Confirmed (chk): links inside a static operation stay gray, only member operations get their own colors; stateful nodes can't be used inside a static operation.
