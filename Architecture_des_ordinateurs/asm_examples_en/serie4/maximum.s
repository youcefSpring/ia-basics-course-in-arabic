# Exercise 7: long maximum(long *array, long size)   (size >= 1)
# array in rdi, size in rsi, result in rax
.intel_syntax noprefix
.globl maximum
maximum:
    mov  rax, [rdi]                  # max <- array[0]
    mov  rcx, 1                      # index <- 1
loop_start:
    cmp  rcx, rsi                    # index < size ?
    jge  done
    mov  rdx, [rdi + rcx*8]          # rdx <- array[index]
    cmp  rdx, rax                    # array[index] > max ?
    jle  next_item
    mov  rax, rdx                    # new maximum
next_item:
    inc  rcx
    jmp  loop_start
done:
    ret
