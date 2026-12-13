# Chapter 44 — Records vs Classes

**Role:** The decision chapter. The decision tree as a DERIVATION (Records-as-default → two reasons to switch → what you give up → concrete example), not a memorized list. The Particle from chapter 42 rebuilt as a Class for comparison.

## Intro

The last chapter showed the mechanic. This chapter helps you choose. When should you reach for a Class instead of a Record? The honest answer is - less often than you might think. Records are the default for almost everything you will build in VL, and the cases where Classes are the right move are specific and worth recognizing.

We will look at the genuine reasons to choose a Class, the real costs of that choice and how to recognize the cases where it matters. By the end of this chapter you will be able to make the call confidently, instead of switching based on a hunch.

## Records as Default

VL is a functional environment at its core. Values flow through your patch from one operation to the next, each step producing a new result, and the language is designed around that flow. Records fit this design naturally. They are values. They behave the way numbers, strings and built-in types behave - passed through operations, transformed, copied along the way.

This is why Record is the default choice for almost any custom data type. The functional model is not just a style - it is how the rest of the language works. Change detection assumes values flow through the patch and that new ones differ from old ones. Caching assumes the same. Snapshots and history rely on the fact that each value is preserved at the moment it existed.

When you use a Record, you get all of this automatically. You can detect when the Record changed. You can cache results. You can hold a snapshot and compare it later. None of this requires extra work - it is what the language does when you let values flow through it.

The starting question is therefore not "should I use a Class?" The starting question is "do I have a specific reason not to use a Record?" If you cannot point at one, you almost certainly want a Record.

## When to Switch to Class

There are two reasons that are worth recognizing as a beginner.

The first is access from multiple locations. Suppose you have an object that needs to be modified from several different places in your patch - one part changes its Position, another changes its Color, a third changes its State. With a Record, each modification has to read the current Record from its pad, apply the change, and store it back. If three places are doing this in the same frame, you have to be careful about which one runs first, and the wiring gets dense. With a Class, each location simply calls the appropriate operation directly. The Class modifies itself, and every part of the patch sees the change immediately. The wiring disappears.

The second is performance. A Record copies itself on every modification. For a single Record this cost is invisible. For a thousand Records all updating every frame, the cost can add up. A Class has no such cost - it modifies itself in place. If you have measured a performance problem and traced it to object copying, switching to a Class is one tool that can help.

Notice the qualifier on the second reason - if you have measured. We will come back to this under Common Mistakes below.

## What You Give Up

The relief of not wiring back to a pad comes at a price. The features that Records give you automatically do not work the same way with Classes.

The most visible loss is change detection. The Changed node and Cache regions watch a link for changes. With a Record link, every modification produces a new value, and Changed fires. With a Class link, the link carries the same reference even when the underlying object is modified, and Changed does not fire. TobyK's mutability series (linked below) puts it well: Changed could really be called ChangedReference. It detects when a new Class instance arrives, not when the existing one is modified.

Snapshots and Undo work similarly. With Records, holding a snapshot of a value means holding that value - the Record will not change because it cannot. With Classes, holding a "snapshot" means holding a reference, and the referenced Class can be modified between when you took the snapshot and when you tried to use it. SampleHold has the same issue.

Order of operations becomes less obvious too. With Records, modifications happen serially because you explicitly wire them. With Classes, two parts of the patch can both modify the same Class instance in the same frame, and the order is sometimes determined by the execution order rather than anything visible in the patch.

You can work around all of these - patterns using BehaviourSubject, ticket counters and explicit Clone operations. But the workarounds are advanced material, and they exist to recover what Records give you for free.

**Patch:** Changed-not-firing demo. A Record in a pad with SetColor on button click → Changed fires each click. A Class in a pad with SetColor on click → Changed does not fire (reference unchanged). Labeled IOBoxes making the contrast unmissable.

## Common Mistakes

The Particle from chapter 42 works equally well as a Record or a Class - either choice produces the same result, and neither reveals a meaningful difference. That is not a failure of the example - it is the point. The Particle does not need the things a Class offers, so the choice is genuinely interchangeable there. The cases where it is not interchangeable are the ones described in the columns above.

Two patterns to watch for, both common when patchers first discover Classes.

Reaching for a Class because the Record wiring feels verbose. The wiring is not noise - it is the patch making the data flow explicit. Verbosity that you can read is more valuable than terseness that hides behavior. Switch to a Class when you have a specific reason from the columns above, not because the Record version "feels" heavier than it should.

Reaching for a Class for performance without measuring. The cost of Record copying is usually negligible. If you are unsure whether you have a performance problem, you do not have one. If you do have one, measure first - find out where the cost actually is. The answer is often a different patch structure or a mutable collection (chapter 45), not a switch from Record to Class.

## Collections Are a Separate Question

One last thing worth naming before the next chapter. The choice between Record and Class is about individual objects. There is a separate choice about collections - whether to use Spread (immutable) or SpreadBuilder (mutable) for the container that holds many of them. These two questions are independent.

You can have an immutable Spread of mutable Classes. You can have a mutable SpreadBuilder of immutable Records. Both are sensible patterns for different reasons. Chapter 45 looks at the collection question on its own terms - when to use mutable collection types, what they cost, and how they relate to object mutability.

For now, just notice that "I need performance" rarely means "I should switch from Records to Classes." It often means "I should use a mutable collection." The distinction matters.

## Other Resources

- [Mutability in vvvv Gamma - full tutorial series by TobyK](https://youtu.be/zGufG64WSF4)
- [When to pick a Process, a Record or a Class](https://forum.vvvv.org/t/when-to-pick-a-process-a-record-or-a-class/21624)

## Notes
- Decision tree as derivation, not a numbered list. "Records as Default" does the heavy lifting.
- Particle rebuild dropped - the Particle works equally as Record or Class, so the comparison reveals nothing. Brief acknowledgement placed in Common Mistakes instead.
- "What You Give Up" is the most important content - name the losses specifically (Changed, Cache, Snapshots, SampleHold, order).
- Two common mistakes only - tight and memorable.
- Beginner caveat: keep the Class section to the two reasons. Don't add stateful-internal-logic / resources / identity (intermediate+).
- Title stays "Records vs Classes" (chk), after weighing "Process, Record or Class" and "A Matter of Choice". The chapter still names the step from Process to Record or Class, as in the forum post's tree: the Process is where you start, and the reasons to leave it (bundling, all operations as nodes, creating and destroying at runtime, serialization) are collected from chs. 39–42, not taught anew. Fixes the draft's "Records are the default for almost everything": the Record is the default only once you need a data type of your own.
- Opening (chk): pick up where ch. 43 ends, with its branching example (1/2/3 vs. 3/3/3) and the restated point that immutable data is the default in vvvv, the Class the exception you choose on purpose. Ch. 43's last sentence ("when to choose it is another story, told in the chapter about Records vs Classes") hands over directly to this. To settle in the rework: how this callback and the step from Process to Record or Class share the opening.
