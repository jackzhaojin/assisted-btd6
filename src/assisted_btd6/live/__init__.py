"""The live player: one Claude conversation kept open for the whole game.

`orders`  the short command lines Claude writes, and how they are read
`board`   what stands where, kept by the engine instead of guessed from pictures
`brief`   the words sent with each look, and the standing instructions
`mind`    the open conversation, in a thread of its own, streaming orders as they are written
`player`  the loop: look, notice, ask, carry out each order as it arrives, report back

The rule of the project holds here too: nothing in this package decides what to build. It looks,
tells Claude, and carries out orders. The only things it does unasked are safety, repeating an
order Claude gave as standing (abilities), and starting a round Claude has stopped answering about.
"""
