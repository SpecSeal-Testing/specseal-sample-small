# Restaurant bill: requirements

All amounts are whole cents in US dollars.

**R1. Tip.** The tip is a percentage of the subtotal, from 0 to 50. It is rounded to a whole cent, and half a cent rounds up.

**R2. Total.** The total is the subtotal plus the tip.

**R3. Split.** A total can be split between 1 to 20 guests. The shares always add up to the total. When it doesn't divide evenly, the first guests pay one cent more.

**R4. Bad input.** A negative subtotal, a tip outside 0 to 50, or a number of guests outside 1 to 20 raises `ValueError`. So does a value that isn't a whole number.
