/* where it starts */
#include "sys.h"
        .section .text
        .globl  _start
_start:
        movq    $60, %rax        # the call
        lock xaddl %eax, 8(%rdi)
1:      jne     1b
message:
        .asciz  "hello\n"
