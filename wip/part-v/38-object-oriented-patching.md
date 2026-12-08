# Chapter 38 — Object-Oriented Patching

**Role:** Recognition chapter. Names that the reader has used objects since ch. 10 and defined them since ch. 11. Introduces Record as the default custom data type. Plants a tiny placeholder Record ("Thing") so the chapter has a working patch. Forward-points to Class. Does NOT name mutability.

## Intro

You might remember how the chapter about Update and Create closed - VL is an object-oriented programming language, and the terms Record and Class came up for the first time. Both are borrowed from .NET, the world VL is built on. Many nodes and types are defined in VL itself, the rest come straight from .NET, and everything you patch compiles into C# in real time. In other words, patching is real programming: the nodes and links you draw are turned into the same kind of code a C# programmer writes by hand. So it is only natural that VL and C# speak the same language, down to words like Record and Class.

In this part of the tutorial we pick up that thread - we will name what you have been doing all along, and then unlock the rest of it. From here on you will be able to define your own data types from the ground up, give them properties and behavior, and use them to organize your patches in ways that were not possible before.

## Defining Your Own

Remember the ColoredCircle from the chapter about Process Nodes? We defined it as a Process node - it had input pins for Position, Size and Color, an Update operation that drew the circle, and we placed it three times in the patch to draw three different circles.

Each of those three circles was already an object, we just didn't call it that back then. The ColoredCircle definition is the data type, a blueprint describing what a colored circle is made of and what it does. Every node you place from it is an object built from that blueprint, also called an instance of that type - both words mean the same thing: one shared data type, three instances of it, each with its own Position, Size and Color. The same goes for every Process you have defined in this tutorial.

## Objects You Already Know

In vvvv, everything flowing through your patch is an object. Even a plain Float is one - VL treats every value as an object, and a Float comes with operations of its own, like turning itself into a String. The simple values you have used since the very first chapters, the Floats, Integers and Booleans, are just the smallest objects available.

By bundling these primitive objects together, you can build more complex types on top of them. A Vector2 is exactly that - Vector2 (Join) takes an X and a Y and bundles them into one Vector2, and Vector2 (Split) takes that bundle apart again. The two values travel together as one thing along a link, with a name and an identity of its own in the patch.

The Circle from the chapter about Complex Types does the same on a slightly larger scale. It bundles a Center and a Radius into one type that describes a mathematical circle. It is a data type defined inside vvvv, with bundled properties, operations that work on them and other nodes that use them, like CircleContainsPoint for simple hit detection. Hover over the link coming out of a Circle node and you will see its type in the tooltip. Connect an IOBox to it and it shows you the same, right in your patch.

**Patch:** A Circle node with values feeding in, and a CircleContainsPoint node checking whether a point lies inside the circle. Two input IOBoxes, one output showing the result. The reader can hover and see "Circle" in the tooltip.

## A Record from Scratch

The default way to define your own complex data type in VL is using a Record. You can create it from the "New" menu in the Node Browser and give it a name afterwards - or simply type the name you want into the Node Browser and choose "Record" right away. It lands in your patch as an empty definition, ready to be filled with properties, and at the same time shows up as a new category in the Node Browser. By default that category only holds the Create operation, but you will get to know later how to add many more.

Just like a Vector2 consists of two Floats, you can imagine a Record as a composition of any of the types that exist in vvvv. Each of these is called a property, a named value of any type: Floats, Strings, Vectors and even other Records. Each property can be exposed as an input pin on the Create operation, so you can fill the property with a value when you make a new instance.

In the example below we have defined a Record called Thing. It has two properties - a Position and a Size. Right-click the Thing definition and choose "Open" from the context menu to look inside. You will find two named and typed pads, one for each property, each connected to an input pin assigned to the Create operation. That is exactly why the Create node in the running patch has these input pins on top and the Thing coming out at the bottom - creating an instance fills the two pads and bundles them into one Thing.

You might be missing the counterpart to Create here, a Split like the one on the Vector2 that hands you the properties back. A Record doesn't come with one by itself, but we will add it in the next chapter.

**Patch:** A minimal Record `Thing` (Position: Vector2, Size: Float). Its Create operation shown with two input IOBoxes and one output IOBox carrying a Thing.

## Inspecting Your Record

One of the nicest things about defining your own data type is that you can inspect it from anywhere in the patch, just like any built-in type. Hover over a link carrying a Thing and you will see the type name in the tooltip. As you go through the rest of this tutorial, this becomes one of the main ways to understand what is happening in your patch - every link carries a value of a known type, and every value can be inspected.

Since much of vvvv is built in VL, you can also look inside many built-in nodes and see how they were defined. Enable Browsable Packages in Quad Menu > Settings, then right-click a node and choose Definition > Open. I highly recommend this as a way to learn: start with nodes you already know well, like the LFO or the Damper, and have a look at how they are built. Just don't start with something like the SceneWindow, which can be quite overwhelming - and yes, now that I've said it, I know exactly which node you will open first. By the end of this tutorial you will know enough of the building blocks to find your way around even in there.

**Patch:** The Thing placed in an inspection layout with annotated "hover here to see Thing" waypoints. An invitation to interact, not a new lesson.

## Records, Classes, and What's Coming

So this is the Record - the default way to define your own data type in VL, and what we will use throughout most of Part V. There is also a second flavor called Class, which is the same idea with one specific difference - Classes can be changed in place, while Records always produce a new copy when you modify them. Classes get a chapter of their own later on, where the difference will become visible and useful. Until then, every new type we define will be a Record.

A side note before we move on, about a common cause of messy documents. When you create a Record, the definition lands wherever you happen to create it - in the Application patch or on the Definitions side of your document. It has been a while since the chapter about Process Nodes introduced that distinction, so here is the short reminder: the Application is the front side of your document, the one vvvv executes. The Definitions side is the back, where your custom data types, processes and operations live - and by convention, that is where definitions belong. You can switch between the two sides from the Document menu.

In the next chapters we will give our types real behavior, and see how defining your own operations turns a bundle of properties into something properly useful.

## Other Resources

- [The Gray Book on Nodes](https://thegraybook.vvvv.org/reference/language/nodes.html)
- [The Gray Book on Types](https://thegraybook.vvvv.org/reference/language/types.html)

## Notes
- "Thing" is a deliberate placeholder - signals the type is incidental, the concept is the point. Particle reserved for chapters 41–42.
- The "Process nodes are objects" move ("Defining Your Own") is the most important framing in the chapter.
- Forward pointer to Class is one paragraph in the closing; mutability not named yet.
- Object framing: everything is an object, primitives included - complex types arise by bundling primitive objects into bigger ones (Float → Vector2 → Circle → your own type).
