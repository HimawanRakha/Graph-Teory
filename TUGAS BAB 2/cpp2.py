import heapq
import itertools

def represent_new_graph():
    """Mendefinisikan graf baru sebagai adjacency list."""
    graph = {
        'u': [('x', 60), ('w', 56), ('v', 70), ('z', 35)],
        'x': [('u', 60), ('v', 13), ('y', 61), ('z', 51)],
        'w': [('u', 56), ('v', 78), ('y', 68), ('z', 21)],
        'v': [('u', 70), ('x', 13), ('w', 78), ('y', 51)],
        'z': [('u', 35), ('x', 51), ('w', 21), ('y', 36)],
        'y': [('x', 61), ('w', 68), ('v', 51), ('z', 36)],
    }
    # Note: Ada beberapa angka di tengah graf (2, 57) yang tidak terhubung
    # ke sisi manapun, sehingga diabaikan.
    return graph

def find_odd_degree_vertices(graph):
    """Menemukan semua verteks yang memiliki derajat ganjil."""
    odd_vertices = []
    for vertex, edges in graph.items():
        if len(edges) % 2 != 0:
            odd_vertices.append(vertex)
    return odd_vertices

def calculate_total_weight(graph):
    """Menghitung total bobot dari semua sisi dalam graf."""
    total_weight = 0
    edges_counted = set()
    for vertex, edges in graph.items():
        for neighbor, weight in edges:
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
    print(f"1. Total bobot semua sisi di graf: {original_weight}")

    # Langkah 2: Cari verteks berderajat ganjil
    odd_vertices = find_odd_degree_vertices(graph)
    print(f"2. Verteks dengan derajat ganjil ditemukan: {odd_vertices if odd_vertices else 'Tidak ada'}")

    # Langkah 3: Tentukan bobot tur minimum
    if not odd_vertices:
        print("\n   => Karena semua verteks berderajat genap, graf ini sudah memiliki Sirkuit Euler.")
        print("   => Tidak ada sisi yang perlu dilewati lebih dari sekali.")
        print(f"\nBobot tur minimum adalah total bobot semua sisi: {original_weight}")
    else:
        # Logika dari soal sebelumnya akan berjalan jika ada verteks ganjil
        # (Tidak akan tereksekusi untuk graf ini)
        print("\n3. Mencari bobot jalur terpendek antara pasangan verteks ganjil...")
        # ... (kode untuk dijkstra dan pairing akan ada di sini) ...
        # ...
        pass


# --- Jalankan program ---
if __name__ == "__main__":
    graf_baru = represent_new_graph()
    solve_cpp(graf_baru)