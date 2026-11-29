# Chapter 38 — Object-Oriented Patching

**Role:** Recognition chapter. Names that the reader has used objects since ch. 10 and defined them since ch. 11. Introduces Record as the default custom data type. Plants a tiny placeholder Record ("Thing") so the chapter has a working patch. Forward-points to Class. Does NOT name mutability.

## Layout map

```
y=126     Chapter title (font 22)
y=206     Opening paragraph (full width)
y=~310    COL 1: Defining Your Own   COL 2: Objects You Already Know (+ live patch)   COL 3: A Record from Scratch (+ live patch)
y=~900    Tooltip tour (full width, live patch)
y=~1300   Closing: Records, Classes, and What's Coming (full width)
y=~1500   Other Resources (x=1092)
```

## Text content

### H1 (font 22, x=92, y=126)
```
38. Object-Oriented Patching
```

### Opening paragraph (font 9, x=92, y=206, width ~1400)
```
Almost since the beginning, we have been dealing with objects while patching in vvvv. Every Circle or Rectangle, every Material and every Float, String or Spread you have placed in your patch is an instance of a data type that someone defined somewhere. And ever since the chapter about Process Nodes you have also been defining your own - a Process node is in fact an object, with its own pins, its own behavior and its own life inside, constantly evaluating on the Update operation.

You might remember how the chapter about Update and Create closed - VL is an object-oriented programming language, and the terms Record and Class were mentioned there for the first time. Much of what you have used so far, nodes and types alike, is defined in VL, and the rest comes directly from the .NET world underneath. What makes VL unusual is that it compiles into C# in real time as you patch. You are not scripting or configuring a runtime - you are writing a compiled, typed programming language with a visual syntax. Everything you build runs as compiled .NET code, the same kind of code a C# programmer writes.

In this part of the tutorial we pick up that thread - we will name what you have been doing all along, and then unlock the rest of it. From here on you will be able to define your own data types from the ground up, give them properties and behavior, and use them to organize your patches in ways that were not possible before.
```

### COLUMN 1 - Defining Your Own

**H2 (font 15, x=92, y=310):** `Defining Your Own`

**Body (font 9, x=92, y=347):**
```
Remember the ColoredCircle from the chapter about Process Nodes? We defined it as a Process node - it had input pins for Position, Size and Color, an Update operation that drew the circle, and we placed it three times in the patch to draw three different circles.

That ColoredCircle was already an object. We didn't call it that at the time, but bundling properties and behavior into a named type with a place in the Node Browser is exactly what an object is. Every Process node you have written in this tutorial has been your own custom data type, with its own bundle of pins and behavior.

So we are not starting from zero in this part of the tutorial. We are taking what you can already do and going one step further - from defining types as Process nodes to defining them as Records. Before we get there, let's have a quick look at what objects are actually made of.
```

### COLUMN 2 - Objects You Already Know

**H2 (font 15, x=592, y=310):** `Objects You Already Know`

**Body (font 9, x=592, y=347):**
```
In vvvv, everything flowing through your patch is an object. Even a plain Float is one - VL treats every value as an object, and a Float comes with operations of its own, like turning itself into a String. The simple values you have used since the very first chapters, the Floats, Integers and Booleans, are just the smallest objects there are.

By bundling these primitive objects together, you can build more complex types on top of them. A Vector2 is exactly that - Vector2 (Join) takes an X and a Y and bundles them into one type, Vector2 (Split) on the contrary separates that bundle again. The two values travel together as one thing along a link, with their own name and their own identity in the patch.

A Circle from the chapter about Complex Types does the same on a slightly larger scale. It bundles a Center and a Radius into one type that describes a mathematical circle. It is a data type someone defined inside vvvv, with properties bundled together, operations that work on them and other nodes that use them, like CircleContainsPoint for simple hit detection. Hover over the link coming out of a Circle node and you will see its type in the tooltip, which you can also expose into your patch.
```

**Live element (x=592, y=750):** A Circle node with values feeding in, and a Hit Test operation showing the result. Two input IOBoxes, one output. The reader can hover and see "Circle" in the tooltip.

### COLUMN 3 - A Record from Scratch

**H2 (font 15, x=1092, y=310):** `A Record from Scratch`

**Body (font 9, x=1092, y=347):**
```
The default way to define your own data type in VL is using a Record. You can create a Record from the "New" menu in the Node Browser and give it a name afterwards - or simply type the name you want into the Node Browser and choose "Record" right away. It immediately shows up as a new category in the Node Browser, containing the operations of the Record. By default a Record only comes with the Create operation, but you will get to know later how to add many more of these.

Just like a Vector2 consists of two Floats, you can imagine a Record as a composition of any of the types that exist in vvvv. Each of these is called a property, a named value of any type: Floats, Strings, Vectors and even other Records. Each property can be exposed as an input pin on the Create operation, so you can fill the property with a value when you make a new instance.

In the example below we have defined a Record called Thing. It has two properties - a Position and a Size. Right-click the Thing definition and choose "Open" from the context menu to look inside. You will find two named and typed pads, one for each property, each with an input assigned to the Create operation. That is exactly why the Create node in the running patch has these input pins on top and the Thing coming out at the bottom - creating an instance fills the two pads and bundles them into one type.
```

**Live element (x=1092, y=750):** A minimal Record `Thing` (Position: Vector2, Size: Float). Its Create operation shown with two input IOBoxes and one output IOBox carrying a Thing. Definition referenced in the Patch Explorer.

### MID - Tooltip Tour

**H2 (font 15, x=92, y=900):** `Inspecting Your Record`

**Body (font 9, x=92, y=937, width ~1400):**
```
One of the nicest things about defining your own data type is that you can inspect it from anywhere in the patch, just like any built-in type. Hover over a link carrying a Thing and you will see the type name in the tooltip. As you go through the rest of this tutorial, this becomes one of the main ways to understand what is happening in your patch - every link carries a value of a known type, and every value can be inspected.

Since much of vvvv is built in VL, you can also look inside many built-in nodes and see exactly how they were defined - the same way you will define your own types in the chapters ahead. To do this, enable Browsable Packages in Quad Menu > Settings. Once on, right-click a VL-defined node and choose Definition > Open. (Some nodes are implemented in C# instead - those you cannot open this way.) I highly recommend this as a way to learn - find a node you already use and look at how it is built. But beware: opening a complex node like the SceneWindow from VL.Stride can be highly overwhelming. Don't let that discourage you - over the course of this tutorial you get to know all the building blocks to at least understand what is going on in there.
```

**Live element (x=92, y=1010):** The Thing placed in an inspection layout with annotated "hover here to see Thing" waypoints. An invitation to interact, not a new lesson.

### CLOSING - Records, Classes, and What's Coming

**H2 (font 15, x=92, y=1300):** `Records, Classes, and What's Coming`

**Body (font 9, x=92, y=1337, width ~1400):**
```
So this is the Record - the default way to define your own data type in VL, and what we will use throughout most of Part V. There is also a second flavor called Class, which is the same idea with one specific difference - Classes can be changed in place, while Records always produce a new copy when you modify them. We will get to Classes in chapter 43, where the difference will become visible and useful. Until then, every example we build will be a Record.

A side note before we move on, as it is a common cause for messy documents. When you create a Record, the definition lands wherever you happen to create it - in the Application patch or on the Definitions side of your document. It has been a while since the chapter about Process Nodes introduced that distinction, so here is the short reminder: the Application is the front side of your patch, the part that runs. The Definitions side is the back, where your custom data types, processes and operations live - and by convention, that is where definitions belong. The Patch Explorer in the top-left corner of the document shows both sides.

In the next chapters we will give our types real behavior. We will look at operations - first on a Process you already know, then on Records - and see how defining your own operations turns a bundle of properties into a properly useful thing.
```

### Other Resources (x=1092, y=1500)

**H3 (font 12):** `Other Resources`

**Body (font 9, y=1530):** `The Gray Book on Nodes`
**Link (font 9 Link, y=1550):** `https://thegraybook.vvvv.org/reference/language/nodes.html`

**Body (font 9, y=1590):** `The Gray Book on Types`
**Link (font 9 Link, y=1610):** `https://thegraybook.vvvv.org/reference/language/types.html`

## Notes
- "Thing" is a deliberate placeholder - signals the type is incidental, the concept is the point. Particle reserved for chapters 41–42.
- The "Process nodes are objects" move (Column 1) is the most important framing in the chapter.
- Forward pointer to Class is one paragraph in the closing; mutability not named yet.
- Object framing: everything is an object, primitives included - complex types arise by bundling primitive objects into bigger ones (Float → Vector2 → Circle → your own type).
