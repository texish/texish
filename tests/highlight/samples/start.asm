; where it starts
%define EXIT 60
section .data
message db "hello", 0Ah
length  equ $ - message
section .text
global _start
_start:
    mov eax, dword [rbx+4*rcx]
    rep movsb
.again:
    xor rdi, 0x1F
    jmp .again
