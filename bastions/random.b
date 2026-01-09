Logic: (Current Cell * 13) + 7
This transforms the current value into a pseudo random number
It requires the cell to the right to be empty

1 Ensure the next cell is empty used as temp
>[-]<

2 Move the current seed value to the temp cell
[->+<]

3 Go to the temp cell and start the multiplication loop
>
[
    4 For every 1 in temp add 13 to the original cell
    <+++++++++++++
    
    5 Decrement temp
    >-
]

6 Return to original cell and add the offset 7
<+++++++