import numpy

# Baris ini krusial agar alignment output sesuai dengan ekspektasi sistem penilaian
numpy.set_printoptions(legacy='1.13')

# 1. Membaca input N (baris) dan M (kolom)
n, m = map(int, input().split())

# 2. Menggunakan numpy.eye untuk membuat matriks N x M
# Secara default, diagonal utamanya (k=0) akan berisi angka 1
print(numpy.eye(n, m))
