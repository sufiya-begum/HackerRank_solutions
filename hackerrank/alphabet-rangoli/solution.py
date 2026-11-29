import string
def print_rangoli(size):
    # your code goes here
    alpha = string.ascii_lowercase
    width = 4*size - 3
    lines = []
    
    for i in range(size):
        right = alpha[i:size]
        row = '-'.join(right[::-1] + right[1:])
        lines.append(row.center(width,'-'))
    print('\n'.join(lines[::-1] + lines[1:]))
if __name__ == '__main__':
    n = int(input())
    print_rangoli(n)
