import heapq # Library untuk implementasi priority queue (untuk Dijkstra)
import itertools # Library untuk membuat kombinasi pasangan

def represent_graph():
    """Mendefinisikan graf sebagai adjacency list (dictionary)."""
    graph = {
        'u': [('x', 1), ('y', 4), ('w', 5)],
        'v': [('x', 6), ('w', 2), ('z', 3)],
        'w': [('u', 5), ('y', 1), ('z', 2), ('v', 2)],
        'x': [('u', 1), ('y', 2), ('z', 3), ('v', 6)],
        'y': [('u', 4), ('x', 2), ('w', 1), ('z', 2)],
        'z': [('x', 3), ('y', 2), ('w', 2), ('v', 3)]
    }
    return graph

def find_odd_degree_vertices(graph):
    """Menemukan semua verteks yang memiliki derajat ganjil."""
    odd_vertices = []
    for vertex, edges in graph.items():
        if len(edges) % 2 != 0:
            odd_vertices.append(vertex)
    return odd_vertices

def dijkstra(graph, start_node, end_node):
    """Mencari jalur terpendek antara dua node menggunakan algoritma Dijkstra."""
    # Priority queue menyimpan (jarak, node)
    priority_queue = [(0, start_node)]
    # Dictionary untuk menyimpan jarak terpendek dari start_node
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start_node] = 0

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        # Jika kita sudah menemukan jalur yang lebih pendek, lewati
        if current_distance > distances[current_vertex]:
            continue

        # Jika kita mencapai tujuan, kita bisa berhenti dan mengembalikan hasilnya
        if current_vertex == end_node:
            return current_distance

        for neighbor, weight in graph[current_vertex]:
            distance = current_distance + weight
            # Jika ditemukan jalur baru yang lebih pendek
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))

    return distances[end_node]

def calculate_total_weight(graph):
    """Menghitung total bobot dari semua sisi dalam graf."""
    total_weight = 0
    # Menggunakan set untuk menghindari penghitungan ganda pada graf tidak berarah
    edges_counted = set()
    for vertex, edges in graph.items():
        for neighbor, weight in edges:
            # Urutkan verteks untuk membuat kunci yang konsisten (misal: ('u', 'x'))
            edge = tuple(sorted((vertex, neighbor)))
            if edge not in edges_counted:
                total_weight += weight
                edges_counted.add(edge)
    return total_weight

def solve_cpp(graph):
    """Fungsi utama untuk menyelesaikan Chinese Postman Problem."""
    print("--- Analisis Chinese Postman Problem ---")

    # Langkah 1: Hitung total bobot awal
    original_weight = calculate_total_weight(graph)
    print(f"1. Total bobot semua sisi asli: {original_weight}")

    # Langkah 2: Cari verteks berderajat ganjil
    odd_vertices = find_odd_degree_vertices(graph)
    print(f"2. Verteks dengan derajat ganjil ditemukan: {odd_vertices}")

    if not odd_vertices:
        print("\nSemua verteks berderajat genap. Graf ini sudah memiliki Sirkuit Euler.")
        print(f"Bobot tur minimum adalah total bobot semua sisi: {original_weight}")
        return

    # Langkah 3: Cari jalur terpendek antar pasangan verteks ganjil
    # Dalam kasus ini, hanya ada satu pasangan: ('u', 'v')
    print("\n3. Mencari bobot jalur terpendek antara pasangan verteks ganjil:")
    
    # Membuat semua kemungkinan pasangan dari verteks ganjil
    pairs = list(itertools.combinations(odd_vertices, 2))
    
    # Untuk masalah ini, hanya ada satu pasangan, jadi kodenya sederhana
    # Kode yang lebih umum akan menangani multiple pairings (minimum weight perfect matching)
    
    shortest_path_cost = 0
    if len(pairs) == 1:
        start, end = pairs[0]
        cost = dijkstra(graph, start, end)
        shortest_path_cost += cost
        print(f"   - Jalur terpendek antara '{start}' dan '{end}': {cost}")
    # Tambahkan logika untuk > 2 verteks ganjil jika diperlukan (lebih kompleks)

    print(f"\n4. Total bobot jalur tambahan yang diperlukan: {shortest_path_cost}")

    # Langkah 4: Hitung total bobot tur CPP
    cpp_tour_weight = original_weight + shortest_path_cost
    
    print("\n--- Hasil Akhir ---")
    print(f"Bobot tur minimum (Chinese Postman Tour) adalah:")
    print(f"{original_weight} (bobot asli) + {shortest_path_cost} (bobot tambahan) = {cpp_tour_weight}")


# --- Jalankan program ---
if __name__ == "__main__":
    graf_soal = represent_graph()
    solve_cpp(graf_soal)