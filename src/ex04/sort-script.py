#python -m cProfile -o profile_stats financial.py 'MSFT' 'Total Revenue'
import pstats

stats = pstats.Stats('profile_stats')

stats.sort_stats('cumulative')
stats.print_stats(5)

with open('pstats-cumulative.txt', 'w') as f:
    stats.stream = f
    stats.print_stats(5)