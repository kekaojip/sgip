set -e
g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC pt.cpp -o pt.so
g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.cpp -o sdf.so
gcc -O3 -march=native -ffast-math -shared -fPIC -o r3.so r3.c -lm -lpthread
python3 xy.py seg $1 $2 $3
