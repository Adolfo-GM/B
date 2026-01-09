
<img src="assets/b_logo/5.png" style="width: 200px; height: 200px;">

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

### Imports

B supports modular programming using the `import` command. You can import other B files or standard library modules (bastions) without quotes.

main.b
```brainfuck
import(hello)

>+++++++[>++++<-]>++++.<++++++++++[>+++++++++<-]>---.--------.+++.------.--------.
```

When you use `import(module)`, B matches it in the following order:
1.  **Local File**: Looks for `module.b` or `module` in the current directory.
2.  **Bastions (Standard Lib)**: Looks for `module.b` or `module` in the `bastions/` folder.

This prevents circular dependency crashes and allows you to build reusable libraries easily.

### Bastions

In B, we refer to modules/libraries as bastions. A bastion is a B program that can be imported into another B program.
This repo has a LOT of bastions that you can use to write your programs.
You can find all bastions in the [Bastions folder](bastions/readme.md).

### Running B

You can use the `b.py` file to run a B file.
```bash
python b.py main.b
```