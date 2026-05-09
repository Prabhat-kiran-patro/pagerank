import ast
import sys

DAMPING = 0.85
THRESHOLD = 0.001

def build_transition_matrix(pages):
    number_of_pages = len(pages)
    pages_list = list(pages.keys())
    transition_matrix = [[0 for i in range(number_of_pages)] for j in range(number_of_pages)]
    
    for i in range(number_of_pages):
        for j in range(number_of_pages):
            current_page_links = pages[pages_list[i]]
            i_to_j = 1 if pages_list[j] in current_page_links or not current_page_links else 0      # 1 if link from i to j exists else 0(considers i has links to all pages when i has no outgoing links)
            number_of_outgoing_links = len(current_page_links) if current_page_links else number_of_pages

            # M[i][j] = probability of going to j from i
            transition_matrix[i][j] = (1 - DAMPING)/number_of_pages + i_to_j*DAMPING/number_of_outgoing_links

    return pages_list, transition_matrix

def pagerank_iterative(pages):
    number_of_pages = len(pages)
    pages_list, transition_matrix = build_transition_matrix(pages)
    iterations = 0
    max_diff = 0

    prob = [1/number_of_pages for i in range(number_of_pages)]                                      # initialized with uniform probabilities
    next_prob = [0 for i in range(number_of_pages)]

    while True:
        iterations += 1

        # p_next = p * M
        for i in range(number_of_pages):
            for j in range(number_of_pages):
                next_prob[i] += prob[j]*transition_matrix[j][i]

        max_diff = max(abs(prob[i] - next_prob[i]) for i in range(number_of_pages))                 # the maximum difference between previous and current probabilities

        prob, next_prob = next_prob, [0 for i in range(number_of_pages)]

        # Convergence achieved when max_diff < THRESHOLD
        if max_diff < THRESHOLD:
            final_distribution = {pages_list[i]:prob[i] for i in range(number_of_pages)}
            return iterations, final_distribution

def main():
    if len(sys.argv) != 2:
        print('Usage: python pagerank.py file')
        print('The \'file\' should have the adjacency list as a dictionary.')
        sys.exit(1)
    try:
        with open(sys.argv[1]) as f:
            pages = ast.literal_eval(f.read())
    except FileNotFoundError:
        print(f'\'{sys.argv[1]}\' not found')
        sys.exit(1)

    iterations, final_distribution = pagerank_iterative(pages)
    s = sum(final_distribution.values())
    final_distribution = sorted(final_distribution.items(), key=lambda item: item[1], reverse=True)

    for i in final_distribution:
        print(f'{i[0]}: {i[1]:.4f}')
    print(f'\niterations: {iterations}')
    print(f'sum of probabilities: {s:.1f}')

if __name__ == "__main__":
    main()