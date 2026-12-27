# Campus library manager

This program requires Python 3.12 or later and no external packages. Run it from
this folder with `python3 main.py`, or `python main.py` on Windows. The example
output from the final run is in `output.txt`.

## Why is `LibraryItem` abstract, and what if `DVD` omits `late_fee()`?

`LibraryItem` defines shared item behavior while requiring each concrete item
type to implement its own late-fee calculation. If `DVD` does not implement
`late_fee()`, it remains abstract and attempting to instantiate it raises
`TypeError`.

## What happens when accessing `item.__available` externally?

The access raises `AttributeError` because Python name-mangles the double-underscore
attribute to include the class name. Use `is_available()` to read the state
through its public interface rather than depending on that internal name.

## How do `LibraryItem.total_items` and `self.title` differ?

`LibraryItem.total_items` is a class attribute shared across item types and
counts the items created. `self.title` is an instance attribute, so each item
stores its own title.

Late-day values cannot be negative; an invalid value raises `ValueError` without
returning the item or changing its availability.
