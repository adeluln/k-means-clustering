import math

# ============================================================
# K-MEANS CLUSTERING
# ============================================================

def garis(char="=", n=75):
    print(char * n)

def euclidean(a, b):
    """Hitung jarak Euclidean antara dua titik."""
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))

def hitung_centroid(group_points):
    """Hitung rata-rata (centroid baru) dari sekumpulan titik."""
    n = len(group_points)
    return [sum(col) / n for col in zip(*group_points)]

# ============================================================
# STEP 1 — INPUT DATA
# ============================================================
garis()
print("  STEP 1: INPUT DATA")
print("  Data jumlah penumpang domestik di 5 bandara utama tahun 2022")
print("  Sumber: BPS (https://www.bps.go.id/)")
garis()

bandara = ["Kualanamu", "Soekarno-Hatta", "Juanda", "Ngurah Rai", "Hasanuddin"]

data = {
    "Januari":   [225304, 1069185, 301152, 317662, 211736],
    "Februari":  [137536,  808614, 220164, 191034, 156830],
    "Maret":     [177348, 1195183, 319093, 290652, 219928],
    "April":     [166129, 1206248, 285101, 224687, 179676],
    "Mei":       [245423, 1561849, 501021, 395423, 275356],
    "Juni":      [217171, 1527629, 404070, 362418, 229651],
    "Juli":      [230623, 1566606, 447785, 408296, 246482],
    "Agustus":   [193350, 1367804, 346118, 341349, 201465],
    "September": [179483, 1310419, 339071, 299634, 193865],
    "Oktober":   [189447, 1405625, 367656, 341780, 210265],
    "November":  [188598, 1418906, 371289, 317266, 211856],
    "Desember":  [198739, 1627832, 413988, 388008, 216028],
}

bulan = list(data.keys())
points = list(data.values())

header = f"  {'Bulan':<12}" + "".join(f"{b:>17}" for b in bandara)
print(header)
print("  " + "-" * 97)
for b, p in data.items():
    row = f"  {b:<12}" + "".join(f"{v:>17,}" for v in p)
    print(row)

# ============================================================
# STEP 2 — TENTUKAN JUMLAH CLUSTER & CENTROID AWAL
# ============================================================
garis()
print("  STEP 2: TENTUKAN JUMLAH CLUSTER (K) & CENTROID AWAL")
garis()
print("""
  Jumlah cluster K = 3, dengan kategori:
    C1 = Tinggi
    C2 = Sedang
    C3 = Rendah

  Centroid awal dipilih secara manual dari data nyata:
    C1 -> data bulan April
    C2 -> data bulan Juli
    C3 -> data bulan Oktober

  (Pemilihan ini mengikuti metode yang digunakan di jurnal)
""")

centroids = [
    data["April"],
    data["Juli"],
    data["Oktober"],
]

nama_centroid = ["April (C1)", "Juli (C2)", "Oktober (C3)"]
for i, (nama, c) in enumerate(zip(nama_centroid, centroids)):
    vals = ", ".join(f"{v:,}" for v in c)
    print(f"  Centroid {i+1} [{nama}]: [{vals}]")

# ============================================================
# FUNGSI UTAMA ITERASI
# ============================================================
def jalankan_iterasi(points, centroids, iteration_num, prev_assignments=None):

    garis()
    print(f"  ITERASI {iteration_num}")
    garis()

    # --- STEP A: Hitung Jarak Euclidean ---
    print(f"\n  [STEP A] Hitung Jarak Euclidean setiap bulan ke masing-masing centroid")
    print("""
  Rumus: d(x, c) = sqrt( (x1-c1)^2 + (x2-c2)^2 + ... + (xn-cn)^2 )
  -> Setiap titik data (bulan) dihitung jaraknya ke C1, C2, dan C3.
  -> Semakin kecil jarak, semakin mirip data dengan centroid tersebut.
""")

    print(f"  {'Bulan':<12} {'Jarak ke C1':>16} {'Jarak ke C2':>16} {'Jarak ke C3':>16} {'Minimum':>16} {'Cluster':>9}")
    print("  " + "-" * 77)

    assignments = []
    distances_all = []

    for i, p in enumerate(points):
        dists = [euclidean(p, c) for c in centroids]
        min_dist = min(dists)
        cluster = dists.index(min_dist)
        assignments.append(cluster)
        distances_all.append(dists)
        print(f"  {bulan[i]:<12} {dists[0]:>16.4f} {dists[1]:>16.4f} {dists[2]:>16.4f} {min_dist:>16.4f} {'C'+str(cluster+1):>9}")

    # --- STEP B: Kelompokkan berdasarkan jarak terpendek ---
    print(f"\n  [STEP B] Pengelompokan berdasarkan jarak terpendek")
    print("""
  -> Setiap bulan dimasukkan ke cluster yang memiliki jarak TERKECIL.
  -> Ini adalah hasil sementara sebelum centroid diperbarui.
""")

    groups = {0: [], 1: [], 2: []}
    for i, cl in enumerate(assignments):
        groups[cl].append(bulan[i])

    for i in range(3):
        anggota = groups[i] if groups[i] else ["(kosong)"]
        print(f"  C{i+1}: {', '.join(anggota)}")

    # --- STEP C: Hitung Centroid Baru ---
    print(f"\n  [STEP C] Hitung centroid baru dari anggota tiap cluster")
    print("""
  -> Centroid baru = rata-rata dari semua data dalam cluster tersebut.
  -> Rumus: centroid_baru = (jumlah semua nilai kolom) / (jumlah anggota)
""")

    new_centroids = []
    for i in range(3):
        cluster_points = [points[j] for j, cl in enumerate(assignments) if cl == i]
        if cluster_points:
            c_baru = hitung_centroid(cluster_points)
        else:
            c_baru = centroids[i]
        new_centroids.append(c_baru)
        vals = ", ".join(f"{round(v, 2):,}" for v in c_baru)
        n_anggota = len(cluster_points)
        print(f"  Centroid C{i+1} baru ({n_anggota} anggota): [{vals}]")

    # --- STEP D: Cek Konvergensi ---
    print(f"\n  [STEP D] Cek apakah ada perubahan cluster")

    if assignments == prev_assignments:
        print("""
  -> TIDAK ADA perubahan cluster dibanding iterasi sebelumnya.
  -> Algoritma K-Means telah KONVERGEN -> iterasi berhenti.
""")
        # Tampilkan closest distance (seperti di jurnal iterasi 2)
        print("  Closest Distance — jarak minimum tiap bulan ke centroid clusternya:")
        print(f"\n  {'Bulan':<12} {'Cluster':>9} {'Closest Distance':>18}")
        print("  " + "-" * 42)
        for i, b in enumerate(bulan):
            cl = assignments[i]
            cd = distances_all[i][cl]
            print(f"  {b:<12} {'C'+str(cl+1):>9} {cd:>18.4f}")
        return assignments, centroids, True
    else:
        # Tampilkan perubahan cluster jika ada
        if prev_assignments is not None:
            berubah = [(bulan[i], f"C{prev_assignments[i]+1}", f"C{assignments[i]+1}")
                       for i in range(len(assignments)) if assignments[i] != prev_assignments[i]]
            if berubah:
                print(f"\n  Perubahan cluster yang terjadi:")
                for b, sebelum, sesudah in berubah:
                    print(f"    {b}: {sebelum} -> {sesudah}")

        print("""
  -> ADA perubahan cluster -> lanjut ke iterasi berikutnya.
  -> Centroid diperbarui dan proses diulang dari STEP A.
""")
        return assignments, new_centroids, False

# ============================================================
# STEP 3 — JALANKAN ITERASI
# ============================================================
garis()
print("  STEP 3: PROSES ITERASI K-MEANS")
garis()
print("""
  Iterasi dijalankan berulang hingga tidak ada data yang berpindah cluster.
  Tiap iterasi terdiri dari:
    [A] Hitung jarak Euclidean semua bulan ke centroid
    [B] Kelompokkan bulan ke cluster terdekat
    [C] Hitung centroid baru dari anggota cluster
    [D] Cek konvergensi (apakah ada perpindahan cluster?)
""")

current_centroids = centroids
prev_assignments = None
final_assignments = None

for iteration in range(1, 10):
    assignments, current_centroids, converged = jalankan_iterasi(
        points, current_centroids, iteration, prev_assignments
    )
    if converged:
        final_assignments = assignments
        break
    prev_assignments = assignments

# ============================================================
# STEP 4 — HASIL AKHIR & KESIMPULAN
# ============================================================
garis()
print("  STEP 4: HASIL AKHIR & KESIMPULAN")
garis()

groups_final = {0: [], 1: [], 2: []}
for i, cl in enumerate(final_assignments):
    groups_final[cl].append(bulan[i])

keterangan = {
    0: ("C1", "TINGGI"),
    1: ("C2", "SEDANG"),
    2: ("C3", "RENDAH"),
}

print()
for i in range(3):
    label, ket = keterangan[i]
    anggota = groups_final[i]
    print(f"  {label} — Jumlah Penumpang {ket}")
    print(f"  Bulan: {', '.join(anggota)}")
    print()
