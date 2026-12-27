# part.sh 第几台：每台领两段（按镜头切好，见 cuts40.txt），两个进程一起渲
set -e
gcc -O3 -march=native -ffast-math -shared -fPIC -o r3.so r3.c -lm -lpthread
g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC pt.cpp -o pt.so; g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.cpp -o sdf.so
export OMP_NUM_THREADS=$(( ($(nproc)+2)/2 )); mkdir -p seg; mapfile -t C < cuts40.txt; W=()
for i in $(( $1*2 )) $(( $1*2+1 )); do
  python3 film_ml.py seg ${C[i]} ${C[i+1]} seg/$(printf %02d $i) & W+=($!)
done
for w in ${W[@]}; do wait $w; done; ls -la seg
