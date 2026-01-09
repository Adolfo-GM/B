
<img src="assets/b_logo/5.png" style="width: 100px; height: 100px;">

# B
## B Programming Language

### Welcome to B

B is an esoteric programming language based Brainfsck. B is designed to be minimalistic. The language consists of 8 simple commands, a data pointer, and an instruction pointer.

B is turing complete and can be used to write any program. It is intended to challenge and amuse programmers.

Comments can be written anywhere in the code, all characters that are not commands are ignored.

### Commands

| Command | Description |
| :---: | --- |
| `>` | Increment the data pointer (to point to the next cell to the right). |
| `<` | Decrement the data pointer (to point to the next cell to the left). |
| `+` | Increment the byte at the data pointer. |
| `-` | Decrement the byte at the data pointer. |
| `.` | Output the byte at the data pointer. |
| `,` | Accept one byte of input, storing its value in the byte at the data pointer. |
| `[` | If the byte at the data pointer is zero, then instead of moving the instruction pointer forward to the next command, jump it forward to the command after the matching `]` command. |
| `]` | If the byte at the data pointer is nonzero, then instead of moving the instruction pointer forward to the next command, jump it back to the command after the matching `[` command. |

### imports

B supports importing files using the `import` command.

hello.b
```brainfuck
+[----->+++<]>+.---.+++++++..+++.
```

main.b
```brainfuck

import("hello.b") The period inside the import command is not executed

>+++++++[>++++<-]>++++.<++++++++++[>+++++++++<-]>---.--------.+++.------.--------.

Comments can be written anywhere

```

This imports the code from hello.b right in the exact position of the import command.
The `hello.b` file prints "hello" to the console, and the rest of the `main.b` file prints "world" to the console.

### Running B

You can use the `b.py` file to run a B file.
```bash
python b.py main.b
```