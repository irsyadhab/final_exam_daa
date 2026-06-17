import csv
import math
import os

def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0 # Radius bumi dalam kilometer
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) * \
        math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def generate_sparse_graph(input_file, out_v_file, out_e_file, target_countries, max_connections=12):
    vertices = []
    
    print(f"1. Memfilter stasiun untuk negara: {target_countries}...")
    with open(input_file, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['country'] in target_countries and row['latitude'] != 'NA' and row['longitude'] != 'NA':
                try:
                    vertices.append({
                        'id': row['id'],
                        'name': row['name'],
                        'lat': float(row['latitude']),
                        'lon': float(row['longitude'])
                    })
                except ValueError:
                    continue

    print(f"[!] Total stasiun (Vertex) ditemukan: {len(vertices)}")
    if len(vertices) < 1000:
        print("[PERINGATAN] Jumlah vertex masih di bawah 1000! Tambahkan negara lain.")

    print(f"2. Menghasilkan rel kereta (Edge) maksimal {max_connections} terdekat per stasiun...")
    edges = set() 
    
    for i in range(len(vertices)):
        distances = []
        for j in range(len(vertices)):
            if i != j:
                dist = haversine(vertices[i]['lat'], vertices[i]['lon'], vertices[j]['lat'], vertices[j]['lon'])
                if dist < 300.0: 
                    distances.append((dist, vertices[i]['id'], vertices[j]['id']))
        
        distances.sort(key=lambda x: x[0])
        
        for k in range(min(max_connections, len(distances))):
            dist, src, tgt = distances[k]
            route = tuple(sorted([src, tgt]))
            edges.add((route[0], route[1], round(dist, 2)))

    print(f"[!] Total rute (Edge) yang dihasilkan: {len(edges)}")

    print("3. Menyimpan hasil ke CSV...")
    with open(out_v_file, mode='w', encoding='utf-8', newline='') as f_v:
        writer = csv.DictWriter(f_v, fieldnames=['id', 'name', 'lat', 'lon'])
        writer.writeheader()
        writer.writerows(vertices)

    with open(out_e_file, mode='w', encoding='utf-8', newline='') as f_e:
        writer = csv.writer(f_e)
        writer.writerow(['source', 'target', 'weight_km'])
        writer.writerows(edges)

    print("Selesai! Graph kini berskala besar namun tetap 'sparse'.")

# --- KONFIGURASI EKSEKUSI DENGAN PATH ABSOLUT ---
# 1. Dapatkan lokasi folder tempat generator.py ini berada (folder 'src')
script_dir = os.path.dirname(os.path.abspath(__file__))

# 2. Dapatkan lokasi folder utama (naik satu tingkat dari 'src')
project_root = os.path.dirname(script_dir)

# 3. Tentukan path file secara absolut menuju folder 'data'
input_csv_path = os.path.join(project_root, 'data', 'train_stations_europe.csv')
output_v_path = os.path.join(project_root, 'data', 'filtered_vertices_DE.csv')
output_e_path = os.path.join(project_root, 'data', 'generated_edges_DE.csv')

# Validasi apakah file mentah benar-benar ada di folder data
if not os.path.exists(input_csv_path):
    print(f"[ERROR] File tidak ditemukan di: {input_csv_path}")
    print("Pastikan kamu telah memindahkan 'train_stations_europe.csv' ke dalam folder 'data'.")
else:
    generate_sparse_graph(
        input_file=input_csv_path, 
        out_v_file=output_v_path, 
        out_e_file=output_e_path, 
        target_countries=['DE'], 
        max_connections=12
    )