def solve_single_case(n, s):
    n0 = s.count('0')
    n1 = n - n0
    D = n0 - n1
    
    # If count difference between 0s and 1s exceeds 2, it's impossible.
    if abs(D) > 2:
        return -1
    
    # L0: Max alternating subsequence length starting with '0'
    l0 = 0
    expected = '0'
    for char in s:
        if char == expected:
            l0 += 1
            expected = '1' if expected == '0' else '0'
            
    # L1: Max alternating subsequence length starting with '1'
    l1 = 0
    expected = '1'
    for char in s:
        if char == expected:
            l1 += 1
            expected = '1' if expected == '0' else '0'
    
    max_len = -1
    
    # Check allowed v values in {-1, 0, 1}
    for v in (-1, 0, 1):
        if abs(D - v) <= 1:
            if v == 0:
                # Even length subsequence (m0 - m1 = 0)
                len_even_0 = l0 if l0 % 2 == 0 else l0 - 1
                len_even_1 = l1 if l1 % 2 == 0 else l1 - 1
                best_even = max(len_even_0, len_even_1)
                if best_even > 0:
                    max_len = max(max_len, best_even)
            elif v == 1:
                # Odd length subsequence starting with '0' (m0 - m1 = 1)
                best_odd0 = l0 if l0 % 2 == 1 else l0 - 1
                if best_odd0 > 0:
                    max_len = max(max_len, best_odd0)
            elif v == -1:
                # Odd length subsequence starting with '1' (m0 - m1 = -1)
                best_odd1 = l1 if l1 % 2 == 1 else l1 - 1
                if best_odd1 > 0:
                    max_len = max(max_len, best_odd1)
                    
    return n - max_len if max_len != -1 else -1


if __name__ == '__main__':
    t = int(input().strip())  # Number of test cases
    for _ in range(t):
        n = int(input().strip())  # Length of string
        s = input().strip()       # Binary string
        print(solve_single_case(n, s))