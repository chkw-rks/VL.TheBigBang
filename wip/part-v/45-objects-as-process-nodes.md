# Chapter 45 — Objects as Process Nodes

**Role:** The closer of Part V. Operations on Process Nodes (moved from ch. 39) introduce the Process Node section of the Patch Explorer, and the same step turns a data type of your own into a Process node (the Thing from ch. 40 drifting by itself). Closing the Circle: a Process decides its own mutability, enabling a Record or a Class lets you decide it, with full control over pins and State Output. Looking Back at Part V ends on a full stop.

## Intro

In the chapter about Object-Oriented Patching you learned that your Process nodes have been objects all along. In this last chapter of the part, it works the other way round, and your own Records and Classes become Process nodes.

## Operations on Process Nodes

Your Process nodes can have operations of their own as well, and you add them to the type the same way as Split in the chapter about Custom Operations. A Process just offers one more step: activate the operation under "Process Node" in the Patch Explorer, and it is made available right on the placed node itself, as a boolean pin named after it, which runs the operation when it is true.

In the example below, the ColoredCircle has an operation called Randomize, which sets a new random Position and Size on its pads. Each of the three ColoredCircles has its own Bang on the Randomize pin, and each Bang only changes its own circle: a member operation always works on the state of the object it is called on.

Note, that Create and Update are already activated under "Process Node" in the ColoredCircle, which is how vvvv knows to call them for you.

**Patch:** Three ColoredCircle nodes placed in the Application, each with its own Bang wired to its Randomize pin, all drawn into one renderer. ColoredCircle definition shown alongside: Create (white), Update (gray) and Randomize in its own color, with the Patch Explorer showing Create, Update and Randomize activated under "Process Node".

## Enabling a Data Type as a Process

So far, you have used the Thing from the chapter about Records and Immutability as data: you created it, kept it in a pad and placed its Update between the two pads, because nobody calls it for you. But any data type of your own, a Record just as well as a Class, can become a Process node, and it takes the same step as Randomize: activate its operations under "Process Node" in the Patch Explorer, and the Thing can be placed in your patch like any other Process node.

Placed like that, the node is the Thing itself: vvvv creates it when you place the node, calls its Update every frame and a Dispose, if it has one, when you delete the node, just like with the ColoredCircle or the Logger. In the example below, the Thing drifts all by itself, with no pads and no Update node to place.

**Patch:** The Thing definition with Create, Update, the setter SetPosition and the getter Position activated under "Process Node" in the Patch Explorer. In the Application: the Thing placed as a node, SetPosition's input and Position's output as pins on it, the Position output going into an IOBox that keeps changing.

## Closing the Circle

With a Process node defined as such, you never get to choose whether it is mutable or immutable: it decides that for itself, and whoever places it doesn't have to care. With a Record or a Class enabled as a Process, you get a Process node all the same, but the choice is yours.

In fact, many of the nodes that come with vvvv are set up exactly like this, because it gives you full control over a Process node. Besides choosing whether it is mutable, you decide which of its operations show up as pins, and you can even give it a State Output, which hands its state, the instance living inside the node, on to the rest of your patch, so you can set its properties further downstream if necessary.

**Patch:** Pending (chk): a Record and/or a Class enabled as a Process with its State Output shown, once tested in vvvv.

## Looking Back at Part V

Part V started with the insight that your Process nodes have been objects all along, and it ends with objects of your own becoming Process nodes. In between, you defined your own data types, gave them properties and operations, bundled values that belong together and created and destroyed objects while your patch is running. You also learned why Records are immutable and Classes are not, and when to choose which.

That was a lot to take in, so take your time with it. Process, Record and Class turn out to be one family: all three define objects, and all three can live in your patch as a Process node. They only differ in how much of the work vvvv does for you, and how much of it you decide yourself. From here on, you are no longer just a patcher who uses what vvvv provides, but one who extends it with building blocks of your own.

## Other Resources

- [The Gray Book on Operations and Lifecycle](https://thegraybook.vvvv.org/reference/language/operations.html)
- [Mutability - Architecture and Design Patterns by TobyK](https://youtu.be/zGufG64WSF4)

## Notes
- The Create/Update/Dispose life arc quietly honors the "Origin of Life" theme.
- No forward pointer to Part VI (chk): the chapter ends on a rewarding full stop, without raising expectations.
- To state in this chapter (chk): a Process decides for itself whether it is mutable or immutable, and whoever uses it doesn't have to care. Enabling a Record or a Class as a Process is how you make that decision yourself. Earlier chapters deliberately leave Process mutability unnamed.
- "Operations on Process Nodes" moved here from chapter 39 (chk) and opens the chapter after the Intro: it introduces the Process Node section of the Patch Explorer, and enabling a Record or a Class as a Process is the same step for the whole type. Reset and Grow cut (chk): they closed the colors topic in ch. 39 and are a detour here. In their place, the note that Create and Update are already activated under "Process Node" (TO CHECK in vvvv), which sets up activating them for the Thing.
- Confirmed (chk): a custom operation on a Process appears on the placed node as a boolean pin named after it, and runs on the frame it is true - but only if it has been added via the Patch Explorer and activated under "Process Node". With a State Output, a Process's operations can also be placed as nodes of their own, so never claim an operation on a Process can't be a node.
- ColoredCircle internals: since ch. 24 (Update and Create) it has pads for Position and Size, set randomly on Create. Randomize, Reset and Grow write into these pads (the ch. 11 version with Update input pins would overwrite the changes every frame). Randomize changes a Process's pads: don't use it as a mutability example (see ch. 43 notes).
- Dispose is now introduced in chapter 39 with its own example (chk), and chapter 40's Update section says that nobody calls it for you on a Record. Here it only needs saying that an enabled Record or Class gets Create, Update and Dispose called by vvvv, like any Process. "Dispose, Properly Demonstrated" and "When Dispose Fires" removed (chk).
- "A Mode We Have Not Used", "Enabling Process Behavior" and the Counter folded into "Enabling a Data Type as a Process" (chk, heading names neither Record nor Class alone), with the Thing from ch. 40 drifting by itself. Confirmed (chk): for the Thing, Create, Update, a setter and a getter are activated under "Process Node", and they become the placed node's pins. Left out (chk): that the type can still be used as data elsewhere.
- "When to Reach For It" rewritten as "Closing the Circle" (chk): a Process decides its own mutability, enabling a Record or a Class lets you decide it, the repetition of Create, Update and Dispose being set up for you cut (chk), as the section before says it; many vvvv nodes are built like this (full control: mutability, pins, State Output). The "when not" paragraph (many instances at runtime stay data) cut (chk): chs. 42 and 44 already make that point. Singletons, "place-and-forget" and "Mixing the two... does not work" dropped.
- TO CHECK in vvvv (chk): setting properties downstream through the State Output of an enabled type. Expected to change the instance inside the node only with a Class (with a Record, a setter hands out a new Record), but unconfirmed. The section's patch waits for this.
- "The Family Revealed" folded into "Looking Back at Part V" (chk): look back, the one-family point in a short paragraph, no forward pointer. "Reference semantics", "the mutability fork" and "The unity was always there" dropped.
- Structure (chk): Intro, Operations on Process Nodes, Enabling a Data Type as a Process, Closing the Circle, Looking Back at Part V. The Intro is two sentences without a recap (chk), since Looking Back does that, and leads straight into the first section. Facts (chk): the setting is "Process Node" in the Patch Explorer, not "Enable as Process"; Records and Classes can both have a Dispose; dark red; cut "Mixing the two... does not work"; the console is fine.
