def assign_good_and_evil(graph):
    labeling = {}

    for start in graph.nodes():
        if start not in labeling:
            labeling[start] = 'good'
            queue = [start]

            while queue:
                curr = queue.pop(0)
                curr_label = labeling[curr]
                opposite = 'evil' if curr_label == 'good' else 'good'

                for neighbor in graph.neighbors(curr):
                    if neighbor not in labeling:
                        labeling[neighbor] = opposite
                        queue.append(neighbor)
                    elif labeling[neighbor] == curr_label:
                        return None
    return labeling
