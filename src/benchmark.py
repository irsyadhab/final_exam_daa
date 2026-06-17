import os
import sys
import time
import random
from collections import deque
import matplotlib.pyplot as plt

# Memastikan folder src masuk ke path pencarian modul Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from graph_loader import load_graph
from algorithms import dijkstra, bfs_minimum_hops

def get_largest_connected_component(full_graph):
    """
    Mencari dan mengembalikan himpunan stasiun (set) yang membentuk
    jaringan terhubung paling besar (Benua Utama) di dalam graf.
    """
    visited = set()
    largest_component = set()
    
    for node in full_graph:
        if node not in visited:
            # Lakukan BFS untuk memetakan pulau ini
            current_component = set([node])
            queue = deque([node])
            
            while queue:
                curr = queue.popleft()
                for neighbor, _ in full_graph[curr]:
                    if neighbor not in current_component:
                        current_component.add(neighbor)
                        queue.append(neighbor)
            
            # Tandai semua stasiun di pulau ini sebagai 'telah dikunjungi'
            visited.update(current_component)
            
            # Jika pulau ini lebih besar dari rekor sebelumnya, jadikan benua utama
            if len(current_component) > len(largest_component):
                largest_component = current_component
                
    return largest_component

def extract_connected_subgraph(full_graph, target_size, main_continent_nodes):
    """
    Mengekstrak subgraph dari dalam benua utama tanpa menggunakan rekursi.
    """
    # Pastikan target_size tidak melebihi ukuran benua utama
    actual_size = min(target_size, len(main_continent_nodes))
    
    # Pilih stasiun awal yang DIJAMIN berada di benua utama
    start_node = random.choice(tuple(main_continent_nodes))
    
    subgraph_nodes = set([start_node])
    queue = deque([start_node])
    
    while queue and len(subgraph_nodes) < actual_size:
        current = queue.popleft()
        for neighbor, _ in full_graph[current]:
            # Pastikan hanya mengambil tetangga, dan membatasi sesuai actual_size
            if neighbor not in subgraph_nodes:
                subgraph_nodes.add(neighbor)
                queue.append(neighbor)
                if len(subgraph_nodes) == actual_size:
                    break

    # Bangun dictionary graf baru khusus untuk subset node ini
    subgraph = {}
    for node in subgraph_nodes:
        valid_edges = [(tgt, w) for tgt, w in full_graph[node] if tgt in subgraph_nodes]
        subgraph[node] = valid_edges
        
    return subgraph, actual_size

def run_benchmarks(full_graph):
    sizes = [1000, 3000, 6000, 10000, 13700]
    trials_per_size = 10
    
    print("[INFO] Menganalisis topologi graf untuk mencari Benua Utama...")
    main_continent = get_largest_connected_component(full_graph)
    print(f"[INFO] Benua Utama ditemukan dengan {len(main_continent)} stasiun.")
    
    dijkstra_times = []
    bfs_times = []
    actual_sizes = [] # Simpan ukuran aktual yang berhasil diekstrak
    
    print("\n" + "=" * 65)
    print(" MULAI PENGUJIAN BENCHMARK (Measure It - DAA Final)")
    print("=" * 65)
    print(f"{'Ukuran (V)':<12} | {'Dijkstra (detik)':<18} | {'BFS (detik)':<18}")
    print("-" * 55)

    for target_size in sizes:
        # Jika target lebih besar dari benua utama, lewati atau batasi
        if target_size > len(main_continent) and target_size != sizes[-1]:
             continue

        # Ekstrak graf dengan aman tanpa rekursi
        subgraph, actual_size = extract_connected_subgraph(full_graph, target_size, main_continent)
        subgraph_nodes = list(subgraph.keys())
        
        # ... (Sisa kode pengukuran waktu dijkstra dan BFS tetap sama persis) ...
        dijkstra_total = 0.0
        bfs_total = 0.0
        
        for _ in range(trials_per_size):
            start_id = random.choice(subgraph_nodes)
            target_id = random.choice(subgraph_nodes)
            
            t0 = time.perf_counter()
            dijkstra(subgraph, start_id, target_id)
            dijkstra_total += (time.perf_counter() - t0)
            
            t0 = time.perf_counter()
            bfs_minimum_hops(subgraph, start_id, target_id)
            bfs_total += (time.perf_counter() - t0)
            
        avg_dijkstra = dijkstra_total / trials_per_size
        avg_bfs = bfs_total / trials_per_size
        
        dijkstra_times.append(avg_dijkstra)
        bfs_times.append(avg_bfs)
        actual_sizes.append(actual_size)
        
        print(f"{actual_size:<12} | {avg_dijkstra:<18.6f} | {avg_bfs:<18.6f}")

    # --- BAGIAN VISUALISASI MATPLOTLIB ---
    print("=" * 65)
    print("Menghasilkan grafik... (Tutup jendela grafik untuk mengakhiri program)")
    
    plt.figure(figsize=(10, 6))
    plt.plot(actual_sizes, dijkstra_times, marker='o', linestyle='-', color='b', linewidth=2, label='Dijkstra O(E log V)')
    plt.plot(actual_sizes, bfs_times, marker='s', linestyle='--', color='r', linewidth=2, label='BFS O(V + E)')
    
    plt.title('Empirical Time Complexity:\nDijkstra vs BFS on Sparse Spatial Graph', fontsize=14, fontweight='bold')
    plt.xlabel('Input Size - Number of Vertices (V)', fontsize=12)
    plt.ylabel('Average Execution Time (Seconds)', fontsize=12)
    plt.grid(True, which='both', linestyle='--', alpha=0.6)
    plt.legend(fontsize=12)
    plt.tight_layout()
    
    # Simpan sebagai file gambar (opsional, sangat berguna untuk ditempel di laporan PDF)
    plt.savefig('benchmark_plot.png', dpi=300)
    plt.show()

if __name__ == "__main__":
    vertices_csv = os.path.join('data', 'filtered_vertices_DE.csv')
    edges_csv = os.path.join('data', 'generated_edges_DE.csv')
    
    if not os.path.exists(vertices_csv) or not os.path.exists(edges_csv):
        print("Dataset tidak ditemukan. Jalankan generator terlebih dahulu.")
        sys.exit()
        
    _, full_graph = load_graph(vertices_csv, edges_csv)
    run_benchmarks(full_graph)