import os
import sys
import random
from collections import deque

# Memastikan folder src masuk ke path pencarian modul Python
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from graph_loader import load_graph
from algorithms import dijkstra, bfs_minimum_hops, reconstruct_path

def cari_pasangan_terhubung(graph):
    """
    Mencari dua ID stasiun yang dijamin berada dalam satu komponen graf (terhubung).
    """
    # Pilih satu stasiun awal secara acak
    start_node = random.choice(list(graph.keys()))
    
    # Lakukan BFS kilat untuk mencari semua stasiun yang bisa dijangkau dari start_node
    reachable_nodes = set()
    queue = deque([start_node])
    
    while queue:
        current = queue.popleft()
        if current not in reachable_nodes:
            reachable_nodes.add(current)
            for neighbor, _ in graph[current]:
                if neighbor not in reachable_nodes:
                    queue.append(neighbor)
                    
    # Pastikan pulau/komponen ini memiliki setidaknya lebih dari 1 stasiun
    if len(reachable_nodes) > 1:
        # Hapus start_node dari pilihan agar tujuan tidak sama dengan asal
        reachable_nodes.remove(start_node)
        target_node = random.choice(list(reachable_nodes))
        return start_node, target_node
    else:
        # Jika terjebak di stasiun yang tidak punya tetangga sama sekali, coba lagi rekursif
        return cari_pasangan_terhubung(graph)

def calculate_path_distance(graph, path):
    """
    Fungsi pembantu untuk menghitung total jarak fisik (km) 
    dari sebuah rute jalur stasiun.
    """
    total_distance = 0
    for i in range(len(path) - 1):
        current_node = path[i]
        next_node = path[i + 1]
        for neighbor, weight in graph[current_node]:
            if neighbor == next_node:
                total_distance += weight
                break
    return total_distance

def print_formatted_path(stations, path):
    """
    Mencetak rute stasiun agar rapi di terminal.
    Jika rute terlalu panjang, ringkas bagian tengahnya.
    """
    station_names = [stations[node] for node in path]
    if len(station_names) <= 5:
        print(" -> ".join(station_names))
    else:
        # Tampilkan 3 stasiun awal dan 2 stasiun akhir jika jalurnya panjang
        print(f"{station_names[0]} -> {station_names[1]} -> {station_names[2]} ... "
              f"[{len(station_names)-5} stasiun transit tersembunyi] ... "
              f"{station_names[-2]} -> {station_names[-1]}")

def main():
    print("=" * 65)
    print("   SISTEM PERENCANA RUTE KERETA API JERMAN (DAA FINAL PROJECT)   ")
    print("=" * 65)
    
    # Path dataset disesuaikan dengan struktur direktori proyek
    # Berasumsi dijalankan dari root direktori 'train_route_planner/'
    vertices_csv = os.path.join('data', 'filtered_vertices_DE.csv')
    edges_csv = os.path.join('data', 'generated_edges_DE.csv')
    
    # Validasi keberadaan file sebelum memuat
    if not os.path.exists(vertices_csv) or not os.path.exists(edges_csv):
        print("[ERROR] File dataset tidak ditemukan di folder 'data/'.")
        print("Silakan jalankan 'src/generator.py' terlebih dahulu untuk membuat file.")
        return

    print("[1] Memuat data graf spasial Jerman ke memori...")
    stations, graph = load_graph(vertices_csv, edges_csv)
    
    # Menghitung total edge unik (dibagi 2 karena graf tidak berarah)
    total_edges = sum(len(neighbors) for neighbors in graph.values()) // 2
    print(f"[!] Berhasil memuat {len(stations)} Vertex (Stasiun) dan {total_edges} Edge (Rel).")
    print("-" * 65)

    # Loop Interaktif Antarmuka Pengguna
    while True:
        print("\nMasukkan ID Stasiun Jerman (Ketik 'keluar' untuk menghentikan program)")
        start_id = input("ID Stasiun Asal  : ").strip()
        if start_id.lower() == 'keluar':
            print("Program selesai. Terima kasih.")
            break
        
        if start_id.lower() == 'auto':
            print("\n[!] Mencari pasangan rute yang valid...")
            start_id, target_id = cari_pasangan_terhubung(graph)
            print(f"[*] Terpilih Asal: {stations[start_id]} ({start_id})")
            print(f"[*] Terpilih Tujuan: {stations[target_id]} ({target_id})")
        else:
            target_id = input("ID Stasiun Tujuan: ").strip()
            if target_id.lower() == 'keluar':
                break    

        # Validasi eksistensi ID stasiun dalam dictionary graf
        if start_id not in stations or target_id not in stations:
            print("[⚠️ Peringatan] ID asal atau tujuan tidak ditemukan di dataset Jerman. Coba lagi.")
            continue

        print("\n" + "-" * 65)
        print(f"RUTE PERJALANAN: {stations[start_id]} ({start_id}) ➔ {stations[target_id]} ({target_id})")
        print("-" * 65)

        # --- EKSEKUSI ALGORITMA A: DIJKSTRA ---
        shortest_distance, prev_dijkstra = dijkstra(graph, start_id, target_id)
        path_dijkstra = reconstruct_path(prev_dijkstra, start_id, target_id)

        # --- EKSEKUSI ALGORITMA B: BFS ---
        min_hops, prev_bfs = bfs_minimum_hops(graph, start_id, target_id)
        path_bfs = reconstruct_path(prev_bfs, start_id, target_id)

        # --- DISPLAY COMPARISON (A-vs-B Correctness Cross-Check) ---
        print(" PERBANDINGAN PERFORMA DAN OPTIMALITAS RUTE:")
        print("=" * 65)
        
        # Output Representasi Dijkstra
        if path_dijkstra:
            print("[Algoritma A: Dijkstra (Prioritas Jarak Terpendek)]")
            print(f"  • Total Jarak Fisik : {shortest_distance:.2f} km")
            print(f"  • Total Hub (Transit): {len(path_dijkstra) - 1} kali transit stasiun")
            print("  • Jalur yang Dilalui : ", end="")
            print_formatted_path(stations, path_dijkstra)
        else:
            print("[Algoritma A: Dijkstra] Rute tidak ditemukan atau jalur terputus.")

        print("-" * 65)

        # Output Representasi BFS
        if path_bfs:
            print("[Algoritma B: BFS (Prioritas Jumlah Transit Terminim)]")
            # Menghitung jarak fisik dari rute yang dipilih BFS
            distance_bfs = calculate_path_distance(graph, path_bfs)
            print(f"  • Total Hub (Transit): {min_hops} kali transit stasiun")
            print(f"  • Total Jarak Fisik : {distance_bfs:.2f} km")
            print("  • Jalur yang Dilalui : ", end="")
            print_formatted_path(stations, path_bfs)
        else:
            print("[Algoritma B: BFS] Rute tidak ditemukan atau jalur terputus.")
            
        print("=" * 65)

if __name__ == "__main__":
    main()