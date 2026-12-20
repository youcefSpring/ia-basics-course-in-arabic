# long total(long *array, long size) : sum of the elements of an array
.intel_syntax noprefix
.globl total
total:
    xor  rax, rax                    # total <- 0
    xor  rcx, rcx                    # index <- 0
loop_start:
    cmp  rcx, rsi                    # index < size ?
    jge  done
    add  rax, [rdi + rcx*8]          # addressing base + index*8
    inc  rcx
    jmp  loop_start
done:
    ret
