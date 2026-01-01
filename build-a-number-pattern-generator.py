def number_pattern(n):
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    if n < 1:
        return 'Argument must be an integer greater than 0.'
    pattern = []
    for num in range(1,n+1):
        pattern.append(str(num))
    string_pattern = ' '.join(pattern)
    return string_pattern

n = 12
print(number_pattern(n))


