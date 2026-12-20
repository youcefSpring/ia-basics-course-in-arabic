# Worksheet 3, exercise 7: encoding / decoding (check)
# as --32 encodage.s -o encodage.o && objdump -d -M intel,i8086 encodage.o
.code16
.intel_syntax noprefix
# 1) encoding
mov cx, 0x1234
mov dl, 0x41
add cx, dx
mov dx, [bx+si]
mov [bx+di+8], ax
push si
pop di
inc dx
# 2) decoding: bytes given in the statement
.byte 0x89, 0xD8
.byte 0x8B, 0x4F, 0x02
.byte 0x01, 0xC3
.byte 0xB8, 0x00, 0x10
.byte 0x4B
.byte 0x53
.byte 0xCD, 0x10
