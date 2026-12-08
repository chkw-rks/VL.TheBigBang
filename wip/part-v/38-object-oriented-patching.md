# Chapter 38 — Object-Oriented Patching

**Role:** Recognition chapter. Names that the reader has used objects since ch. 10 and defined them since ch. 11. Introduces Record as the default custom data type. Plants a tiny placeholder Record ("Thing") so the chapter has a working patch. Forward-points to Class. Does NOT name mutability.

## Intro

You might remember how the chapter about Update and Create closed - VL is an object-oriented programming language, and back then the terms Record and Class came up for the first time. To see where they come from, we have to take a quick look under the hood: vvvv and VL are built on .NET, a programming platform maintained by Microsoft. 

Many of the nodes you use in vvvv are in fact .NET types and operations that VL makes available to you - and it also works the other way round: everything you patch is compiled into C#, the main language of the .NET world, in real time. In other words, patching is real programming. The nodes and links you draw are turned into the same kind of code a C# programmer writes by hand. So it is only natural that VL and C# speak the same language, down to words like Record and Class. 

In this part of the tutorial we pick up that thread - we will name what you have been doing all along, and then take it a lot further. From here on you will be able to define your own data types from the ground up, give them properties and behavior, and use them to keep your patches tidy, or to create new objects on the fly while your program is running.

## Defining Your Own

Remember the ColoredCircle from the chapter about Process Nodes? We defined it as a Process node - it had input pins for Position, Size and Color, an Update operation that drew the circle, and we placed it three times in the patch to draw three different circles.

Each of those three circles was already an object, we just didn't call it that back then. The ColoredCircle definition is the data type, a blueprint describing what a colored circle is made of and what it does. Every node you then created from it is an object built from that blueprint, also called an instance of that type: one shared data type, three instances of it, each with its own Position, Size and Color.

## Objects You Already Know

In fact, not only Process nodes are objects: everything flowing through your patch is one, too. Even a plain Float comes with operations of its own, like turning itself into a String. The simple values you have used since the very first chapters, the Floats, Integers and Booleans, are just the smallest objects available.

By bundling these so-called primitive objects, you can build more complex types on top of them. A Vector2 is a really good example of this - Vector2 (Join) takes an X and a Y and bundles them into one Vector2, and Vector2 (Split) takes that bundle apart again. The two values travel together as one thing along a link, with a name of its own in the patch.

The Circle from the chapter about Complex Types does the same on a slightly larger scale. It bundles a Center and a Radius into one type that describes a mathematical circle, and since the Center is a Vector2, that makes it a bundle inside a bundle. And just like the Float, it comes with operations of its own and other nodes that work with it, like CircleContainsPoint for simple hit detection.

**Patch:** A Circle node with values feeding in, and a CircleContainsPoint node checking whether a point lies inside the circle. Two input IOBoxes, one output showing the result.

## A Record from Scratch

The default way to define your own data type in VL is a Record. Just like a Vector2 bundles two Floats, you can imagine it as a bundle of properties: named values of any type that exists in vvvv, like Floats, Strings, Vectors and even other Records. To define a new Record, simply type the name you want into the Node Browser and choose "Record". It lands in your patch as an empty definition and at the same time shows up as a new category in the Node Browser, which by default only holds the Create operation.

In the example below we have defined a Record called Thing, with two properties - a Position and a Size. Right-click the Thing definition and choose "Open" to look inside. You will find a named and typed pad for each property, connected to an input pin assigned to the Create operation. That is exactly why the Create node in the running patch has these input pins on top and the Thing coming out at the bottom - creating an instance fills the two pads and bundles them into one Thing.

You might be missing the counterpart to Create here, a Split like Vector2 (Split), which hands you the properties back. A Record doesn't come with one by itself, but we will add it in the next chapter.

**Patch:** A minimal Record `Thing` (Position: Vector2, Size: Float). Its Create operation shown with two input IOBoxes and one output IOBox carrying a Thing.

## Inspecting Types and Nodes

One of the nicest things about defining your own data type is that you can inspect it from anywhere in the patch, just like any built-in type. Hover over a link carrying a Thing and you will see the type name in the tooltip. As you go through the rest of this tutorial, this becomes one of the main ways to understand what is happening in your patch.

Since much of vvvv is built in VL itself, you can open many built-in nodes the same way you opened the Thing, and see how they were defined. Enable Browsable Packages in Quad Menu > Settings, then right-click a node and choose Definition > Open. I highly recommend this as a way to learn: start with nodes you already know well, like the LFO or the Damper, and have a look at how they are built. Just don't start with something like the SceneWindow, which can be quite overwhelming - and yes, now that I've said it, I know exactly which node you will open first. By the end of this tutorial you will know enough of the building blocks to find your way around even in there.

**Patch:** The Thing placed in an inspection layout with annotated "hover here to see Thing" waypoints. An invitation to interact, not a new lesson.

## Records, Classes, and What's Coming

So this is the Record. In the next chapters we will give our types real behavior, and see how defining our own operations turns a bundle of properties into something properly useful. As mentioned at the beginning, there is also a second flavor called Class, which we will take a closer look at later. Until then, every new type we define will be a Record.

A side note before we move on, about a common cause of messy documents. When you define a Record, the definition lands wherever you happen to create it - in the Application patch or on the Definitions side of your document. It has been a while since the chapter about Process Nodes introduced that distinction, so here is the short reminder: the Application is the front side of your document, the one vvvv executes. The Definitions side is the back, where your custom data types, processes and operations live, which is also where your Record definitions normally belong. We only break this convention in the tutorial patches, so you can see the definitions right next to the examples.

## Other Resources

- [The Gray Book on Nodes](https://thegraybook.vvvv.org/reference/language/nodes.html)
- [The Gray Book on Types](https://thegraybook.vvvv.org/reference/language/types.html)

## Notes
- "Thing" is a deliberate placeholder - signals the type is incidental, the concept is the point. Particle reserved for chapters 41–42.
- The "Process nodes are objects" move ("Defining Your Own") is the most important framing in the chapter.
- Forward pointer to Class is one paragraph in the closing; mutability not named yet.
- Object framing: everything is an object, primitives included - complex types arise by bundling primitive objects into bigger ones (Float → Vector2 → Circle → your own type).
