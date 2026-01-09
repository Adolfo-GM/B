<img src="../assets/bastions_logo.png" width="200" height="200">

# Bastions

Bastions are modules/libraries that can be imported into a B program.
This folder is a collection of all B standard library bastions.

## Bastion Usage

### random

```brainfuck
Set the seed (3)
+++

Run the generator (scrambles the 3 into a new number)
import(random)

Output the result (Ascii character)
.
```

The random bastion implements a linear congruential generator (LCG) algorithm.
You can set the current cell to any value and the bastion will generate a new random number based on that value.
