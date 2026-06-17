import heapq

def dijkstra(graph, start_id, target_id):
    # Priority queue menyimpan tuple: (total_jarak, node_saat_ini)
    pq = [(0, start_id)]
    
    # Dictionary untuk menyimpan jarak terpendek ke setiap node (inisialisasi infinity)
    distances = {node: float('inf') for node in graph}
    distances[start_id] = 0
    
    # Dictionary untuk melacak jalur (backtracking rute)
    previous_nodes = {node: None for node in graph}
    
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        
        # Jika sudah mencapai target, proses pencarian bisa dihentikan awal (early exit)
        if current_node == target_id:
            break
            
        # Jika jarak yang ditarik lebih besar dari jarak tercatat, abaikan (optimasi)
        if current_distance > distances[current_node]:
            continue
            
        # Periksa tetangga
        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            
            # Relaksasi Edge: Jika ditemukan jalur yang lebih pendek
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))
                
    # TODO: Tulis logika untuk merekonstruksi rute dari 'previous_nodes'
    return distances[target_id], previous_nodes

from collections import deque

def bfs_minimum_hops(graph, start_id, target_id):
    # Inisialisasi Queue dengan titik awal
    queue = deque([start_id])
    
    # Set untuk melacak node yang sudah dikunjungi (mencegah loop tak terhingga)
    visited = {start_id}
    
    # Dictionary untuk menyimpan jumlah stasiun yang dilewati (hops)
    hops = {node: float('inf') for node in graph}
    hops[start_id] = 0
    
    # Dictionary untuk pelacakan balik rute (backtracking)
    previous_nodes = {node: None for node in graph}
    
    while queue:
        current_node = queue.popleft()
        
        # Early exit jika stasiun tujuan sudah ditemukan
        if current_node == target_id:
            break
            
        # Periksa semua tetangga dari stasiun saat ini
        # Catatan: Kita mengabaikan 'weight' karena BFS mencari rute transit terminim
        for neighbor, weight in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                previous_nodes[neighbor] = current_node
                hops[neighbor] = hops[current_node] + 1
                queue.append(neighbor)
                
    return hops.get(target_id, float('inf')), previous_nodes

def reconstruct_path(previous_nodes, start_id, target_id):
    path = []
    current_node = target_id
    
    # Melacak mundur dari target ke start
    while current_node is not None:
        path.append(current_node)
        if current_node == start_id:
            break
        current_node = previous_nodes[current_node]
        
    # Jika rute tidak ditemukan (terputus)
    if path[-1] != start_id:
        return []
        
    # Balikkan urutannya agar dari start -> target
    path.reverse()
    return path