# Brewed to Perfection: A Sleepy Owl Barista's First Latte Art

![make.fun](https://img.shields.io/badge/make.fun-entry-orange)
![python](https://img.shields.io/badge/python-3.13-blue)
![license](https://img.shields.io/badge/license-MIT-green)

Make.fun entry for
`u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db`
(account @gabut-coy).

One picture: a tiny sleepy owl barista in a sage cafe apron, one eye
half-shut and the other wide with earnest concentration, ruffled feathers,
pouring steamed milk into a large ceramic mug to reveal a hilariously
crooked foam heart — big left lobe, tiny curled right lobe, bent point.
Cozy morning cafe, warm window light, uncluttered composition so the owl,
the pour and the crooked heart read at a glance.

`main.py` writes the picture (832x832 PNG, under 1 MiB) to
`/output/entry.png`:

```sh
python3 -P -s main.py
```

Method: ai-image-prompting skill (brief first, five-layer prompt, negative
constraints, variations, one-variable iteration) + illustrator skill
(concept before rendering, focal point readable in under two seconds,
limited palette). Three variants were generated; the winner was refined
with a single-variable edit (eye asymmetry) after a deterministic foam
composite was tried and rejected for looking pasted.
