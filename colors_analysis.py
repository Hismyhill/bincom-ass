# colors_analysis.py
# Generated script solving the requested tasks.
from collections import Counter
import random

days = {'MONDAY': 'GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN', 'TUESDAY': 'ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE', 'WEDNESDAY': 'GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE', 'THURSDAY': 'BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN', 'FRIDAY': 'GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE'}

def normalize_color(c):
    c = c.strip().upper()
    if c == 'BLEW':
        return 'BLUE'
    return c

def build_all_colors(days_dict):
    all_colors = []
    for s in days_dict.values():
        lst = [normalize_color(x) for x in s.split(',')]
        all_colors.extend(lst)
    return all_colors

all_colors = build_all_colors(days)
freq = Counter(all_colors)

def mean_color_by_weighted_alphabetical(freq_counter):
    unique_colors_sorted = sorted(freq_counter.keys())
    index_map = {c:i for i,c in enumerate(unique_colors_sorted)}
    total_count = sum(freq_counter.values())
    weighted_sum = sum(index_map[c] * count for c, count in freq_counter.items())
    mean_index = weighted_sum / total_count
    mean_index_rounded = int(round(mean_index))
    return unique_colors_sorted[mean_index_rounded], mean_index

def median_color_by_cumulative(freq_counter):
    total = sum(freq_counter.values())
    median_pos = (total + 1) / 2
    cum = 0
    for color in sorted(freq_counter.keys()):
        cum += freq_counter[color]
        if cum >= median_pos:
            return color
    return None

def variance_of_frequencies(freq_counter):
    counts = list(freq_counter.values())
    mean_freq = sum(counts) / len(counts)
    return sum((x-mean_freq)**2 for x in counts) / len(counts)

def prob_of_color(freq_counter, color):
    return freq_counter.get(color.upper(), 0) / sum(freq_counter.values())

# recursive search (linear and binary)
def recursive_linear_search(lst, target, index=0):
    if index >= len(lst):
        return -1
    if lst[index] == target:
        return index
    return recursive_linear_search(lst, target, index+1)

def recursive_binary_search(sorted_lst, target, lo=0, hi=None):
    if hi is None:
        hi = len(sorted_lst)-1
    if lo > hi:
        return -1
    mid = (lo+hi)//2
    if sorted_lst[mid] == target:
        return mid
    elif target < sorted_lst[mid]:
        return recursive_binary_search(sorted_lst, target, lo, mid-1)
    else:
        return recursive_binary_search(sorted_lst, target, mid+1, hi)

def random_4bit_to_decimal():
    bits = ''.join(random.choice('01') for _ in range(4))
    return bits, int(bits, 2)

def sum_first_n_fibonacci(n):
    a,b = 0,1
    total = 0
    for _ in range(n):
        total += a
        a,b = b,a+b
    return total

if __name__ == '__main__':
    print('Frequencies:', dict(freq))
    mean_color, mean_idx = mean_color_by_weighted_alphabetical(freq)
    print('Mean color (alphabetical-weighted):', mean_color)
    from collections import Counter as _C
    print('Mode:', _C(freq).most_common(1)[0])
    print('Median color (by cumulative position):', median_color_by_cumulative(freq))
    print('Variance of frequencies:', variance_of_frequencies(freq))
    print('Probability RED:', prob_of_color(freq, 'RED'))
    bits, dec = random_4bit_to_decimal()
    print('Random 4-bit:', bits, '->', dec)
    print('Sum first 50 Fibonacci numbers:', sum_first_n_fibonacci(50))

# save to postgres example function (requires psycopg2 and valid credentials)
def save_freqs_to_postgres(freq_dict, conn_params):
    """Save color frequencies to a PostgreSQL table named color_freqs.
    conn_params example: { 'host':'localhost','port':5432,'dbname':'mydb','user':'user','password':'pw' }
    Requires: pip install psycopg2-binary
    """
    import psycopg2
    conn = psycopg2.connect(**conn_params)
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS color_freqs (color TEXT PRIMARY KEY, frequency INTEGER NOT NULL)""")
    for color, count in freq_dict.items():
        cur.execute("""
            INSERT INTO color_freqs (color, frequency)
            VALUES (%s, %s)
            ON CONFLICT (color) DO UPDATE SET frequency = EXCLUDED.frequency
        """, (color, count))
    conn.commit()
    cur.close()
    conn.close()
