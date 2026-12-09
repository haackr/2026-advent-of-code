def generate_password_string(seed, iter, start, pass_len):
    append_string = seed[iter - 1 : 2 * iter - 1]
    append_string = append_string[::-1]
    new_seed = seed + append_string
    # print(f"adding {append_string} to make {new_seed}")
    if len(new_seed) >= start + pass_len:
        return new_seed[start - 1 : start + pass_len - 1]
    else:
        return generate_password_string(new_seed, iter + 1, start, pass_len)


print(generate_password_string("abcde", 1, 60, 8))
print(generate_password_string("krdhjtcf", 1, 1589, 16))
