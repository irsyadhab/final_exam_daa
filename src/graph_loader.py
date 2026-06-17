import csv
from collections import defaultdict

def load_graph(vertices_csv, edges_csv):
    # Dictionary untuk menyimpan data stasiun (nama, lat, lon)
    stations = {}
    with open(vertices_csv, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            stations[row['id']] = row['name']
            
    # Adjacency List menggunakan defaultdict
    graph = defaultdict(list)
    with open(edges_csv, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            src = row['source']
            tgt = row['target']
            weight = float(row['weight_km'])
            
            # Graf tidak berarah (Undirected Graph), jadi tambahkan ke dua sisi
            graph[src].append((tgt, weight))
            graph[tgt].append((src, weight))
            
    return stations, graph